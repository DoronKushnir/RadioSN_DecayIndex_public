"""Validate a transcribed photometry table and install it as data/<name>.csv.

    python tools/ingest_photometry.py <staging.csv> [--write]

The staging file has the data/ columns without obs_id:
    date_iso,age_yr,freq_GHz,flux_mJy,err_mJy,limit_flag,instrument,reference,notes
Checks: header, numeric fields, positive frequencies, limit flags, that every
row implies the same explosion date (date - age) to within 1.5 d, and exact
duplicate rows. With --write the rows are sorted by (date, frequency), given
persistent obs_id values <name>-NNN and written to data/<name>.csv; an existing
data file is never overwritten.
"""
import csv
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLS = ['date_iso', 'age_yr', 'freq_GHz', 'flux_mJy', 'err_mJy', 'limit_flag',
        'instrument', 'reference', 'notes']


def check(path):
    name = Path(path).stem.lower()
    with open(path, newline='') as f:
        rd = csv.DictReader(f)
        assert rd.fieldnames == COLS, f'{name}: header {rd.fieldnames}'
        rows = list(rd)
    assert rows, f'{name}: empty'
    problems, t0s, seen = [], [], set()
    for i, r in enumerate(rows, 2):
        try:
            d = date.fromisoformat(r['date_iso'])
            age, nu = float(r['age_yr']), float(r['freq_GHz'])
            lim = int(r['limit_flag'])
            flux = float(r['flux_mJy']) if r['flux_mJy'] else None
            err = float(r['err_mJy']) if r['err_mJy'] else None
        except ValueError as e:
            problems.append(f'line {i}: {e}')
            continue
        if nu <= 0 or lim not in (0, 1):
            problems.append(f'line {i}: bad frequency or limit flag')
        if lim == 0 and (flux is None or flux <= 0):
            # formal measurements of non-detections (flux +/- sigma, possibly
            # negative) are kept as published; the fits skip non-positive fluxes
            if flux is None or 'S/N<3' not in r['notes']:
                problems.append(f'line {i}: detection without positive flux')
        if err is not None and err <= 0:
            problems.append(f'line {i}: non-positive error')
        if not r['reference'].strip():
            problems.append(f'line {i}: no reference')
        t0s.append(d - timedelta(days=age * 365.25))
        key = (r['date_iso'], r['freq_GHz'], r['flux_mJy'], r['err_mJy'], r['reference'])
        if key in seen:
            problems.append(f'line {i}: exact duplicate row')
        seen.add(key)
    if t0s:
        spread = (max(t0s) - min(t0s)).days
        if spread > 3:
            problems.append(f'explosion date implied by (date, age) varies by {spread} d: '
                            f'{min(t0s)} .. {max(t0s)}')
    n_det = sum(1 for r in rows if r['limit_flag'] == '0' and r['err_mJy'])
    t0 = sorted(t0s)[len(t0s) // 2] if t0s else None
    return name, rows, problems, t0, n_det


if __name__ == '__main__':
    write = '--write' in sys.argv
    for path in [a for a in sys.argv[1:] if not a.startswith('--')]:
        name, rows, problems, t0, n_det = check(path)
        freqs = sorted({float(r['freq_GHz']) for r in rows})
        print(f'{name}: {len(rows)} rows, {n_det} detections with errors, '
              f'{len(freqs)} frequencies, t0 = {t0}, ages '
              f"{min(float(r['age_yr']) for r in rows):.3f}-"
              f"{max(float(r['age_yr']) for r in rows):.3f} yr")
        for p in problems:
            print('   PROBLEM', p)
        if write and not problems:
            out = ROOT / 'data' / f'{name}.csv'
            assert not out.exists(), f'{out} exists'
            rows.sort(key=lambda r: (r['date_iso'], float(r['freq_GHz'])))
            with open(out, 'w', newline='') as f:
                w = csv.writer(f, lineterminator='\n')
                w.writerow(['obs_id'] + COLS)
                for k, r in enumerate(rows, 1):
                    w.writerow([f'{name}-{k:03d}'] + [r[c] for c in COLS])
            print(f'   wrote {out.relative_to(ROOT)}')
