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
  flux+lim   the same, with the upper limits inside the window added as
             F = 0 +/- sigma (sigma = quoted error, or limit/3 for the
             3-sigma limits tabulated without one)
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
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

from bound_test import DATA, bound_margin, fit_joint, read_table, select
from cases import CASES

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


def flux_fit(rows, limits=()):
    """Weighted least squares in flux; limits enter as F = 0 +/- sigma."""
    t = np.array([r['t'] for r in rows] + [l['t'] for l in limits])
    nu = np.array([r['nu'] for r in rows] + [l['nu'] for l in limits])
    f = np.array([r['f'] for r in rows] + [0.0] * len(limits))
    e = np.array([r['e'] for r in rows] + [l['e'] for l in limits])
    p0, *_ = fit_joint(rows)
    tp = np.exp(np.mean(np.log([r['t'] for r in rows])))
    nup = np.exp(np.mean(np.log([r['nu'] for r in rows])))

    def model(p):
        return np.exp(p[0]) * (t / tp) ** p[1] * (nu / nup) ** (-p[2])

    sol = least_squares(lambda p: (model(p) - f) / e, p0, x_scale='jac')
    J = sol.jac
    V = np.linalg.inv(J.T @ J)
    out = summary(sol.x, V, float(np.sum(sol.fun ** 2)), len(f) - 3)
    out['N'] = len(f)
    return out


def read_limits(name, sel):
    out = []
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
            try:
                sig = float(r['err_mJy'])
            except ValueError:
                sig = float(r['flux_mJy']) / 3.0       # tabulated 3-sigma limit
            out.append(dict(t=t, nu=nu, e=sig))
    return out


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
        lims = read_limits(name, sel)
        res = dict(log=log_fit(rows), flux=flux_fit(rows),
                   flux_lim=flux_fit(rows, lims) if lims else None, n_limits=len(lims),
                   snr_min=min(r['f'] / r['e'] for r in rows))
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
        for lab, v in res['extra'].items():
            print('            %-52s %s  (N=%s, chi2/dof=%s)' % (
                lab, fmt(v), v and v['N'], v and '%.1f/%d' % (v['chi2'], v['dof'])))
    (DATA / 'robustness_results.json').write_text(json.dumps(results, indent=1) + '\n')
    print('wrote data/robustness_results.json')
