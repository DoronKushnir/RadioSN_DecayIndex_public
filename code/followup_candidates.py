"""Which census objects, besides SN 1979C, would repay a new radio epoch?

For every object whose headline window starts later than 3 yr and whose margin
over the floor is below +0.5 or within 2 sigma of zero, this script takes the
headline fit and computes, with no number typed in:

  * the last fitted epoch (calendar year and age), the latest epoch of any
    kind in the archive, and the age at EPOCH;
  * the flux at NU_OBS extrapolated to EPOCH along the fitted power law, and
    along the floor (slope -3/2 (1+alpha)) from the last fitted epoch;
  * the error of the margin expected after adding one epoch at EPOCH with
    fluxes at the two frequencies FREQS and a fractional error ERR (design-
    matrix forecast; existing errors scaled by sqrt(max(1, chi2/dof)) as in
    the census, the new points placed on the present best fit).

The forecast says how much a new epoch tightens the test if the decline
continues as fitted; it is not a prediction that it does.

Output: followup_candidates_output.txt (stdout), data/followup_candidates.json
"""
import contextlib
import csv
import datetime
import io
import json
from pathlib import Path

import numpy as np

from bound_test import read_table, select, fit_joint, bound_margin
import robustness
from robustness import HEADLINE

ROOT = Path(__file__).resolve().parents[1]
EPOCH = 2027.5            # calendar year of the assumed new epoch
FREQS = (3.0, 10.0)       # GHz (VLA S and X bands)
NU_OBS = 6.0              # GHz, frequency of the quoted flux
ERR = 0.10                # fractional flux error of the new points
T_START = 3.0             # yr: headline window must start later than this


def year(date):
    d = datetime.date.fromisoformat(date)
    return d.year + (d.timetuple().tm_yday - 0.5) / 365.25


def headline(name):
    kw = robustness.headline(name)
    with contextlib.redirect_stdout(io.StringIO()):
        return select(read_table(name), **kw)


def forecast(rows, t_new):
    """Margin error after adding FREQS at age t_new (points on the best fit)."""
    p, V, chi2, dof = fit_joint(rows)
    scale = np.sqrt(max(1.0, chi2 / dof))
    t = np.array([r['t'] for r in rows] + [t_new] * len(FREQS))
    nu = np.array([r['nu'] for r in rows] + list(FREQS))
    sig = np.array([scale * r['e'] / r['f'] for r in rows] + [ERR] * len(FREQS))
    X = np.column_stack([np.ones_like(t), np.log(t / t.mean()), -np.log(nu / nu.mean())])
    Vn = np.linalg.inv((X / sig[:, None]).T @ (X / sig[:, None]))
    return float(np.sqrt(Vn[1, 1] + 2.25 * Vn[2, 2] + 3.0 * Vn[1, 2]))


out = []
print('object      N  window(yr)   last obs  age@%.1f  Delta          '
      'sigma(new)  F%.0fGHz fit / floor (mJy)' % (EPOCH, NU_OBS))
for name in HEADLINE:
    rows = headline(name)
    p, V, chi2, dof = fit_joint(rows)
    V = V * max(1.0, chi2 / dof)
    delta, ed = bound_margin(p, V)
    t = np.array([r['t'] for r in rows])
    if t.min() <= T_START or not (delta < 0.5 or abs(delta) < 2 * ed):
        continue
    last = max(rows, key=lambda r: r['t'])
    t0 = year(last['date']) - last['t']
    t_new = EPOCH - t0
    nu = np.array([r['nu'] for r in rows])
    t_piv, nu_piv = np.exp(np.mean(np.log(t))), np.exp(np.mean(np.log(nu)))
    b, alpha = p[1], p[2]
    f_last = np.exp(p[0] + b * np.log(last['t'] / t_piv) - alpha * np.log(NU_OBS / nu_piv))
    f_fit = f_last * (t_new / last['t']) ** b
    f_floor = f_last * (t_new / last['t']) ** (-1.5 * (1 + alpha))
    s_new = forecast(rows, t_new)
    with open(ROOT / 'data' / f'{name}.csv') as f:   # latest archived row of any kind
        last_archive = max(year(r['date_iso']) for r in csv.DictReader(f))
    rec = dict(name=name, N=len(rows), last_archive_year=last_archive, t_min=float(t.min()), t_max=float(t.max()),
               last_year=year(last['date']), age_new=float(t_new),
               delta=float(delta), ed=float(ed), ed_forecast=s_new,
               flux_fit_mJy=float(f_fit), flux_floor_mJy=float(f_floor),
               nu_obs=NU_OBS, epoch=EPOCH)
    out.append(rec)
    print('%-10s %3d  %5.1f-%-5.1f  %7.1f (archive %6.1f)  %6.1f   %+.2f +- %.2f   %.2f      %.3g / %.3g'
          % (name, len(rows), t.min(), t.max(), rec['last_year'], last_archive, t_new, delta, ed,
             s_new, f_fit, f_floor))
(ROOT / 'data' / 'followup_candidates.json').write_text(json.dumps(out, indent=2) + '\n')
