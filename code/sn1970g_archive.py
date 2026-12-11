#!/usr/bin/env python
"""Forced photometry of SN 1970G (M101 / NGC 5455) in public archive images.

Usage:
    python -I sn1970g_archive.py QL_DIR [--se SE_DIR] [--lotss LOTSS.fits]

QL_DIR  VLASS 3 GHz Quick Look cutouts (*.ql.*tt0.subim.fits and the matching
        *.tt0.rms.subim.fits), radius 0.03 deg around the target.
SE_DIR  VLASS Single Epoch (self-calibrated) cutouts; same visibilities as the
        QL image of the same epoch, so a cross-check, NOT an independent epoch.
LOTSS   LoTSS DR2 144 MHz mosaic cutout (6" beam) - confusion check only.

Cutouts were obtained (2026-12-10) from
  https://ws.cadc-ccda.hia-iha.nrc-cnrc.gc.ca/caom2ops/sync
      ?ID=nrao:VLASS/<file>&CIRCLE=210.753667 54.242528 0.03
  https://lofar-surveys.org/dr2-cutout.fits?pos=210.753667 54.242528&size=3
(approach follows code/vlass_sn1979c.py).

The SN lies ~5" NW of the peak of the H II region NGC 5455 (~1 mJy/beam at
3 GHz in a 2.5" beam), so two forced fits are made per image:
  forced   : beam-shaped Gaussian fixed at the SN position + constant, using
             only pixels within R_FIT = 3.5" (excludes the H II peak)
  forced2  : beam at the SN + beam at the H II pixel peak + constant, r <= 8"
  sig_frc  : 1.4826*MAD of the 'forced' fit repeated on a ~1-beam grid of
             off-source positions 15-50" away, > 15" from the H II peak
  rms_ann  : 1.4826*MAD of the pixels in that same region
  rms_map  : pipeline rms image at the target (if the rms cutout is present)
"""
import argparse
import glob
import os
import warnings

import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS, FITSFixedWarning

warnings.simplefilter("ignore", FITSFixedWarning)

# Radio position (Stockdale et al. 2001: 14h03m00.88s +/-0.01s, +54d14'33.1"
# +/-0.2"; Dittmann et al. 2014: 14:03:00.89 +/-0.01, +54:14:33.10 +/-0.1)
RA_SN = (14 + 3 / 60.0 + 0.88 / 3600.0) * 15.0
DEC_SN = 54 + 14 / 60.0 + 33.1 / 3600.0
JD_EXPLOSION = 2440797.5      # 1970 July 30.0
YEAR = 365.25
R_FIT = 3.5                   # arcsec
R_FIT2 = 8.0
ANN = (15.0, 50.0)
HII_EXCL = 15.0
# model predictions at 5 GHz for 2026.9 [uJy] and assumed spectral indices
PRED_5GHZ = {"steep fossil (t^-4.2)": 9.0, "shallow (t^-1.5)": 22.0}
ALPHAS = (-0.24, -0.6, -0.8)  # F ~ nu^alpha; -0.6 adopted, others bracket


def load(path):
    with fits.open(path) as hdul:
        hdr = hdul[0].header
        data = np.squeeze(hdul[0].data).astype(float)
    return data, hdr, WCS(hdr).celestial


def beam_model(dx, dy, bmaj, bmin, bpa_deg):
    th = np.deg2rad(bpa_deg)
    u = dx * np.sin(th) + dy * np.cos(th)
    v = dx * np.cos(th) - dy * np.sin(th)
    k = 4.0 * np.log(2.0)
    return np.exp(-k * (u ** 2 / bmaj ** 2 + v ** 2 / bmin ** 2))


def mad_sigma(x):
    x = x[np.isfinite(x)]
    return 1.4826 * np.median(np.abs(x - np.median(x)))


def forced_amp(data, dE, dN, beam, r_fit, extra=None):
    """Amplitude of a beam at (0,0) + const [+ beam at extra=(dE,dN)]."""
    m = (np.hypot(dE, dN) <= r_fit) & np.isfinite(data)
    if m.sum() < 8:
        return np.nan, np.nan, np.nan
    cols = [beam_model(dE[m], dN[m], *beam), np.ones(m.sum())]
    if extra is not None:
        cols.append(beam_model(dE[m] - extra[0], dN[m] - extra[1], *beam))
    sol, *_ = np.linalg.lstsq(np.column_stack(cols), data[m], rcond=None)
    return sol[0], sol[1], (sol[2] if extra is not None else np.nan)


def measure(path, rms_path=None):
    data, hdr, wcs = load(path)
    pix = abs(hdr["CDELT1"]) * 3600.0
    beam = (hdr["BMAJ"] * 3600, hdr["BMIN"] * 3600, hdr["BPA"])
    x0, y0 = [float(v) for v in wcs.all_world2pix(RA_SN, DEC_SN, 0)]
    yy, xx = np.indices(data.shape)
    dE, dN = -(xx - x0) * pix, (yy - y0) * pix
    r = np.hypot(dE, dN)

    # H II region peak: brightest pixel 3-12" from the SN
    mh = (r > 3.0) & (r < 12.0)
    hy, hx = np.unravel_index(np.nanargmax(np.where(mh, data, -np.inf)),
                              data.shape)
    hii = (float(dE[hy, hx]), float(dN[hy, hx]))
    r_hii = np.hypot(dE - hii[0], dN - hii[1])

    amp, const, _ = forced_amp(data, dE, dN, beam, R_FIT)
    amp2, const2, amp_hii = forced_amp(data, dE, dN, beam, R_FIT2, extra=hii)

    m_off = (r >= ANN[0]) & (r <= ANN[1]) & (r_hii > HII_EXCL)
    step = max(1, int(round(beam[0] / pix)))
    amps = []
    for jy in range(0, data.shape[0], step):
        for jx in range(0, data.shape[1], step):
            if m_off[jy, jx]:
                a, _, _ = forced_amp(data, -(xx - jx) * pix, (yy - jy) * pix,
                                     beam, R_FIT)
                amps.append(a)
    amps = np.array(amps)
    sig = mad_sigma(amps)

    rms_map = np.nan
    if rms_path and os.path.exists(rms_path):
        rd, _, rw = load(rms_path)
        rx, ry = [int(round(float(v)))
                  for v in rw.all_world2pix(RA_SN, DEC_SN, 0)]
        rms_map = float(rd[ry, rx])

    t = Time(hdr["DATE-OBS"], scale="utc")
    name = os.path.basename(path).replace("cut_", "")
    return dict(
        file=name, epoch=name.split("VLASS")[1][:3],
        product="SE" if ".se." in name else "QL", date=hdr["DATE-OBS"][:10],
        age=(t.jd - JD_EXPLOSION) / YEAR, beam=beam, pix=pix,
        pixval=float(data[int(round(y0)), int(round(x0))]),
        forced=float(amp), const=float(const), forced2=float(amp2),
        hii_amp=float(amp_hii), hii_peak=float(data[hy, hx]), hii_off=hii,
        sig=float(sig), n_off=int(amps.size),
        off_median=float(np.median(amps)), rms_ann=float(mad_sigma(data[m_off])),
        rms_map=rms_map)


def table(rows):
    print("  ep  prod date        age[yr] beam[\"]    PA   pixval  forced "
          "forced2 sig_frc rms_ann rms_map  S/N  3sigUL | HII peak  dE   dN  "
          "| off-src median (N)")
    for r in rows:
        ul = max(r["forced"], 0.0) + 3 * r["sig"]
        print(f"  {r['epoch']} {r['product']:3s}  {r['date']}  {r['age']:6.2f} "
              f"{r['beam'][0]:.2f}x{r['beam'][1]:.2f} {r['beam'][2]:5.0f}  "
              f"{r['pixval']*1e3:6.3f}  {r['forced']*1e3:6.3f}  "
              f"{r['forced2']*1e3:6.3f}  {r['sig']*1e3:6.3f}  "
              f"{r['rms_ann']*1e3:6.3f}  {r['rms_map']*1e3:6.3f} "
              f"{r['forced']/r['sig']:5.1f}  {ul*1e3:6.3f} | "
              f"{r['hii_peak']*1e3:6.3f} {r['hii_off'][0]:+5.1f} "
              f"{r['hii_off'][1]:+5.1f} | {r['off_median']*1e3:+.3f} "
              f"({r['n_off']})")


def collect(d):
    paths = sorted(p for p in glob.glob(os.path.join(d, "*tt0.subim.fits"))
                   if ".rms." not in p)
    return [measure(p, p.replace(".tt0.subim.fits", ".tt0.rms.subim.fits"))
            for p in paths]


def stack(rows, label):
    f = np.array([r["forced"] for r in rows])
    s = np.array([r["sig"] for r in rows])
    w = 1.0 / s ** 2
    mean, err = np.sum(w * f) / np.sum(w), 1.0 / np.sqrt(np.sum(w))
    age = np.sum(w * np.array([r["age"] for r in rows])) / np.sum(w)
    chi2 = np.sum(w * (f - mean) ** 2)
    ul = max(mean, 0.0) + 3 * err
    print(f"  {label}: N={len(rows)}, weighted mean forced flux = "
          f"{mean*1e3:+.3f} +/- {err*1e3:.3f} mJy  (S/N {mean/err:+.1f}; "
          f"chi2={chi2:.1f} for {len(rows)-1} dof; weighted mean age "
          f"{age:.1f} yr)")
    print(f"    3-sigma upper limit (max(F,0)+3 sigma): {ul*1e6:.0f} uJy at 3 GHz")
    return mean, err, ul


def compare(ul3, age_ul):
    print("\n== Comparison with the two 5 GHz predictions for 2026.9 ==")
    print("  (predictions scaled from 5 to 3 GHz as F ~ nu^alpha; the VLASS"
          " limit scaled from 3 to 5 GHz the same way)")
    for a in ALPHAS:
        k = (3.0 / 5.0) ** a
        tag = "  <- adopted" if a == -0.6 else ""
        print(f"  alpha = {a:+.2f}: 3 GHz / 5 GHz = {k:.3f}{tag}")
        print(f"     VLASS 3-sigma limit {ul3*1e6:.0f} uJy @3 GHz -> "
              f"{ul3*1e6/k:.0f} uJy @5 GHz")
        for nm, p in PRED_5GHZ.items():
            print(f"     {nm:22s}: {p:.0f} uJy @5 GHz -> {p*k:.1f} uJy @3 GHz;"
                  f" limit / prediction = {ul3*1e6/(p*k):.0f}x")
    print("  The two predictions were made for 2026.9; at the VLASS epochs"
          " (2017.9-2025.7) both models are brighter,")
    print("  but by < x2 for the shallow law and still far below the limit"
          " for either (Dittmann+14: 35 uJy at 5 GHz in 2011).")


def lotss(path):
    data, hdr, wcs = load(path)
    pix = abs(hdr["CDELT2"]) * 3600.0
    x0, y0 = [float(v) for v in wcs.all_world2pix(RA_SN, DEC_SN, 0)]
    yy, xx = np.indices(data.shape)
    dE, dN = -(xx - x0) * pix, (yy - y0) * pix
    r = np.hypot(dE, dN)
    bmaj = hdr.get("BMAJ", 6.0 / 3600) * 3600
    iy, ix = np.unravel_index(np.nanargmax(np.where(r < 15, data, -np.inf)),
                              data.shape)
    print(f"  file {os.path.basename(path)}: shape {data.shape}, pixel "
          f"{pix:.2f}\", beam {bmaj:.1f}\", BUNIT {hdr.get('BUNIT')}")
    print(f"  pixel value at SN position      : "
          f"{data[int(round(y0)), int(round(x0))]*1e3:.2f} mJy/beam")
    print(f"  brightest pixel within 15\"       : {data[iy, ix]*1e3:.2f} "
          f"mJy/beam at dE={dE[iy, ix]:+.1f}\" dN={dN[iy, ix]:+.1f}\" "
          f"({r[iy, ix]:.1f}\" from the SN)")
    far = r > 60
    print(f"  1.4826*MAD of pixels > 60\" away  : {mad_sigma(data[far])*1e3:.3f}"
          " mJy/beam (includes M101 disc emission)")
    print("  -> the SN lies about one 6\" beam from the H II region peak, on"
          " its wing (mJy level); no SN flux or useful limit can be extracted.")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ql_dir")
    ap.add_argument("--se")
    ap.add_argument("--lotss")
    a = ap.parse_args()

    print("SN 1970G forced photometry in public archive images")
    print(f"Target (J2000): RA {RA_SN:.6f} deg, Dec {DEC_SN:.6f} deg;"
          " explosion 1970 July 30.0; ages in Julian years")
    print(f"All fluxes in mJy/beam. forced: beam at SN + const, r<={R_FIT}\";"
          f" forced2: + beam at H II peak, r<={R_FIT2}\";")
    print(f"sig_frc: MAD scatter of 'forced' at off-source positions "
          f"{ANN[0]:.0f}-{ANN[1]:.0f}\" away and >{HII_EXCL:.0f}\" from the "
          "H II peak; 3sigUL = max(forced,0)+3*sig_frc.")
    print("No QL flux-scale correction applied (QL peak fluxes are low by"
          " ~15% in epoch 1.1 and ~8% later; Lacy et al. 2020,")
    print("VLASS Memo 13) - irrelevant at the depth reached here.\n")

    print("== VLASS Quick Look (3 GHz) ==")
    ql = collect(a.ql_dir)
    table(ql)
    se = []
    if a.se:
        print("\n== VLASS Single Epoch (3 GHz; same visibilities as QL of the"
              " same epoch) ==")
        se = collect(a.se)
        table(se)

    print("\n== Stacks (inverse-variance weighted mean of 'forced') ==")
    _, _, ul = stack(ql, "QL epochs 1.1+2.1+3.1+4.1")
    if se:
        best = [r for r in ql if r["epoch"] not in {s["epoch"] for s in se}] + se
        _, _, ul_b = stack(sorted(best, key=lambda r: r["age"]),
                           "SE where available (2.1, 3.1) + QL otherwise")
        ul = max(ul, ul_b)   # quote the more conservative of the two
    print(f"  adopted (more conservative) 3-sigma limit: {ul*1e6:.0f} uJy")
    compare(ul, None)

    if a.lotss:
        print("\n== LoTSS DR2 (144 MHz, 6\" beam) - confusion check ==")
        lotss(a.lotss)


if __name__ == "__main__":
    main()
