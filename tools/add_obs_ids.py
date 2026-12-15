#!/usr/bin/env python
"""Give every row of data/sn*.csv a persistent identifier (column obs_id).

IDs are <object>-<NNN>, assigned once in file order; rows that already have
an ID keep it, new rows get the next free number. Selections in
code/cases.py refer to rows by these IDs, so rows may be reordered or
annotated without changing any fit.
"""
import csv
import re
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / 'data'

for path in sorted(DATA.glob('sn*.csv')):
    name = path.stem
    with path.open(newline='') as f:
        rows = list(csv.reader(f))
    head, body = rows[0], rows[1:]
    if head[0] != 'obs_id':
        head = ['obs_id'] + head
        body = [[''] + r for r in body]
    used = [int(m.group(1)) for r in body if (m := re.fullmatch(name + r'-(\d+)', r[0]))]
    nxt = max(used, default=0) + 1
    for r in body:
        if not r[0]:
            r[0] = f'{name}-{nxt:03d}'
            nxt += 1
    assert len({r[0] for r in body}) == len(body), name
    with path.open('w', newline='') as f:
        csv.writer(f, lineterminator='\n').writerows([head] + body)
    print(f'{name}: {len(body)} rows')
