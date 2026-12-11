"""
Refit (b, alpha) from tabulated radio fluxes, restricted to optically thin epochs,
and test the decay-index bound  b >= -(3/2)(1+alpha).

Data: data/<object>.csv with columns
    date_iso, age_yr, freq_GHz, flux_mJy, err_mJy, limit_flag, [component,] instrument,
    reference, notes
(limit_flag=1 rows are upper limits and are excluded from fits; extra columns ignored.)

Model (joint fit over a window [t_min, t_max] in years):
    ln F = ln A + b ln(t/t_piv) - alpha ln(nu/nu_piv)
Linear least squares in log space with sigma_lnF = err/flux; returns the full
covariance of (lnA, b, alpha), so the bound margin
    delta = b + 1.5 (1 + alpha)
carries the b-alpha correlation:  var(delta) = V_bb + 2.25 V_aa + 3 V_ba.
delta < 0 is a violation; significance = -delta/sigma_delta.

A bootstrap (resampling epochs, not points, to respect same-day correlations) is run
as a cross-check on the analytic errors.
"""
import csv
import sys
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parent.parent / 'data'
RNG = np.random.default_rng(20260904)


def read_table(name):
    rows, skipped = [], 0
    with open(DATA / f'{name}.csv') as f:
        for r in csv.DictReader(f):
            if int(r.get('limit_flag') or 0):
                continue
            try:
                f_mjy, e_mjy = float(r['flux_mJy']), float(r['err_mJy'])
            except (ValueError, TypeError):
                skipped += 1          # no quoted error (or blank flux): unusable in a weighted fit
                continue
            if f_mjy <= 0 or e_mjy <= 0:
                skipped += 1          # nondetection, or no usable uncertainty
                continue
            rows.append(dict(t=float(r['age_yr']), nu=float(r['freq_GHz']),
                             f=f_mjy, e=e_mjy,
                             comp=(r.get('component') or 'total').strip() or 'total',
                             ref=r.get('reference', ''), notes=r.get('notes', '')))
    if skipped:
        print(f'  ({skipped} rows without usable flux/err skipped)')
    return rows


def select(rows, t_min, t_max, component=None, exclude_notes=(), freqs=None,
           nu_min=None, nu_max=None):
    out = []
    for r in rows:
        if not (t_min <= r['t'] <= t_max):
            continue
        if component and r['comp'] != component:
            continue
        if any(tag in r['notes'] for tag in exclude_notes):
            continue
        if freqs and not any(abs(r['nu'] - nu) / nu < 0.25 for nu in freqs):
            continue
        if nu_min is not None and r['nu'] < nu_min:
            continue
        if nu_max is not None and r['nu'] > nu_max:
            continue
        out.append(r)
    return out


def fit_joint(rows):
    """Weighted linear LSQ for (lnA, b, alpha); returns params, covariance, chi2, dof."""
    t = np.array([r['t'] for r in rows])
    nu = np.array([r['nu'] for r in rows])
    f = np.array([r['f'] for r in rows])
    e = np.array([r['e'] for r in rows])
    t_piv, nu_piv = np.exp(np.mean(np.log(t))), np.exp(np.mean(np.log(nu)))
    X = np.column_stack([np.ones_like(t), np.log(t / t_piv), -np.log(nu / nu_piv)])
    y, w = np.log(f), f / e                      # sigma_lnF = e/f
    Xw, yw = X * w[:, None], y * w
    V = np.linalg.inv(Xw.T @ Xw)
    p = V @ Xw.T @ yw
    chi2 = float(np.sum((yw - Xw @ p) ** 2))
    return p, V, chi2, len(rows) - 3


def bound_margin(p, V):
    b, alpha = p[1], p[2]
    delta = b + 1.5 * (1 + alpha)
    var = V[1, 1] + 2.25 * V[2, 2] + 3.0 * V[1, 2]
    return delta, np.sqrt(var)


def robust_std(x):
    """Half the 16-84 percentile span -- immune to the wild tails that degenerate
    resamples produce when only a handful of epochs exist."""
    lo, hi = np.percentile(x, [15.865, 84.135])
    return 0.5 * (hi - lo)


def bootstrap(rows, n=4000):
    """Resample whole epochs (grouped by age_yr) with replacement. Only meaningful
    when the number of distinct epochs is >~ 8; below that it is reported but
    should not be quoted."""
    epochs = sorted({r['t'] for r in rows})
    by_epoch = {t: [r for r in rows if r['t'] == t] for t in epochs}
    deltas, bs, alphas = [], [], []
    for _ in range(n):
        pick = RNG.choice(epochs, size=len(epochs), replace=True)
        sample = [r for t in pick for r in by_epoch[t]]
        tt = {r['t'] for r in sample}
        nn = {r['nu'] for r in sample}
        if len(tt) < 3 or len(nn) < 2:
            continue
        try:
            p, V, _, _ = fit_joint(sample)
        except np.linalg.LinAlgError:
            continue
        bs.append(p[1]); alphas.append(p[2])
        deltas.append(p[1] + 1.5 * (1 + p[2]))
    if not deltas:
        return (np.nan,) * 3, len(epochs)
    return (robust_std(bs), robust_std(alphas), robust_std(deltas)), len(epochs)


def run_case(name, rows, label):
    if len(rows) < 4:
        print(f'  {label}: only {len(rows)} points -- skipped')
        return None
    p, V, chi2, dof = fit_joint(rows)
    b, alpha = p[1], p[2]
    # scatter beyond the quoted errors (light-curve structure, calibration offsets
    # between instruments) -> inflate all parameter errors by sqrt(chi2/dof)
    infl = max(1.0, np.sqrt(chi2 / dof)) if dof > 0 else 1.0
    eb, ea = infl * np.sqrt(V[1, 1]), infl * np.sqrt(V[2, 2])
    delta, ed0 = bound_margin(p, V)
    ed = infl * ed0
    (sb, sa, sd), n_ep = bootstrap(rows)
    boot_ok = n_ep >= 8
    floor = -1.5 * (1 + alpha)
    sig_boot = (' | boot %.1f sigma' % (-delta / sd)) if (delta < 0 and boot_ok) else ''
    verdict = ('VIOLATED by %.2f  (%.1f sigma%s)' % (-delta, -delta / ed, sig_boot)
               if delta < 0 else 'passes (margin %.2f +/- %.2f)' % (delta, ed))
    print(f'  {label}: N={len(rows)} pts, {n_ep} epochs, chi2/dof={chi2:.1f}/{dof}'
          + (f'  [errors inflated x{infl:.2f}]' if infl > 1 else ''))
    boot_note = '' if boot_ok else ' [too few epochs; do not quote]'
    print(f'     b     = {b:+.3f} +/- {eb:.3f} (boot {sb:.3f}{boot_note})')
    print(f'     alpha = {alpha:+.3f} +/- {ea:.3f} (boot {sa:.3f}{boot_note})   [S ~ nu^-alpha]')
    print(f'     floor = {floor:+.3f};  b - floor = {delta:+.3f} +/- {ed:.3f}  -> {verdict}')
    return dict(name=name, label=label, N=len(rows), b=b, eb=eb, alpha=alpha, ea=ea,
                delta=delta, ed=ed, boot=(sb, sa, sd), chi2=chi2, dof=dof)


# ------------------------------------------------------------------
# Per-object windows are defined in cases.py (kept separate so data-driven
# choices are all in one reviewed place).
if __name__ == '__main__':
    import json
    from cases import CASES   # noqa: E402
    results = []
    for name, variants in CASES.items():
        print('=' * 88)
        print(name)
        print('=' * 88)
        rows = read_table(name)
        print(f'  table: {len(rows)} detections')
        for label, sel in variants:
            results.append(run_case(name, select(rows, **sel), label))
        print()
    # machine-readable dump for the census figure / table
    out = [r for r in results if r]
    with open(DATA / 'census_results.json', 'w') as f:
        json.dump(out, f, indent=1, default=float)
    print(f'wrote data/census_results.json ({len(out)} fits)')
