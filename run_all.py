#!/usr/bin/env python
"""Regenerate every number, table input and figure of the paper.

    python run_all.py               # analysis + figures
    python run_all.py --no-figures  # analysis only (about one minute)

Each step runs one script from code/ and stores its printed output next to
it (code/*_output.txt); machine-readable results go to data/*.json and
figures to figures/ (the light-curve appendix is also copied to
paper/mnras/figures/). See README.md for which script produces which part of
the paper.
"""
import argparse
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CODE = ROOT / 'code'
CUT = '../data/cutouts'

# (script, arguments, file that receives stdout)
ANALYSIS = [
    ('theory_checks.py', [], 'theory_checks_output.txt'),
    ('cooling_injection_checks.py', [], None),
    ('escape_route_checks.py', [], None),
    ('fossil_homology_checks.py', [], None),
    ('bound_test.py', [], 'run_output.txt'),
    ('robustness.py', [], 'robustness_output.txt'),
    ('window_ledger.py', [], 'window_ledger_output.txt'),
    ('vlbi_test.py', [], 'vlbi_test_output.txt'),
    ('case_studies.py', [], 'case_studies_output.txt'),
    ('extensions.py', [], 'extensions_output.txt'),
    ('vlass_sn1979c.py', [f'{CUT}/sn1979c/ql', '--se', f'{CUT}/sn1979c/se',
                          '--json', '../data/vlass_sn1979c.json'],
     'vlass_sn1979c_output.txt'),
    ('proposal_sn1979c.py', [], 'proposal_sn1979c_output.txt'),
    ('followup_candidates.py', [], 'followup_candidates_output.txt'),
    ('make_tables.py', [], 'tables_output.tex'),
    ('sn1970g_archive.py', [f'{CUT}/sn1970g/ql', '--se', f'{CUT}/sn1970g/se',
                            '--lotss', f'{CUT}/sn1970g/lotss/lotss_dr2_cut.fits'],
     'sn1970g_archive_output.txt'),
]
FIGURES = [(s, [], None) for s in (
    'fig_regimes.py', 'fig_census.py', 'fig_vlbi.py', 'fig_transients.py',
    'fig_proposal.py', 'fig_lightcurves.py')]
PAPER_FIGS = ['fig_regimes.pdf', 'fig_census.pdf', 'fig_vlbi.pdf',
              'fig_transients.pdf', 'fig_proposal.pdf']


def run(steps):
    env = dict(os.environ, MPLBACKEND='Agg')
    for script, args, out in steps:
        t0 = time.time()
        # the wide SN 1979C cutouts are optional (see code/fetch_cutouts.py)
        if script == 'vlass_sn1979c.py' and (ROOT / 'data/cutouts/sn1979c/wide').is_dir():
            args = args + ['--wide', f'{CUT}/sn1979c/wide']
        r = subprocess.run([sys.executable, script] + args, cwd=CODE, env=env,
                           capture_output=True, text=True)
        if r.returncode:
            sys.stderr.write(r.stdout[-2000:] + r.stderr[-4000:])
            sys.exit(f'FAILED: {script}')
        if out:
            (CODE / out).write_text(r.stdout)
        print(f'ok  {script:32s} {time.time() - t0:5.1f} s')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--no-figures', action='store_true')
    a = ap.parse_args()
    run(ANALYSIS)
    if not a.no_figures:
        run(FIGURES)
        dest = ROOT / 'paper' / 'mnras' / 'figures'
        if dest.is_dir():
            for f in PAPER_FIGS:
                shutil.copyfile(ROOT / 'figures' / f, dest / f)
    print('done')
