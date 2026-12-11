"""Decline and spectral indices of AT2024wpp and SN 2020eyj computed from the
published flux tables archived in data/transient_refits.csv (no fitted index
is published for these windows). Imported by extensions.py.

b:     weighted least squares of ln F on ln t (statistical errors; for two
       points the slope and its propagated error, zero degrees of freedom).
alpha: two-frequency index at one epoch, F ~ nu^-alpha.
"""
import csv
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def rows():
    with open(ROOT / 'data/transient_refits.csv') as fh:
        rd = csv.DictReader(l for l in fh if not l.startswith('#'))
        return [dict(obj=r['object'], t=float(r['t_day']), nu=float(r['nu_GHz']),
                     f=float(r['flux_uJy']), e=float(r['err_uJy']),
                     use=r['use'].split(';')) for r in rd]


def decline(obj, tag):
    sel = [r for r in rows() if r['obj'] == obj and tag in r['use']]
    x = np.log([r['t'] for r in sel])
    y = np.log([r['f'] for r in sel])
    s = np.array([r['e'] / r['f'] for r in sel])
    A = np.column_stack([np.ones_like(x), x]) / s[:, None]
    cov = np.linalg.inv(A.T @ A)
    c = cov @ A.T @ (y / s)
    chi2 = float(np.sum(((y - c[0] - c[1] * x) / s) ** 2))
    return dict(b=float(c[1]), eb=float(np.sqrt(cov[1, 1])), chi2=chi2, dof=len(sel) - 2,
                N=len(sel), t=(min(r['t'] for r in sel), max(r['t'] for r in sel)))


def index(obj, tag):
    lo, hi = sorted((r for r in rows() if r['obj'] == obj and tag in r['use']),
                    key=lambda r: r['nu'])
    d = np.log(hi['nu'] / lo['nu'])
    return dict(alpha=float(np.log(lo['f'] / hi['f']) / d),
                ea=float(np.hypot(lo['e'] / lo['f'], hi['e'] / hi['f']) / d))


REFITS = {
    'AT2024wpp (mm)': dict(decline('at2024wpp', 'b_mm'), **index('at2024wpp', 'alpha_mm')),
    'AT2024wpp (cm, late)': dict(decline('at2024wpp', 'b_cm'), **index('at2024wpp', 'alpha_cm'),
                                 late=index('at2024wpp', 'alpha_cm_late')),
    'SN 2020eyj': decline('sn2020eyj', 'b'),      # alpha: published joint index
}

if __name__ == '__main__':
    for k, v in REFITS.items():
        print('%-22s b = %+.3f +/- %.3f (N=%d, chi2/dof=%.1f/%d, %.1f-%.1f d)%s%s' % (
            k, v['b'], v['eb'], v['N'], v['chi2'], v['dof'], *v['t'],
            ('  alpha = %.3f +/- %.3f' % (v['alpha'], v['ea'])) if 'alpha' in v else '',
            ('  late alpha = %.3f +/- %.3f' % (v['late']['alpha'], v['late']['ea'])) if 'late' in v else ''))
