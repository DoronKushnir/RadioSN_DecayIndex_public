#!/usr/bin/env python
"""Refit one census object from its archived photometry and test the floor.

Reads data/<name>.csv, applies the fit windows documented in code/cases.py,
fits F ~ t^b nu^-alpha jointly, and prints b, alpha and the margin
Delta = b + (3/2)(1+alpha) for every window (the first one printed for each
object in the paper's census table is identified in code/fig_census.py).

    python examples/fit_one_supernova.py sn1986j
    python examples/fit_one_supernova.py            # lists the objects
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'code'))
from bound_test import read_table, run_case, select  # noqa: E402
from cases import CASES  # noqa: E402

if len(sys.argv) != 2 or sys.argv[1] not in CASES:
    sys.exit('usage: fit_one_supernova.py NAME\nobjects: ' + ' '.join(CASES))
name = sys.argv[1]
rows = read_table(name)
print(f'{name}: {len(rows)} detections in data/{name}.csv')
for label, window in CASES[name]:
    run_case(name, select(rows, **window), label)
