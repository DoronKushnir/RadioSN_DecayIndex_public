import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
os.environ.setdefault('MPLBACKEND', 'Agg')


@pytest.fixture(scope='session')
def rerun(tmp_path_factory):
    """Copy code/ and data/ to a scratch directory and rerun the analysis there.

    Returns the scratch root, so tests can compare freshly computed results
    with the files stored in the repository without touching them.
    """
    tmp = tmp_path_factory.mktemp('repro')
    shutil.copytree(ROOT / 'code', tmp / 'code',
                    ignore=shutil.ignore_patterns('__pycache__'))
    shutil.copytree(ROOT / 'data', tmp / 'data')
    cut = '../data/cutouts'
    steps = [
        ['theory_checks.py'], ['cooling_injection_checks.py'],
        ['escape_route_checks.py'], ['fossil_homology_checks.py'],
        ['bound_test.py'], ['vlbi_test.py'], ['extensions.py'],
        ['vlass_sn1979c.py', f'{cut}/sn1979c/ql', '--se', f'{cut}/sn1979c/se',
         '--json', '../data/vlass_sn1979c.json'],
        ['proposal_sn1979c.py'],
    ]
    for step in steps:
        r = subprocess.run([sys.executable] + step, cwd=tmp / 'code',
                           capture_output=True, text=True)
        assert r.returncode == 0, f'{step[0]} failed:\n{r.stderr[-3000:]}'
        (tmp / (step[0] + '.out')).write_text(r.stdout)
    return tmp
