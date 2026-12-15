#!/usr/bin/env python
"""Compare the transcribed photometry with the tables of the source papers.

    python tools/verify_transcription.py [--fetch] [--src DIR] [object ...]

For every row of data/<object>.csv whose reference is one of the papers in
SOURCES, the script looks in the source files of that paper for a table line
that carries the row, and classifies the row:

  full     the line carries the flux and its error (or the limit), the date
           (day of month, age in days or MJD; carried down from the line above
           where the table leaves it blank) and the frequency;
  column   the line carries the flux, its error and the date, and the table has
           one column per band: the flux sits in the same column as the other
           rows of the same frequency of this object and paper;
  value    the flux and error are in the source but not on a line with the
           date and band (values quoted in running text, derived limits);
  absent   not found.

'full' and 'column' count as verified. Papers for which the archived error is
constructed from tabulated terms (CONSTRUCTED) are matched on flux, date and
frequency only. The source papers are not redistributed: DIR (default
verify_src/, or the environment variable VERIFY_SRC) holds one sub-directory
per paper, named as in SOURCES. --fetch downloads the arXiv e-prints and the
machine-readable table of Bietenholz et al. (2021) that are missing; the two
other publisher tables (MANUAL) have to be saved by hand. References that are
not in SOURCES (the 18 objects of the first census, scanned papers, and
archive-only rows) are reported as 'no source' and are not checked here.

Output: a line per object and paper, the rows that are not verified, and
totals; with --write, data/transcription_check.csv (one line per row).
"""
import csv
import datetime
import glob
import io
import os
import re
import sys
import tarfile
import gzip
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data'

# bibcode -> sub-directories of DIR (an arXiv identifier: unpacked e-print)
SOURCES = {
    '2002ApJ...577L...5B': ['astro-ph_0206183'], '2009MNRAS.399.1641P': ['0907.2644'],
    '2006ApJ...638..938A': ['alb06'], '2011ApJ...726...99V': ['1011.2521'],
    '2009ApJ...694L...6B': ['0811.3173'], '2009ApJ...690.1839C': ['0809.2810'],
    '2010ApJ...725..922S': ['1005.1932'], '2013MNRAS.434.2032R': ['1306.5389'],
    '2012ApJ...752...17W': ['1201.5120'], '2013ApJ...767...71M': ['1207.2152'],
    '2013MNRAS.428.1207S': ['1208.3455'], '2014ApJ...782...30Y': ['1311.3568'],
    '2014ApJ...797....2K': ['1309.3573'], '2014MNRAS.439.1807B': ['1401.2368'],
    '2014MNRAS.440.1067R': ['1403.1036'], '2016MNRAS.462.1101D': ['1607.06104'],
    '2018ApJ...863..163N': ['1808.00283'], '2019ApJ...872..201P': ['1802.09683'],
    '2019ApJ...877...79C': ['1904.06392'], '2019ApJ...883..147T': ['1905.02226'],
    '2020ApJ...902...55C': ['2008.13724'], '2020ApJ...903..132H': ['2006.13952'],
    '2021ApJ...908...75B': ['b21mrt'], '2022A&A...660A.138S': ['2109.02159'],
    '2022A&A...666A..82R': ['2205.11032'], '2022ApJ...934..186N': ['2206.12103'],
    '2023ApJ...945L...3M': ['2301.07357'], '2024A&A...686A.129S': ['2312.00131'],
    '2026arXiv260516546K': ['2605.16546'], '2008Natur.453..469S': ['sod08si'],
    '2025ApJ...983..101B': ['2412.06914'], '2025ApJ...995L..49B': ['2509.07080'],
}
MANUAL = {
    'alb06': 'Alberdi et al. (2006, ApJ 638, 938): Table 1 of the journal HTML page, saved as text',
    'sod08si': 'Soderberg et al. (2008, Nature 453, 469): Supplementary Table 6, saved as text',
}
MRT = ('b21mrt', 'https://content.cld.iop.org/journals/0004-637X/908/1/75/revision3/'
       'apjabccd9t1_mrt.txt')
# archived error = quadrature sum formed by us from tabulated terms
CONSTRUCTED = {'2025ApJ...983..101B', '2025ApJ...995L..49B'}

NUM = re.compile(r'(?<![\w.])[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?')
MONTH = re.compile(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*\d|\b5\d{4}(\.\d+)?\b|\d{1,2}/\d{1,2}/\d{4}')
SKIP = ('.pdf', '.png', '.jpg', '.eps', '.bin', '.bst', '.cls', '.sty', '.ps', '.gz', '.bbl', '.bib')


def numbers(text):
    text = re.sub(r'\\(pm|times|leq|le|lesssim|geq|ge|sim|approx|nodata|ldots|cdots|dots|mu)(?![a-zA-Z])|\\[,;!]', ' ', text)
    text = re.sub(r'[${}<>()\[\]~]', ' ', text)
    out = []
    for x in NUM.findall(text):
        try:
            out.append(float(x))
        except ValueError:
            pass
    return out


def source_lines(src, dirs):
    """Table-like lines of a paper: (numbers of the line, numbers carried from
    the last dated line, cells)."""
    out = []
    for d in dirs:
        for f in sorted(glob.glob(os.path.join(src, d, '**', '*'), recursive=True)):
            if os.path.isdir(f) or f.lower().endswith(SKIP):
                continue
            try:
                text = open(f, errors='ignore').read()
            except OSError:
                continue
            if '<TD' in text or '<td' in text:          # HTML table: cells become columns
                text = re.sub(r'&#?\w+;', ' ', text)
                text = re.sub(r'</t[dh]>', ' & ', text, flags=re.I)
                text = re.sub(r'<[^>]*>', ' ', text)
            text = text.replace('\\\\', '\n').replace('\\tabularnewline', '\n')
            carried, carried_text = [], ''
            for line in text.split('\n'):
                if line.lstrip().startswith('%'):
                    continue
                cells = [numbers(c) for c in line.split('&')] if '&' in line else None
                nums = numbers(line)
                if not nums:
                    continue
                dated = bool(MONTH.search(line))
                if dated:
                    carried, carried_text = nums, line
                out.append((nums, [] if dated else carried, cells,
                            line if dated else line + ' ' + carried_text))
    return out


def near(nums, v, tol=1e-6):
    return any(abs(abs(n) - abs(v)) <= tol * max(1.0, abs(v)) for n in nums)


def mjd(d):
    return (d - datetime.date(1858, 11, 17)).days


MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
MONTH_NAME = re.compile(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)')


def date_on_line(d, age, allnum, text, notes):
    """True if the line (with the date carried down to it) identifies the epoch."""
    if any(abs(n - age) < 1.6 for n in allnum):                      # age in days
        return True
    m = mjd(d)
    if any(abs(n - x) < 1.6 for n in allnum for x in (m, m + 2400000.5, m - 50000, m + 0.5 + 2400000 - 2450000)):
        return True
    # a day count that the transcription notes quote from the table
    quoted = [float(x) for x in re.findall(r'(?:=|age |epoch )\s*(\d+\.?\d*)\s*d?', notes)]
    if any(q >= 1 and near(allnum, q) for q in quoted):
        return True
    days = {int(n) for n in allnum if n >= 1}
    if d.day not in days:
        return False
    months = set(MONTH_NAME.findall(text))
    if months and MONTHS[d.month - 1] not in months:
        return False
    years = {int(n) for n in allnum if 1950 <= n <= 2035 and n == int(n)}
    if years and d.year not in years:
        return False
    return True


def check_object(name, src, cache):
    rows = list(csv.DictReader(open(DATA / f'{name}.csv')))
    res = []
    for r in rows:
        ref = r['reference']
        if ref not in SOURCES:
            res.append([r, 'no source', None])
            continue
        if ref not in cache:
            cache[ref] = source_lines(src, SOURCES[ref])
        if not cache[ref]:
            res.append([r, 'source missing', None])
            continue
        f = float(r['flux_mJy']) if r['flux_mJy'] else None
        e = float(r['err_mJy']) if r['err_mJy'] else None
        if ref in CONSTRUCTED or int(r['limit_flag'] or 0):
            e = None if ref in CONSTRUCTED else e
        nu = float(r['freq_GHz'])
        d = datetime.date.fromisoformat(r['date_iso'])
        age = float(r['age_yr']) * 365.25
        best, col = 'absent', []
        if f is None:
            res.append([r, 'no flux', None])
            continue
        for sc in (1.0, 1000.0, 1e-3):
            for nums, carried, cells, text in cache[ref]:
                if not near(nums, abs(f) * sc):
                    continue
                if e is not None and not near(nums, e * sc):
                    continue
                if best == 'absent':
                    best = 'value'
                if not date_on_line(d, age, nums + carried, text, r['notes']):
                    continue
                others = list(nums)
                others.remove(min(others, key=lambda n: abs(abs(n) - abs(f) * sc)))
                if any(abs(n - nu) < 0.06 * nu or abs(n - 1000 * nu) < 60 * nu for n in others) \
                        or any(abs(29.9792458 / n - nu) < 0.06 * nu for n in others if 0.3 < n < 100):
                    best = 'full'
                    break
                if cells:
                    best = 'column'
                    col += [(i, len(cells)) for i, cn in enumerate(cells) if near(cn, abs(f) * sc)]
            if best == 'full':
                break
        res.append([r, best, col])
    # column consistency: in a table with one column per band, the rows of one
    # paper and frequency must share a column, and no two frequencies may
    # share one. The column of a band is the commonest among rows that have a
    # single candidate line.
    votes = defaultdict(Counter)
    for x in res:
        if x[1] == 'column' and len(set(x[2])) == 1:
            votes[(x[0]['reference'], round(float(x[0]['freq_GHz']), 1))][x[2][0]] += 1
    mode = {k: c.most_common(1)[0][0] for k, c in votes.items()}
    for x in res:
        if x[1] != 'column':
            continue
        k = (x[0]['reference'], round(float(x[0]['freq_GHz']), 1))
        clash = [k2 for k2, m in mode.items() if k2[0] == k[0] and k2 != k and m == mode.get(k)]
        if k not in mode or mode[k] not in x[2] or clash:
            x[1] = 'value'
    return res


def fetch(src):
    import urllib.request
    import time

    def get(url):
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        return urllib.request.urlopen(req, timeout=120).read()
    for dirs in SOURCES.values():
        for d in dirs:
            path = Path(src) / d
            if path.is_dir() and any(path.iterdir()):
                continue
            if d in MANUAL:
                print('save by hand into %s: %s' % (path, MANUAL[d]))
                continue
            path.mkdir(parents=True, exist_ok=True)
            if d == MRT[0]:
                (path / 'apjabccd9t1_mrt.txt').write_bytes(get(MRT[1]))
                continue
            blob = get('https://arxiv.org/e-print/' + d.replace('astro-ph_', 'astro-ph/'))
            try:
                tarfile.open(fileobj=io.BytesIO(blob)).extractall(path, filter='data')
            except tarfile.TarError:
                (path / 'main.tex').write_bytes(gzip.decompress(blob))
            print('fetched', d)
            time.sleep(3)


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    src = os.environ.get('VERIFY_SRC', 'verify_src')
    if '--src' in sys.argv:
        src = sys.argv[sys.argv.index('--src') + 1]
        args.remove(src)
    if '--fetch' in sys.argv:
        fetch(src)
    if not args:
        sys.path.insert(0, str(ROOT / 'code'))
        from cases_extension import EXTENSION
        args = list(EXTENSION)
    sys.path.insert(0, str(ROOT / 'code'))
    import contextlib
    from bound_test import read_table, select
    from robustness import HEADLINE, headline
    cache, total, allres, fitted = {}, Counter(), [], Counter()
    for name in args:
        res = check_object(name, src, cache)
        ids = set()
        if name in HEADLINE:
            with contextlib.redirect_stdout(io.StringIO()):
                ids = {r['id'] for r in select(read_table(name), **headline(name))}
        for r, status, _ in res:
            if r['obs_id'] in ids:
                fitted[status] += 1
        per = defaultdict(Counter)
        for r, status, _ in res:
            per[r['reference']][status] += 1
            total[status] += 1
        print('%-10s %s' % (name, '; '.join('%s: %s' % (ref[:19], ', '.join(
            '%d %s' % (n, s) for s, n in c.items())) for ref, c in per.items()
            if set(c) - {'no source'})))
        for r, status, _ in res:
            allres.append((name, r['obs_id'], r['reference'], status, int(r['obs_id'] in ids)))
            if status in ('value', 'absent', 'source missing'):
                print('     %-7s%s %s %s %s GHz  %s +/- %s  limit=%s  %s' % (
                    status, '*' if r['obs_id'] in ids else ' ', r['obs_id'], r['date_iso'], r['freq_GHz'], r['flux_mJy'],
                    r['err_mJy'] or '-', r['limit_flag'], r['notes'][:60]))
    print()
    print('rows: %d;  %s' % (sum(total.values()), ', '.join('%s %d' % kv for kv in total.most_common())))
    print('verified (full or column): %d of %d rows with a source' % (
        total['full'] + total['column'],
        sum(v for k, v in total.items() if k not in ('no source', 'source missing'))))
    print('rows of the headline fits (marked * above): %s' % ', '.join('%s %d' % kv for kv in fitted.most_common()))
    if '--write' in sys.argv:
        with open(DATA / 'transcription_check.csv', 'w', newline='') as fh:
            w = csv.writer(fh, lineterminator='\n')
            w.writerow(['object', 'obs_id', 'reference', 'status', 'in_headline_fit'])
            w.writerows(allres)
        print('wrote data/transcription_check.csv')
