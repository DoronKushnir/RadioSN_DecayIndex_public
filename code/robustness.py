"""
Robustness of the headline census fits (referee round, 2026-12).

The headline fit of each object (bound_test.py, windows in cases.py) is a
single power law in time and frequency, fitted in log space, with the
covariance scaled by max(1, chi2/dof). That error is conditional on the
power-law model and on the selection. This script quantifies how the margin

    Delta = b + (3/2)(1 + alpha)

responds to the choices that the formal error does not cover:

  log        headline fit (reproduced from bound_test.py)
  flux       Gaussian likelihood in flux (not log flux) for the same points
  flux+lim   the same, with the non-detections inside the window added through
             a censored likelihood: a limit L = n sigma contributes
             Phi((L - F_model)/sigma) (referee round 2; it replaces the earlier
             F = 0 +/- sigma treatment, which pulled the model towards zero).
             n is taken from the source where stated; where it is not, the fit
             is run for n = 3 and for n = 2 and both are reported. Rows
             published as a formal flux with an error (for example
             0.03 +/- 0.12 mJy) enter as Gaussian measurements.
  cal5       headline fit with 5 per cent of the flux added in quadrature to
             every error (sensitivity to a missing calibration term)
  forced     for tables cut at a signal-to-noise ratio: flux-space fit of all
             formal fluxes in the window, including those below the cut and
             negative ones (the cut selects on the dependent variable)
  hi         only frequencies >= 4.5 GHz (where the selection reaches lower)
  jackknife  range of Delta when each observing date is removed in turn
  curvature  decrease of chi2 when ONE extra term is added to the log model:
             (ln t)^2, ln t ln nu, or (ln nu)^2  (1 extra parameter each).
             These are diagnostics of time curvature, spectral evolution and
             spectral curvature; no significance is claimed for them.

Object-specific variants are listed in EXTRA. Output: data/robustness_results.json
and a printed summary (code/robustness_output.txt via run_all.py).
"""
import csv
import json
import re
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares, minimize
from scipy.special import log_ndtr

from bound_test import DATA, bound_margin, fit_joint, read_table, select
from cases import CASES
from headline_sources import SOURCES

HEADLINE = {   # object -> substring of the headline label in cases.py
    'sn1957d': '1990-2011 (CRB94', 'sn1970g': 'cliff only',
    'sn1978k': 'thin decline, 14-40', 'sn1979c': 'late decline, 21.5-42 yr, >=1.2',
    'sn1980k': 'across the drop', 'sn1986j': 'BB17 fit window',
    'sn1988z': 'late decline, 5.4', 'sn1993j': 'post-break, 8.6',
    'sn1994i': 'decline, 0.15', 'sn1996cr': 'post-turnover',
    'sn2001gd': 'post-break', 'sn2001ig': 'decline, 0.75',
    'sn2003l': 'decline, 0.55', 'sn2003bg': 'final decline',
    'sn2004c': 'decline, 2.0', 'sn2006jd': 'late epochs',
    'sn2008iz': 'clean decline', 'sn2011dh': 'decline, 0.15',
}
from cases_extension import EXT_HEADLINE  # noqa: E402
HEADLINE.update(EXT_HEADLINE)
NU_HI = 4.5


def headline(name):
    (sel,) = [s for lab, s in CASES[name] if HEADLINE[name] in lab]
    return sel


def summary(p, V, chi2, dof):
    """Margin with the covariance scaled by max(1, chi2/dof), as in bound_test."""
    infl = max(1.0, np.sqrt(chi2 / dof)) if dof > 0 else 1.0
    d, ed = bound_margin(p, V)
    return dict(b=float(p[1]), alpha=float(p[2]), delta=float(d), ed=float(infl * ed),
                eb=float(infl * np.sqrt(V[1, 1])), ea=float(infl * np.sqrt(V[2, 2])),
                chi2=float(chi2), dof=int(dof))


def log_fit(rows):
    if len(rows) < 4 or len({r['nu'] for r in rows}) < 2 or len({r['date'] for r in rows}) < 3:
        return None
    try:
        p, V, chi2, dof = fit_joint(rows)
    except np.linalg.LinAlgError:
        return None
    out = summary(p, V, chi2, dof)
    out['N'] = len(rows)
    if out['ed'] > 3:          # degenerate subset (no lever arm): not a measurement
        return None
    return out


def flux_fit(rows):
    """Weighted least squares in flux (Gaussian likelihood in flux)."""
    t = np.array([r['t'] for r in rows])
    nu = np.array([r['nu'] for r in rows])
    f = np.array([r['f'] for r in rows])
    e = np.array([r['e'] for r in rows])
    pos = [r for r in rows if r['f'] > 0]
    p0, *_ = fit_joint(pos)
    tp = np.exp(np.mean(np.log([r['t'] for r in pos])))
    nup = np.exp(np.mean(np.log([r['nu'] for r in pos])))

    def model(p):
        return np.exp(p[0]) * (t / tp) ** p[1] * (nu / nup) ** (-p[2])

    sol = least_squares(lambda p: (model(p) - f) / e, p0, x_scale='jac')
    J = sol.jac
    V = np.linalg.inv(J.T @ J)
    out = summary(sol.x, V, float(np.sum(sol.fun ** 2)), len(f) - 3)
    out['N'] = len(f)
    return out


def censored_fit(rows, limits, n_unknown=3.0):
    """Flux-space fit with censored non-detections.

    -2 ln L = sum ((F - M)/sigma)^2 - 2 sum ln Phi((L - M)/sigma_L),
    where a limit quoted at n sigma has sigma_L = L/n. Limits whose level the
    source does not state use n = n_unknown. The covariance is the inverse
    Hessian of -ln L, scaled by max(1, chi2/dof) of the detections.
    """
    t = np.array([r['t'] for r in rows]); nu = np.array([r['nu'] for r in rows])
    f = np.array([r['f'] for r in rows]); e = np.array([r['e'] for r in rows])
    lt = np.array([l['t'] for l in limits]); lnu = np.array([l['nu'] for l in limits])
    L = np.array([l['L'] for l in limits])
    sL = np.array([l['L'] / (l['n'] or n_unknown) for l in limits])
    pos = [r for r in rows if r['f'] > 0]
    p0, *_ = fit_joint(pos)
    tp = np.exp(np.mean(np.log([r['t'] for r in pos])))
    nup = np.exp(np.mean(np.log([r['nu'] for r in pos])))

    def m(p, t_, nu_):
        return np.exp(p[0]) * (t_ / tp) ** p[1] * (nu_ / nup) ** (-p[2])

    def chi2_det(p):
        return float(np.sum(((m(p, t, nu) - f) / e) ** 2))

    def nll(p):
        return 0.5 * chi2_det(p) - float(np.sum(log_ndtr((L - m(p, lt, lnu)) / sL)))

    sol = minimize(nll, p0, method='Nelder-Mead',
                   options=dict(xatol=1e-7, fatol=1e-10, maxiter=20000, maxfev=20000))
    sol = minimize(nll, sol.x, method='BFGS')
    p = sol.x
    H = np.empty((3, 3))
    h = 1e-4 * np.maximum(1.0, np.abs(p))
    for i in range(3):
        for j in range(3):
            ei, ej = np.eye(3)[i] * h[i], np.eye(3)[j] * h[j]
            H[i, j] = (nll(p + ei + ej) - nll(p + ei - ej) - nll(p - ei + ej)
                       + nll(p - ei - ej)) / (4 * h[i] * h[j])
    V = np.linalg.inv(H)
    out = summary(p, V, chi2_det(p), len(f) - 3)
    out['N'] = len(f)
    return out


LEVEL = re.compile(r'(\d(?:\.\d)?)\s*-?\s*sigma')


def read_limits(name, sel):
    """Non-detections inside the window of a selection.

    Returns (limits, formal): limits are dicts t, nu, L, n (n = None when the
    source does not state the confidence level); formal are rows published as
    flux +/- error without a stated level, which enter as measurements.
    """
    limits, formal = [], []
    with open(DATA / f'{name}.csv') as fh:
        for r in csv.DictReader(fh):
            if not int(r.get('limit_flag') or 0):
                continue
            t, nu = float(r['age_yr']), float(r['freq_GHz'])
            if not (sel['t_min'] <= t <= sel['t_max']):
                continue
            if sel.get('bands') and not any(lo <= nu <= hi and a <= t <= z
                                            for lo, hi, a, z in sel['bands']):
                continue
            if any(s in r['reference'] for s in sel.get('exclude_refs', ())):
                continue
            if sel.get('nu_min') is not None and nu < sel['nu_min']:
                continue
            if sel.get('nu_max') is not None and nu > sel['nu_max']:
                continue
            if any(tag in r['notes'] for tag in sel.get('exclude_notes', ())):
                continue
            lev = LEVEL.search(r['notes'].lower())
            flux = float(r['flux_mJy'])
            err = float(r['err_mJy']) if r['err_mJy'] else None
            if err and flux / err >= 1.9:
                # limit tabulated together with its 1 sigma: the level is their ratio
                limits.append(dict(t=t, nu=nu, L=flux, n=flux / err))
            elif err:
                # published as a formal flux (e.g. 0.03 +/- 0.12 mJy)
                formal.append(dict(t=t, nu=nu, f=flux, e=err))
            elif lev:
                limits.append(dict(t=t, nu=nu, L=flux, n=float(lev.group(1))))
            else:
                limits.append(dict(t=t, nu=nu, L=flux, n=None))
    return limits, formal


def read_forced(name, sel):
    """All formal fluxes of a selection that has a signal-to-noise cut,
    including the rows below the cut and non-positive fluxes."""
    rows = []
    with open(DATA / f'{name}.csv') as fh:
        for r in csv.DictReader(fh):
            if int(r.get('limit_flag') or 0):
                continue
            try:
                f_, e_ = float(r['flux_mJy']), float(r['err_mJy'])
            except (ValueError, TypeError):
                continue
            if e_ <= 0:
                continue
            rows.append(dict(id=r['obs_id'], date=r['date_iso'], t=float(r['age_yr']),
                             nu=float(r['freq_GHz']), f=1.0, e=1.0, f_true=f_, e_true=e_,
                             comp=(r.get('component') or 'total').strip() or 'total',
                             ref=r.get('reference', ''), notes=r.get('notes', '')))
    s2 = dict(sel, min_snr=None, sources=None)
    return [dict(r, f=r['f_true'], e=r['e_true']) for r in select(rows, **s2)]


def cal_fit(rows, frac=0.05):
    return log_fit([dict(r, e=float(np.hypot(r['e'], frac * r['f']))) for r in rows])


def curvature(rows):
    """chi2 decrease for one extra term in the log-space model."""
    t = np.array([r['t'] for r in rows]); nu = np.array([r['nu'] for r in rows])
    f = np.array([r['f'] for r in rows]); e = np.array([r['e'] for r in rows])
    lt = np.log(t / np.exp(np.mean(np.log(t))))
    ln = np.log(nu / np.exp(np.mean(np.log(nu))))
    w, y = f / e, np.log(f)
    base = np.column_stack([np.ones_like(lt), lt, -ln])

    def chi2(X):
        Xw = X * w[:, None]
        p, *_ = np.linalg.lstsq(Xw, y * w, rcond=None)
        return float(np.sum((y * w - Xw @ p) ** 2))

    c0, out = chi2(base), {}
    for key, col in (('tt', lt ** 2), ('tnu', lt * ln), ('nunu', ln ** 2)):
        if len(rows) > 4 and np.ptp(col) > 0 and np.linalg.matrix_rank(
                np.column_stack([base, col])) == 4:
            out[key] = c0 - chi2(np.column_stack([base, col]))
        else:
            out[key] = None
    return out


def jackknife(rows):
    dates = sorted({r['date'] for r in rows})
    vals = []
    for d in dates:
        fit = log_fit([r for r in rows if r['date'] != d])
        if fit:
            vals.append(fit['delta'])
    return (min(vals), max(vals)) if len(vals) >= 3 else None


# ---------------------------------------------------------------------------
# Object-specific variants: (label, function(all_rows, headline_selection) -> rows)
# ---------------------------------------------------------------------------
def shifted(dt):
    """Explosion epoch moved by dt years (ages become t - dt)."""
    def f(rows, sel):
        moved = [dict(r, t=r['t'] - dt) for r in rows]
        s = dict(sel, t_min=sel['t_min'] - dt, t_max=sel['t_max'] - dt)
        return select(moved, **s)
    return f


def with_sel(**change):
    return lambda rows, sel: select(rows, **dict(sel, **change))


# SN 1988Z: clumpy-CSM free-free optical depth of Williams et al. (2002, table 3),
# tau = K3 (nu/5 GHz)^-2.1 (t/1 d)^delta'. Fluxes are divided by the attenuation
# factor of their clumpy-absorber model, (1 - exp(-tau))/tau.
W02_K3, W02_DELTA = 3.19e8, -2.87


def williams_corrected(rows, sel):
    out = []
    for r in select(rows, **sel):
        tau = W02_K3 * (r['nu'] / 5.0) ** -2.1 * (r['t'] * 365.25) ** W02_DELTA
        att = (1 - np.exp(-tau)) / tau
        out.append(dict(r, f=r['f'] / att, e=r['e'] / att))
    return out


EXTRA = {
    'sn1986j': [('nu >= 1.2 GHz (drops the 0.32 GHz point)', with_sel(nu_min=1.2)),
                ('explosion 1.1 yr earlier', shifted(-1.1)),
                ('explosion 1.1 yr later', shifted(+1.1))],
    'sn1988z': [('corrected for the Williams+02 clumpy absorption', williams_corrected),
                ('later half, 6.5-12.2 yr', with_sel(t_min=6.5))],
    'sn1993j': [('nu >= 8 GHz', with_sel(nu_min=8.0)),
                ('late half, 10.5-13.6 yr', with_sel(t_min=10.5))],
    'sn1979c': [('with the 0.146 GHz point', with_sel(nu_min=0.1))],
    'sn1957d': [('Stockdale06 reduction of the 1990 observation',
                 with_sel(exclude_ids=('sn1957d-010',), sources=None))],
    'sn1996cr': [('with the two RACS catalogue points',
                  with_sel(exclude_refs=(), sources=None)),
                 # Meunier+13 list two 2.1 GHz fluxes for 2011 May 9 without
                 # saying how they differ: keep only one of them
                 ('one of the two 2011 May 9 2.1 GHz entries',
                  with_sel(exclude_ids=('sn1996cr-103',), independent=()))],
}


# Extension objects: the non-headline windows of cases_extension.py are the variants.
from cases_extension import EXTENSION  # noqa: E402
for _n, _cases in EXTENSION.items():
    EXTRA[_n] = [(_lab, (lambda rows, sel, _s=_s: select(rows, **_s)))
                 for _lab, _s in _cases[1:]]


def fmt(v):
    return ('%+.2f +/- %.2f' % (v['delta'], v['ed'])) if v else '   --'


if __name__ == '__main__':
    results = {}
    print('%-9s %3s %-15s %-15s %-15s %-15s %-13s %s' % (
        'object', 'N', 'log (headline)', 'flux', 'flux+limits', 'nu>=4.5 GHz',
        'jackknife', 'chi2 drop: tt / tnu / nunu'))
    for name in HEADLINE:
        sel = headline(name)
        allrows = read_table(name)
        rows = select(allrows, **sel)
        got = tuple(sorted({r['ref'] for r in rows}))
        assert got == SOURCES[name], f'{name}: sources of the headline fit changed: {got}'
        lims, formal = read_limits(name, sel)
        n_unk = sum(1 for l in lims if l['n'] is None)
        res = dict(log=log_fit(rows), flux=flux_fit(rows), n_limits=len(lims) + len(formal),
                   n_unknown=n_unk, snr_min=min(r['f'] / r['e'] for r in rows))
        both = rows + formal
        res['flux_lim'] = censored_fit(both, lims, 3.0) if (lims or formal) else None
        res['flux_lim2'] = censored_fit(both, lims, 2.0) if n_unk else None
        res['cal5'] = cal_fit(rows)
        res['forced'] = None
        if sel.get('min_snr'):
            fr = read_forced(name, sel)
            res['n_forced'] = len(fr) - len(rows)
            res['forced'] = flux_fit(fr) if len(fr) > len(rows) else None
        hi = [r for r in rows if r['nu'] >= NU_HI]
        res['hi'] = log_fit(hi) if 0 < len(hi) < len(rows) else None
        res['jackknife'] = jackknife(rows)
        res['curvature'] = curvature(rows)
        res['extra'] = {lab: log_fit(fn(allrows, sel)) for lab, fn in EXTRA.get(name, [])}
        results[name] = res
        jk = res['jackknife']
        cv = res['curvature']
        print('%-9s %3d %-15s %-15s %-15s %-15s %-13s %s' % (
            name, len(rows), fmt(res['log']), fmt(res['flux']), fmt(res['flux_lim']),
            fmt(res['hi']), ('%+.2f..%+.2f' % jk) if jk else '   --',
            ' / '.join('--' if cv[k] is None else '%.1f' % cv[k] for k in ('tt', 'tnu', 'nunu'))))
        print('            5 per cent error floor: %s (chi2/dof=%.1f/%d)   limits: %d (%d of unknown level%s)%s' % (
            fmt(res['cal5']), res['cal5']['chi2'], res['cal5']['dof'], res['n_limits'], n_unk,
            (', 2 sigma assumed: ' + fmt(res['flux_lim2'])) if n_unk else '',
            ('   all formal fluxes (+%d): %s' % (res['n_forced'], fmt(res['forced']))) if res['forced'] else ''))
        for lab, v in res['extra'].items():
            print('            %-52s %s  (N=%s, chi2/dof=%s)' % (
                lab, fmt(v), v and v['N'], v and '%.1f/%d' % (v['chi2'], v['dof'])))
    (DATA / 'robustness_results.json').write_text(json.dumps(results, indent=1) + '\n')
    print('wrote data/robustness_results.json')
