#!/usr/bin/env python
"""Forced photometry of SN 1979C (M100) in VLASS 3 GHz Quick Look cutouts.

Usage:
    python -I vlass_sn1979c.py QL_DIR [--se SE_DIR] [--wide WIDE_DIR]
                               [--png OUT.png] [--json OUT.json]

QL_DIR   directory with Quick Look cutouts (*.ql.*tt0.subim.fits and, if
         present, the matching *.tt0.rms.subim.fits), ~3' around the target.
SE_DIR   optional: Single Epoch (self-calibrated) cutouts of the same tile,
         measured the same way as a cross-check (same visibilities as QL, so
         NOT independent epochs).
WIDE_DIR optional: wider QL cutouts used only to find brighter compact sources
         for a relative flux-scale / astrometry check between epochs.

Cutouts were obtained from the CADC SODA service, e.g.
  https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync
      ?ID=nrao:VLASS/VLASS1.2.ql.T14t19.J122246+153000.10.2048.v1.I.iter1.image.pbcor.tt0.subim.fits
      &CIRCLE=185.74445 15.797769 0.03

Measurements per image
  peak      : brightest pixel within one beam FWHM (BMAJ) of the VLBI position
              (biased high for a faint source: it is a maximum over noise)
  peak-bkg  : the same minus the median of an 8-20" annulus
  forced    : linear least-squares amplitude of a beam-shaped Gaussian fixed at
              the VLBI position plus a constant, within 6" of the position
  rms_ann   : 1.4826*MAD of pixels in a 10-40" annulus (nucleus masked)
  sig_forced: 1.4826*MAD of the same forced fit repeated on a grid of
              positions in the 10-40" annulus (empirical error of the forced
              flux, includes correlated noise, stripes and host emission)
  offset    : position of a free-position beam-shaped fit, relative to VLBI
"""
import argparse
import glob
import json
import os
import sys
import warnings

import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS, FITSFixedWarning
from scipy.optimize import least_squares

warnings.simplefilter("ignore", FITSFixedWarning)

# SN 1979C VLBI position (J2000): 12h22m58.668s +15d47'51.97"
RA_SN = (12 + 22 / 60.0 + 58.668 / 3600.0) * 15.0
DEC_SN = 15 + 47 / 60.0 + 51.97 / 3600.0
# M100 nucleus (masked in the noise annulus, excluded from comparison sources)
RA_NUC, DEC_NUC = 185.72888, 15.82230
JD_EXPLOSION = 2443967.5  # 1979 April 4.0
YEAR = 365.25

R_FIT = 6.0        # arcsec, forced-fit aperture radius
ANN_BKG = (8.0, 20.0)   # arcsec, background annulus for peak-bkg
ANN_RMS = (10.0, 40.0)  # arcsec, noise annulus
FLUX_SYS = 0.10    # per-epoch flux-scale systematic for the conservative error
B_MODELS = {"continued interaction": -2.32, "fossil fading": -3.1,
            "shallow": -1.2}


def load(path):
    with fits.open(path) as hdul:
        hdr = hdul[0].header
        data = np.squeeze(hdul[0].data).astype(float)
    return data, hdr, WCS(hdr).celestial


def beam_model(dx, dy, bmaj, bmin, bpa_deg):
    """Unit-peak elliptical Gaussian. dx = +East, dy = +North offsets [arcsec];
    BPA measured from North through East."""
    th = np.deg2rad(bpa_deg)
    u = dx * np.sin(th) + dy * np.cos(th)    # along major axis
    v = dx * np.cos(th) - dy * np.sin(th)    # along minor axis
    k = 4.0 * np.log(2.0)
    return np.exp(-k * (u ** 2 / bmaj ** 2 + v ** 2 / bmin ** 2))


def sky_offsets(shape, wcs, x0, y0, pix):
    """East/North offsets [arcsec] of every pixel from pixel position (x0,y0).
    Cutouts are small SIN projections with north up; RA increases to -x."""
    yy, xx = np.indices(shape)
    return -(xx - x0) * pix, (yy - y0) * pix


def forced_amp(data, dE, dN, bmaj, bmin, bpa, r_fit=R_FIT):
    r = np.hypot(dE, dN)
    m = (r <= r_fit) & np.isfinite(data)
    if m.sum() < 10:
        return np.nan, np.nan
    A = np.column_stack([beam_model(dE[m], dN[m], bmaj, bmin, bpa),
                         np.ones(m.sum())])
    sol, *_ = np.linalg.lstsq(A, data[m], rcond=None)
    return sol[0], sol[1]


def mad_sigma(x):
    x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x)))


def free_fit(data, dE, dN, bmaj, bmin, bpa, r_fit=R_FIT, bound=3.0):
    """Beam-shaped Gaussian with free amplitude, position and constant."""
    r = np.hypot(dE, dN)
    m = (r <= r_fit + 1.0) & np.isfinite(data)

    def res(p):
        return (p[0] * beam_model(dE[m] - p[1], dN[m] - p[2], bmaj, bmin, bpa)
                + p[3] - data[m])
    p0 = [max(data[m].max(), 1e-5), 0.0, 0.0, 0.0]
    out = least_squares(res, p0, bounds=([0, -bound, -bound, -np.inf],
                                         [np.inf, bound, bound, np.inf]))
    return out.x


def measure(path, rms_path=None):
    data, hdr, wcs = load(path)
    pix = abs(hdr["CDELT1"]) * 3600.0
    bmaj, bmin, bpa = hdr["BMAJ"] * 3600, hdr["BMIN"] * 3600, hdr["BPA"]
    x0, y0 = [float(v) for v in wcs.all_world2pix(RA_SN, DEC_SN, 0)]
    dE, dN = sky_offsets(data.shape, wcs, x0, y0, pix)
    r = np.hypot(dE, dN)
    xn, yn = [float(v) for v in wcs.all_world2pix(RA_NUC, DEC_NUC, 0)]
    yy, xx = np.indices(data.shape)
    r_nuc = np.hypot(xx - xn, yy - yn) * pix

    t = Time(hdr["DATE-OBS"], scale="utc")
    age = (t.jd - JD_EXPLOSION) / YEAR

    # peak within one beam
    m_peak = r <= bmaj
    iy, ix = np.unravel_index(np.nanargmax(np.where(m_peak, data, -np.inf)),
                              data.shape)
    peak = data[iy, ix]
    peak_off = float(r[iy, ix])
    bkg = np.nanmedian(data[(r >= ANN_BKG[0]) & (r <= ANN_BKG[1])])

    # noise
    m_ann = (r >= ANN_RMS[0]) & (r <= ANN_RMS[1]) & (r_nuc > 30.0)
    rms_ann = mad_sigma(data[m_ann])

    # forced fit and its empirical error
    amp, const = forced_amp(data, dE, dN, bmaj, bmin, bpa)
    step = max(1, int(round(bmaj / pix)))        # ~1 beam spacing
    amps = []
    for jy in range(0, data.shape[0], step):
        for jx in range(0, data.shape[1], step):
            if m_ann[jy, jx]:
                a, _ = forced_amp(data, -(xx - jx) * pix, (yy - jy) * pix,
                                  bmaj, bmin, bpa)
                amps.append(a)
    amps = np.array(amps)
    sig_forced = mad_sigma(amps)

    # free-position fit
    pf = free_fit(data, dE, dN, bmaj, bmin, bpa)

    rms_map = None
    if rms_path and os.path.exists(rms_path):
        rdat, _, rw = load(rms_path)
        rx, ry = [int(round(float(v)))
                  for v in rw.all_world2pix(RA_SN, DEC_SN, 0)]
        rms_map = float(rdat[ry, rx])

    name = os.path.basename(path)
    epoch = name.split("VLASS")[1][:3]
    return dict(
        epoch=epoch, product="SE" if ".se." in name else "QL",
        file=name.replace("cut_", ""), date_obs=hdr["DATE-OBS"],
        mjd=float(t.mjd), age_yr=float(age), age_days=float(t.jd - JD_EXPLOSION),
        bmaj_arcsec=float(bmaj), bmin_arcsec=float(bmin), bpa_deg=float(bpa),
        pixel_arcsec=float(pix),
        peak_mJy=float(peak * 1e3), peak_pixel_offset_arcsec=peak_off,
        bkg_annulus_median_mJy=float(bkg * 1e3),
        peak_minus_bkg_mJy=float((peak - bkg) * 1e3),
        forced_mJy=float(amp * 1e3), forced_const_mJy=float(const * 1e3),
        rms_annulus_mJy=float(rms_ann * 1e3),
        sigma_forced_empirical_mJy=float(sig_forced * 1e3),
        forced_offsource_median_mJy=float(np.median(amps) * 1e3),
        n_offsource=int(amps.size),
        rms_image_at_target_mJy=None if rms_map is None else rms_map * 1e3,
        snr_forced=float(amp / sig_forced), snr_forced_rms=float(amp / rms_ann),
        free_fit_mJy=float(pf[0] * 1e3),
        free_fit_dRA_arcsec=float(pf[1]), free_fit_dDec_arcsec=float(pf[2]),
        free_fit_offset_arcsec=float(np.hypot(pf[1], pf[2])),
    )


def fit_decline(ages, flux, err):
    """Weighted least squares ln F = a + b ln t. Returns b, sigma_b, chi2."""
    x, y, s = np.log(ages), np.log(flux), err / flux
    w = 1.0 / s ** 2
    xm = np.sum(w * x) / np.sum(w)
    sxx = np.sum(w * (x - xm) ** 2)
    b = np.sum(w * (x - xm) * y) / sxx
    a = np.sum(w * y) / np.sum(w) - b * xm
    chi2 = float(np.sum(w * (y - a - b * x) ** 2))
    return float(b), float(1.0 / np.sqrt(sxx)), chi2


def decline_block(rows, label, key_err="sigma_forced_empirical_mJy"):
    ages = np.array([r["age_yr"] for r in rows])
    f = np.array([r["forced_mJy"] for r in rows])
    e = np.array([r[key_err] for r in rows])
    out = {"label": label, "n_epochs": len(rows)}
    if len(rows) < 2 or np.any(f <= 0):
        print(f"  {label}: cannot fit (need >=2 positive fluxes)")
        return out
    b1, s1, c1 = fit_decline(ages, f, e)
    e2 = np.hypot(e, FLUX_SYS * f)
    b2, s2, c2 = fit_decline(ages, f, e2)
    out.update(b_stat=b1, sigma_b_stat=s1, chi2_stat=c1,
               b_sys=b2, sigma_b_sys=s2, chi2_sys=c2, dof=len(rows) - 2,
               lever_arm_ln_t=float(np.log(ages.max() / ages.min())))
    print(f"  {label}: N={len(rows)}, ln(t_max/t_min)={out['lever_arm_ln_t']:.3f}")
    print(f"    statistical errors only     : b = {b1:+.2f} +/- {s1:.2f}"
          f"   (chi2={c1:.2f}, dof={len(rows)-2})")
    print(f"    + {FLUX_SYS*100:.0f}% flux scale per epoch  : b = {b2:+.2f} +/- {s2:.2f}"
          f"   (chi2={c2:.2f})")
    out["models"] = {}
    for nm, bm in B_MODELS.items():
        d1, d2 = (b1 - bm) / s1, (b2 - bm) / s2
        out["models"][nm] = dict(b=bm, nsigma_stat=float(d1), nsigma_sys=float(d2))
        print(f"    vs b={bm:+.2f} ({nm:22s}): {d1:+.2f} sigma (stat), "
              f"{d2:+.2f} sigma (stat+sys)")
    return out


# ---------------------------------------------------------------- comparison
def gauss2d(p, dE, dN):
    amp, e0, n0, fmaj, fmin, pa, c = p
    return amp * beam_model(dE - e0, dN - n0, fmaj, fmin, pa) + c


def fit_source(data, wcs, hdr, ra, dec, half=8):
    pix = abs(hdr["CDELT1"]) * 3600.0
    x0, y0 = [float(v) for v in wcs.all_world2pix(ra, dec, 0)]
    ix, iy = int(round(x0)), int(round(y0))
    if not (half <= ix < data.shape[1] - half and half <= iy < data.shape[0] - half):
        return None
    sub = data[iy - half:iy + half + 1, ix - half:ix + half + 1]
    if not np.all(np.isfinite(sub)):
        return None
    yy, xx = np.indices(sub.shape)
    dE = -(xx + ix - half - x0) * pix
    dN = (yy + iy - half - y0) * pix
    bmaj, bmin, bpa = hdr["BMAJ"] * 3600, hdr["BMIN"] * 3600, hdr["BPA"]
    p0 = [sub.max(), 0, 0, bmaj, bmin, bpa, 0]
    lo = [0, -4, -4, 1.0, 1.0, -360, -np.inf]
    hi = [np.inf, 4, 4, 12.0, 12.0, 360, np.inf]
    out = least_squares(lambda p: (gauss2d(p, dE, dN) - sub).ravel(), p0,
                        bounds=(lo, hi))
    p = out.x
    integ = p[0] * p[3] * p[4] / (bmaj * bmin)
    return dict(peak_mJy=float(p[0] * 1e3), int_mJy=float(integ * 1e3),
                dRA=float(p[1]), dDec=float(p[2]),
                fmaj=float(max(p[3], p[4])), fmin=float(min(p[3], p[4])))


def comparison_sources(wide_dir, thresh_mJy=3.0, max_src=6):
    files = sorted(glob.glob(os.path.join(wide_dir, "*tt0.subim.fits")))
    files = [f for f in files if ".rms." not in f]
    if not files:
        print("  no wide cutouts found")
        return []
    imgs = [load(f) for f in files]
    epochs = [os.path.basename(f).split("VLASS")[1][:3] for f in files]
    # detect in the first image
    d, h, w = imgs[0]
    pix = abs(h["CDELT1"]) * 3600.0
    dd = np.where(np.isfinite(d), d, 0.0)
    cand = []
    work = dd.copy()
    for _ in range(40):
        iy, ix = np.unravel_index(np.argmax(work), work.shape)
        if work[iy, ix] * 1e3 < thresh_mJy:
            break
        ra, dec = [float(v) for v in w.all_pix2world(ix, iy, 0)]
        work[max(0, iy - 20):iy + 21, max(0, ix - 20):ix + 21] = 0
        sep_nuc = np.hypot((ra - RA_NUC) * np.cos(np.deg2rad(dec)),
                           dec - DEC_NUC) * 3600
        sep_sn = np.hypot((ra - RA_SN) * np.cos(np.deg2rad(dec)),
                          dec - DEC_SN) * 3600
        if sep_nuc < 40 or sep_sn < 10:
            continue
        cand.append((ra, dec, sep_sn))
    results = []
    for ra, dec, sep in cand:
        fits_ = [fit_source(di, wi, hi, ra, dec) for di, hi, wi in imgs]
        if any(f is None for f in fits_):
            continue
        # keep compact sources only (fitted size < 1.5 x beam in first epoch)
        if fits_[0]["fmaj"] > 1.5 * imgs[0][1]["BMAJ"] * 3600:
            continue
        results.append(dict(ra=ra, dec=dec, sep_arcmin=sep / 60.0,
                            epochs=dict(zip(epochs, fits_))))
        if len(results) >= max_src:
            break
    if not results:
        print("  no compact comparison source above threshold")
        return results
    print("  src  RA(deg)    Dec(deg)  sep(')  | per epoch: peak / integrated"
          " [mJy], (dRA, dDec) [arcsec] relative to epoch-%s pixel peak" % epochs[0])
    for i, r in enumerate(results):
        print(f"  C{i+1}  {r['ra']:.5f}  {r['dec']:.5f}  {r['sep_arcmin']:5.1f}")
        for ep in epochs:
            f = r["epochs"][ep]
            print(f"        VLASS{ep}: peak {f['peak_mJy']:7.2f}  int {f['int_mJy']:7.2f}"
                  f"   ({f['dRA']:+.2f}, {f['dDec']:+.2f})"
                  f"   size {f['fmaj']:.1f}x{f['fmin']:.1f}\"")
    ref = epochs[0]
    print(f"  flux ratios relative to VLASS{ref} (median over sources;"
          " peak / integrated), and median position shift:")
    summ = {}
    for ep in epochs[1:]:
        rp = [r["epochs"][ep]["peak_mJy"] / r["epochs"][ref]["peak_mJy"] for r in results]
        ri = [r["epochs"][ep]["int_mJy"] / r["epochs"][ref]["int_mJy"] for r in results]
        dra = [r["epochs"][ep]["dRA"] - r["epochs"][ref]["dRA"] for r in results]
        dde = [r["epochs"][ep]["dDec"] - r["epochs"][ref]["dDec"] for r in results]
        summ[ep] = dict(peak_ratio_median=float(np.median(rp)),
                        int_ratio_median=float(np.median(ri)),
                        peak_ratios=[float(v) for v in rp],
                        int_ratios=[float(v) for v in ri],
                        dRA_median=float(np.median(dra)),
                        dDec_median=float(np.median(dde)))
        print(f"    VLASS{ep}/VLASS{ref}: peak {np.median(rp):.3f}"
              f" (range {min(rp):.2f}-{max(rp):.2f}),"
              f" int {np.median(ri):.3f} (range {min(ri):.2f}-{max(ri):.2f});"
              f" shift dRA {np.median(dra):+.2f}\" dDec {np.median(dde):+.2f}\"")
    return dict(sources=results, summary=summ)


# ---------------------------------------------------------------------- plot
def make_png(paths, rows, out):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    n = len(paths)
    ncol = max(len([p for p in paths if ".ql." in p]), 1)
    nrow = int(np.ceil(n / ncol))
    fig, axes = plt.subplots(nrow, ncol, figsize=(4.6 * ncol, 4.9 * nrow),
                             squeeze=False)
    half = 30.0  # arcsec half-width shown
    for ax in axes.flat:
        ax.axis("off")
    im = None
    for ax, p, r in zip(axes.flat, paths, rows):
        ax.axis("on")
        d, h, w = load(p)
        pix = abs(h["CDELT1"]) * 3600
        x0, y0 = [float(v) for v in w.all_world2pix(RA_SN, DEC_SN, 0)]
        ext = [(-0.5 - x0) * -pix, (d.shape[1] - 0.5 - x0) * -pix,
               (-0.5 - y0) * pix, (d.shape[0] - 0.5 - y0) * pix]
        im = ax.imshow(d * 1e3, origin="lower", extent=ext, vmin=-0.35,
                       vmax=0.8, cmap="gray_r", interpolation="nearest")
        ax.set_xlim(half, -half)
        ax.set_ylim(-half, half)
        for (xa, xb, ya, yb) in [(9, 4, 0, 0), (-4, -9, 0, 0),
                                 (0, 0, 4, 9), (0, 0, -4, -9)]:
            ax.plot([xa, xb], [ya, yb], color="#d62728", lw=1.4)
        from matplotlib.patches import Ellipse
        ax.add_patch(Ellipse((half - 5, -half + 5), r["bmin_arcsec"],
                             r["bmaj_arcsec"], angle=-r["bpa_deg"],
                             fc="none", ec="#1f77b4", lw=1.2))
        ax.set_title(f"VLASS{r['epoch']} {r['product']}  {r['date_obs'][:10]}\n"
                     f"age {r['age_yr']:.2f} yr;  forced "
                     f"{r['forced_mJy']:.2f}$\\pm${r['sigma_forced_empirical_mJy']:.2f} mJy",
                     fontsize=10)
        ax.set_xlabel("$\\Delta$RA (arcsec)")
        ax.set_ylabel("$\\Delta$Dec (arcsec)")
    cb = fig.colorbar(im, ax=axes, shrink=0.8, pad=0.02)
    cb.set_label("3 GHz brightness (mJy/beam)")
    fig.suptitle("SN 1979C in VLASS (cross-hair: VLBI position; ellipse: beam;"
                 " same linear stretch)", fontsize=11)
    fig.savefig(out, dpi=130, bbox_inches="tight")


def table(rows):
    print("  epoch prod date-obs(UTC)        age[yr]  beam[\"]        PA    "
          "peak  pk-bkg forced  rms_ann sig_frc rms_map  S/N  S/N_rms "
          "free   dRA    dDec   off[\"]")
    for r in rows:
        rm = "   -  " if r["rms_image_at_target_mJy"] is None else \
            f"{r['rms_image_at_target_mJy']:6.3f}"
        print(f"  {r['epoch']:5s} {r['product']:3s}  {r['date_obs'][:19]}  "
              f"{r['age_yr']:7.3f}  {r['bmaj_arcsec']:.2f}x{r['bmin_arcsec']:.2f}  "
              f"{r['bpa_deg']:6.1f}  {r['peak_mJy']:6.3f} {r['peak_minus_bkg_mJy']:6.3f} "
              f"{r['forced_mJy']:6.3f}  {r['rms_annulus_mJy']:6.3f}  "
              f"{r['sigma_forced_empirical_mJy']:6.3f} {rm}  "
              f"{r['snr_forced']:4.1f}  {r['snr_forced_rms']:5.1f}  "
              f"{r['free_fit_mJy']:6.3f} {r['free_fit_dRA_arcsec']:+5.2f}  "
              f"{r['free_fit_dDec_arcsec']:+5.2f}  {r['free_fit_offset_arcsec']:5.2f}")


def collect(d):
    paths = sorted(p for p in glob.glob(os.path.join(d, "*tt0.subim.fits"))
                   if ".rms." not in p)
    rows = [measure(p, p.replace(".tt0.subim.fits", ".tt0.rms.subim.fits"))
            for p in paths]
    return paths, rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ql_dir")
    ap.add_argument("--se")
    ap.add_argument("--wide")
    ap.add_argument("--png")
    ap.add_argument("--json")
    a = ap.parse_args()

    print("SN 1979C forced photometry in VLASS (3 GHz)")
    print(f"Target (VLBI, J2000): RA {RA_SN:.6f} deg, Dec {DEC_SN:.6f} deg")
    print(f"Explosion epoch: JD {JD_EXPLOSION} (1979 April 4.0); age in Julian years")
    print("All fluxes in mJy (per beam). peak = max pixel within BMAJ of target;"
          " pk-bkg = peak - median(8-20\" annulus);")
    print("forced = beam-shaped Gaussian at fixed VLBI position (+const, r<=6\");"
          " rms_ann = 1.4826*MAD in 10-40\" annulus;")
    print("sig_frc = 1.4826*MAD of identical forced fits at off-source positions"
          " in that annulus; rms_map = pipeline rms image at target;")
    print("S/N = forced/sig_frc; S/N_rms = forced/rms_ann; free/dRA/dDec/off ="
          " free-position beam-shaped fit, offset from VLBI position.\n")

    out = {"target": dict(ra_deg=RA_SN, dec_deg=DEC_SN, jd_explosion=JD_EXPLOSION),
           "flux_units": "mJy/beam", "frequency_GHz": 3.0}

    print("== Quick Look images ==")
    ql_paths, ql_rows = collect(a.ql_dir)
    if not ql_rows:
        sys.exit("no Quick Look cutouts found in " + a.ql_dir)
    table(ql_rows)
    out["quicklook"] = ql_rows
    all_paths, all_rows = list(ql_paths), list(ql_rows)

    se_rows = []
    if a.se:
        print("\n== Single Epoch (self-calibrated) images: cross-check,"
              " same visibilities as QL ==")
        se_paths, se_rows = collect(a.se)
        table(se_rows)
        out["single_epoch"] = se_rows
        all_paths += se_paths
        all_rows += se_rows

    print("\n== Decline index b (F ~ t^b), weighted least squares in log space,"
          " forced flux +/- sig_frc ==")
    out["decline"] = {"quicklook": decline_block(ql_rows, "Quick Look")}
    if se_rows:
        out["decline"]["single_epoch"] = decline_block(se_rows, "Single Epoch")
    print("  (no flux-scale correction applied; all epochs here are post-1.1,"
          " for which the QL peak-flux deficit is the same nominal ~8%)")

    if a.wide:
        print("\n== Comparison compact sources in wide QL cutouts"
              " (free elliptical-Gaussian fits) ==")
        out["comparison"] = comparison_sources(a.wide)

    if a.png:
        make_png(all_paths, all_rows, a.png)
        print("\nPNG written:", a.png)
    if a.json:
        with open(a.json, "w") as fh:
            json.dump(out, fh, indent=1)
        print("JSON written:", a.json)


if __name__ == "__main__":
    main()
