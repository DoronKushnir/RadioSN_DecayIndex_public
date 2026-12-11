#!/usr/bin/env python
"""Apply the decay-index floor to one measured decline.

For an optically thin synchrotron light curve F_nu ~ t^b nu^-alpha from a
non-relativistic shock, the paper shows b >= -(3/2)(1+alpha). This script
prints the margin Delta = b + (3/2)(1+alpha), the fossil band, and (if a VLBI
expansion index m is given, R ~ t^m) the m-informed floor and the CSM and
ejecta slopes (k, n) the pair (b, m) would require.

    python examples/floor_calculator.py -3.61 0.65             # SN 1986J shell
    python examples/floor_calculator.py -3.61 0.65 --m 0.69
    python examples/floor_calculator.py -1.03 0.87 --m 0.86    # SN 2008iz
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'code'))
import fossil_model  # noqa: E402
from vlbi_test import k_of, n_of  # noqa: E402


def report(b, alpha, m=None):
    p = 2 * alpha + 1
    floor = -1.5 * (1 + alpha)
    print(f'b = {b:+.2f}, alpha = {alpha:.2f}  (p = {p:.2f})')
    print(f'  floor  -(3/2)(1+alpha)       = {floor:+.2f}')
    print(f'  margin Delta = b - floor      = {b - floor:+.2f}  '
          f'({"violates" if b < floor else "allowed"})')
    print(f'  Sedov-Taylor, k=0 (fixed cutoff) = {-0.6 * (1 + alpha):+.2f}')
    print(f'  Sedov-Taylor, k=2 (wind)         = {-(1 + alpha):+.2f}')
    lo, hi = fossil_model.band(alpha)
    print(f'  fossil band (m=1)             = [{lo:+.2f}, {hi:+.2f}]  '
          f'({"inside" if lo <= b <= hi else "outside"})')
    if b < 0:
        print(f'  minimum CSM slope k >= 5 + 3(1+alpha)/b = {5 + 3 * (1 + alpha) / b:.2f}')
    if m is not None:
        k = float(k_of(b, m, p))   # exact inversion of the master formula
        print(f'  m = {m:.3f}: m-informed floor -(3/2) m (1+alpha) = {-1.5 * m * (1 + alpha):+.2f}')
        print(f'             required k = {k:.2f}' + ('  (k >= 3: no solution)' if k >= 3 else ''))
        if k < 3 and m < 1:
            print(f'             required n = {float(n_of(m, k)):.1f}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('b', type=float, help='decay index, F ~ t^b')
    ap.add_argument('alpha', type=float, help='spectral index, F ~ nu^-alpha')
    ap.add_argument('--m', type=float, help='expansion index, R ~ t^m')
    a = ap.parse_args()
    report(a.b, a.alpha, a.m)
