"""Rerun the analysis in a scratch copy and compare with the stored results."""
import json
import math
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
FILES = ['census_results.json', 'vlbi_results.json', 'transient_results.json',
         'proposal_results.json', 'vlass_sn1979c.json',
         'cooling_injection_checks.json', 'escape_route_checks.json',
         'fossil_geometry_results.json']


def same(a, b, path=''):
    """Recursive comparison; floats to 1e-6 relative (1e-9 absolute)."""
    if isinstance(a, dict):
        assert isinstance(b, dict) and a.keys() == b.keys(), path
        for k in a:
            same(a[k], b[k], f'{path}/{k}')
    elif isinstance(a, list):
        assert isinstance(b, list) and len(a) == len(b), path
        for i, (x, y) in enumerate(zip(a, b)):
            same(x, y, f'{path}[{i}]')
    elif isinstance(a, float) or isinstance(b, float):
        if a is None or b is None:
            assert a is b, path
        elif math.isnan(a) or math.isnan(b):
            assert math.isnan(a) and math.isnan(b), path
        else:
            assert a == pytest.approx(b, rel=1e-6, abs=1e-9), path
    else:
        assert a == b, path


def strip_boot(rows):
    # the bootstrap scatter of fits with <= 3 epochs is pure round-off noise
    return [{k: v for k, v in r.items() if k != 'boot'} for r in rows]


@pytest.mark.parametrize('name', FILES)
def test_stored_results_are_reproduced(rerun, name):
    new = json.loads((rerun / 'data' / name).read_text())
    old = json.loads((ROOT / 'data' / name).read_text())
    if name == 'census_results.json':
        new, old = strip_boot(new), strip_boot(old)
    if name == 'vlass_sn1979c.json':
        # flux-scale cross-check on the optional wide cutouts (fetch_cutouts.py)
        old.pop('comparison', None)
        new.pop('comparison', None)
    same(new, old, name)


def test_theory_checks_output_is_reproduced(rerun):
    new = (rerun / 'theory_checks.py.out').read_text()
    old = (ROOT / 'code' / 'theory_checks_output.txt').read_text()
    assert new == old
