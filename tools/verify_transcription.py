#!/usr/bin/env python
"""Compare the transcribed photometry with the tables of the source papers.

    python tools/verify_transcription.py [--fetch] [--src DIR] [object ...]

For every row of data/<object>.csv whose reference is one of the papers in
SOURCES, the script looks in the source files of that paper for a table line
that carries the flux of the row, and then tests five fields separately:

  flux    the value is on the line (mJy or micro-Jy);
  error   the quoted error is on the same line; for the papers in CONSTRUCTED,
          whose archived error we form from tabulated terms, the error is
          recomputed from the numbers of the line by the stated recipe;
  date    the calendar date of the row agrees with the date printed on the
          line or carried down to it (day, month and year where printed;
          numeric dates in full). Only where a table gives no calendar date is
          a tabulated age or (M)JD accepted instead; the calendar date of such
          a row then rests on the adopted explosion date and is marked 'age';
  band    in a table with one column per band, the column of the flux is the
          column whose header in the source names that frequency ('header');
          otherwise the frequency is a number on the line ('line');
  limit   the flux is marked as an upper limit in the source (<, a 'less than' macro, UL, a
          negative value in a machine-readable table) if and only if the row
          is flagged as a limit.

A row is 'verified' only if all five fields pass; otherwise it is 'partial'
and the fields that did not pass are listed, or 'absent' if its flux is not
found. Nothing is inferred from the archive labels of other rows. The source
papers are not redistributed: DIR (default verify_src/, or the environment
variable VERIFY_SRC) holds one sub-directory per paper, named as in SOURCES.
--fetch downloads the arXiv e-prints and the machine-readable table of
Bietenholz et al. (2021) that are missing; the two other publisher tables
(MANUAL) have to be saved by hand. References that are not in SOURCES (the 18
objects of the first census, scanned papers, and archive-only rows) are
reported as 'no source' and are not checked.

--selftest perturbs the archive in memory (errors x 10; calendar year + 1 with
the age unchanged; two band labels exchanged; limit flags inverted) and counts
the perturbed rows that are still accepted. Each count should be zero, except
that a changed year cannot be detected in tables that give ages only.

Output: a line per object and paper, the rows that are not verified, and
totals; with --write, data/transcription_check.csv (one line per row, with
the status of each field).
"""
import csv
import datetime
import glob
import io
import math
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


def _ywx(f, lim, nums):
    """SN 2020ywx: the two columns after the flux are the image-fit error and
    the image rms (both micro-Jy). err = fit error, rms and 10 per cent of the
    flux in quadrature, each term once; for a limit, err = image rms (the last
    of the terms that are printed)."""
    mu = [n / 1000.0 for n in nums]
    if lim:
        return set(mu[-1:])
    if len(mu) < 2:
        return set()
    return {float('%.4g' % (mu[0] ** 2 + mu[1] ** 2 + (0.1 * f) ** 2) ** 0.5)}


def _ywx_wrong(f, nums):
    """Negative control: one of the two tabulated terms used twice."""
    mu = [n / 1000.0 for n in nums[:2]]
    return [float('%.4g' % (2 * a * a + (0.1 * f) ** 2) ** 0.5) for a in mu]


WRONG_RECIPE = {'2025ApJ...983..101B': _ywx_wrong}


def _fyq(f, lim, nums):
    """SN 2023fyq: err = imfit error (mJy) and 10 per cent of the flux in
    quadrature; for a 3 sigma limit, err = limit / 3."""
    if lim:
        return {float('%.4g' % (f / 3.0))}
    return {float('%.4g' % (a * a + (0.1 * f) ** 2) ** 0.5) for a in nums[:1]}


# archived error = formed by us from tabulated terms: recipe to recompute it
CONSTRUCTED = {'2025ApJ...983..101B': _ywx, '2025ApJ...995L..49B': _fyq}

NUM = re.compile(r'(?<![\w.])[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?')
SKIP = ('.pdf', '.png', '.jpg', '.eps', '.bin', '.bst', '.cls', '.sty', '.ps', '.gz', '.bbl', '.bib')
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()
MONTH_NAME = re.compile(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)')
NUMDATE = re.compile(r'(?<!\d)(\d{1,4})[/-](\d{1,2})[/-](\d{1,4})(?!\d)')
DATED = re.compile(r'(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?[\s~-]*\d|\d{1,4}[/-]\d{1,2}[/-]\d{1,4}|\b5\d{4}(\.\d+)?\b|(?<![\d.])(?:19|20)\d\d\s+\d{1,2}\s+\d{1,2}(?:\.\d+)?(?!\d)')
TABLE_EDGE = re.compile(r'\\begin\{|\\end\{|\\startdata|\\enddata|<TABLE', re.I)
LIMIT = re.compile(r'<|\\le(?![a-z])|\\leq|\\lsim|\\lesssim|\\la(?![a-z])|\bUL\b|upper')
BAND_GHZ = re.compile(r'(\d+\.?\d*)\s*(?:\\[,;~!]|~|\\rm|\\mathrm|[{}\s])*GHz')
BAND_SUB = re.compile(r'_\{?\s*(?:\\nu\s*,?\s*)?(\d+\.?\d*)')
BAND_CM = re.compile(r'(\d+\.?\d*)\s*(?:\\[,;~!]|~|[{}\s])*cm\b')
ROWSTART = re.compile(r'\\tablehead|\\begin\{tabular|\\hline|\\toprule|\\midrule|\\startdata|<TR', re.I)


def numbers(text):
    text = re.sub(r'\\(pm|times|leq|le|lesssim|lsim|geq|ge|sim|approx|nodata|ldots|cdots|dots|mu)(?![a-zA-Z])|\\[,;!]', ' ', text)
    text = re.sub(r'[${}<>()\[\]~]', ' ', text)
    out = []
    for x in NUM.findall(text):
        try:
            out.append(float(x))
        except ValueError:
            pass
    return out


def header_bands(chunk):
    """Column index -> frequency (GHz) if the table row names bands in two or
    more cells, else None."""
    starts = [m.end() for m in ROWSTART.finditer(chunk)]
    if starts:
        chunk = chunk[starts[-1]:]
    bands = {}
    if '=' in chunk or max(len(c) for c in chunk.split('&')) > 160:
        return None
    for i, cell in enumerate(chunk.split('&')):
        if '\\pm' in cell and not re.search(r'[Ff]_|S\(|GHz', cell):
            continue
        m = BAND_GHZ.search(cell) or (BAND_SUB.search(cell) if re.search(r'[FfS]\s*_|S_', cell) else None)
        if m:
            bands[i] = float(m.group(1))
            continue
        m = BAND_CM.search(cell)
        if m and float(m.group(1)) > 0:
            bands[i] = 29.9792458 / float(m.group(1))
    return bands if len(bands) >= 2 else None


FREQCOL = re.compile(r'Freq|[Ff]requency|\\nu(?![a-zA-Z])|GHz|MHz')


def header_freqcol(chunk):
    """Index of the column that holds the frequency, for a table with one
    row per measurement (a header row with one cell naming the frequency)."""
    starts = [m.end() for m in ROWSTART.finditer(chunk)]
    if starts:
        chunk = chunk[starts[-1]:]
    cells = chunk.split('&')
    if len(cells) < 3 or '\\pm' in chunk or '=' in chunk or max(len(c) for c in cells) > 120:
        return None
    hit = [i for i, c in enumerate(cells) if FREQCOL.search(c) and not re.search(r'Flux|[Ff]lux|F_|S_|rms|RMS|Jy', c)]
    return hit[0] if len(hit) == 1 else None


def source_lines(src, dirs):
    """Lines of a paper: dicts with the numbers of the line, the text and
    numbers of the last dated line above it, its cells, and the band header
    of the table it belongs to."""
    out = []
    for d in dirs:
        for f in sorted(glob.glob(os.path.join(src, d, '**', '*'), recursive=True)):
            if os.path.isdir(f) or f.lower().endswith(SKIP):
                continue
            try:
                with open(f, errors='ignore') as fh:
                    text = fh.read()
            except OSError:
                continue
            tex = '\\begin{' in text and not re.search(r'<td', text, re.I)
            if re.search(r'<td', text, re.I):               # HTML table
                text = text.replace('&lt;', ' \\le ').replace('&#177;', ' ')
                text = re.sub(r'&#?\w+;', ' ', text)
                text = re.sub(r'<br>|\n', ' ', text, flags=re.I)
                text = re.sub(r'</t[dh]>', ' & ', text, flags=re.I)
                text = re.sub(r'</tr>', r' \\\\ ', text, flags=re.I)
                text = re.sub(r'<(?!TR)[^>]*>', ' ', text)
            text = '\n'.join(l for l in text.split('\n') if not l.lstrip().startswith('%'))
            text = text.replace('\\tabularnewline', '\\\\').replace('\\\\', '\x01\n')
            text = ROWSTART.sub(lambda m: '\x01' + m.group(), text)       # also row boundaries
            text = re.sub(r'\\enddata|\\end\{', lambda m: '\x01' + m.group(), text)
            headers, off = [], 0
            for chunk in text.split('\x01'):
                hb = header_bands(chunk)
                fc = None if hb else header_freqcol(chunk)
                off += len(chunk) + 1
                if hb or fc is not None:
                    headers.append((off, hb, fc))
            carried, carried_text, off = [], '', 0
            for line in text.split('\n'):
                start = off
                off += len(line) + 1
                line = line.replace('\x01', '')
                if TABLE_EDGE.search(line):          # a date is carried down only inside a table
                    carried, carried_text = [], ''
                nums = numbers(line)
                if not nums:
                    continue
                dated = bool(DATED.search(line))
                if dated:
                    carried, carried_text = nums, line
                hb = fc = None
                for o, h, c in headers:
                    if o <= start + 1:
                        hb, fc = h, c
                out.append(dict(nums=nums, line=line, cells=line.split('&') if '&' in line else None,
                                table=('&' in line) or not tex,
                                carried=[] if dated else carried,
                                datetext=line if dated else carried_text, header=hb, freqcol=fc))
    return out


def read_csv(name):
    with open(DATA / f'{name}.csv', newline='') as fh:
        return list(csv.DictReader(fh))


def near(nums, v, tol=1e-6):
    return any(abs(abs(n) - abs(v)) <= tol * max(1.0, abs(v)) for n in nums)


def mjd(d):
    return (d - datetime.date(1858, 11, 17)).days


MRTDATE = re.compile(r'(?<![\d.])((?:19|20)\d\d)\s+(\d{1,2})\s+(\d{1,2})(?:\.\d+)?(?!\d)')


def date_field(d, age, L, notes=''):
    """'ok' (day, month and year agree with the printed date), 'no year'
    (day and month agree; the table prints no year), 'age' (the table gives no
    calendar date; a tabulated age, (M)JD, or the tabulated epoch quoted in
    the notes of the row is on the line) or '' (fails)."""
    text, allnum = L['datetext'], L['nums'] + L['carried']
    months = set(MONTH_NAME.findall(text))
    numdates = [] if months else NUMDATE.findall(text) + MRTDATE.findall(text)
    if numdates:
        want = {(d.year, d.month, d.day), (d.month, d.day, d.year), (d.day, d.month, d.year)}
        return 'ok' if any(tuple(int(x) for x in nd) in want for nd in numdates) else ''
    if months:
        tn = numbers(re.sub(r'[-/]|(?<=[A-Za-z])(?=\d)', ' ', text))
        days = {int(n) for n in tn if n >= 1}
        years = {int(n) for n in tn if 1950 <= n <= 2035 and n == int(n)}
        if d.day in days and MONTHS[d.month - 1] in months and (not years or d.year in years):
            return 'ok' if years else 'no year'
        return ''
    m = mjd(d)
    if any(abs(n - x) < 1.6 for n in allnum for x in (m, m + 2400000.5, m - 50000)):
        return 'ok'
    if re.search(r'(?<![\d.])(24)?5\d{4}\.\d', text):       # an (M)JD is printed and disagrees
        return ''
    if any(abs(n - age) < 1.6 for n in allnum):
        return 'age'
    quoted = [float(x) for x in re.findall(r'(?:epoch|age|dt\s*=|Delta t\s*=|discovery\s*=)\s*(\d+\.?\d*)', notes)]
    if any(q >= 1 and near(allnum, q) for q in quoted):
        return 'age'
    return ''


def check_row(r, lines, scales=(1.0, 1000.0, 1e-3)):
    """Field statuses of one archive row against the lines of its source
    (with the flux unit of the matched line, as fld['unit'])."""
    ref = r['reference']
    f = float(r['flux_mJy'])
    e = float(r['err_mJy']) if r['err_mJy'] else None
    lim = bool(int(r['limit_flag'] or 0))
    nu = float(r['freq_GHz'])
    d = datetime.date.fromisoformat(r['date_iso'])
    age = float(r['age_yr']) * 365.25
    best = None
    for sc in scales:
        for L in lines:
            if not near(L['nums'], f * sc):
                continue
            idx = [i for i, c in enumerate(L['cells']) if near(numbers(c), f * sc)] if L['cells'] else [None]
            for i in idx or [None]:
                fld = dict(flux='ok', error='', date='', band='', limit='')
                fld_terms = None
                # error
                if e is None:
                    fld['error'] = 'none'
                elif ref in CONSTRUCTED:
                    terms = None            # the terms follow the flux on the line
                    for k in [j for j, n in enumerate(L['nums']) if near([n], f * sc)]:
                        t = [n / sc for n in L['nums'][k + 1:k + 3]]
                        if any(abs(c - e) <= 2e-3 * e for c in CONSTRUCTED[ref](f, lim, t)):
                            terms = t
                    fld['error'] = 'recomputed' if terms is not None else ''
                    fld_terms = terms
                elif i is not None:
                    own = numbers(L['cells'][i])
                    own.remove(min(own, key=lambda n: abs(abs(n) - abs(f * sc))))
                    nxt = numbers(L['cells'][i + 1]) if i + 1 < len(L['cells']) else []
                    fld['error'] = 'ok' if near(own, e * sc) or near(nxt[:1], e * sc) else ''
                else:
                    k = min(range(len(L['nums'])), key=lambda j: abs(abs(L['nums'][j]) - abs(f * sc)))
                    fld['error'] = 'ok' if near(L['nums'][k + 1:k + 2], e * sc) else ''
                # date
                fld['date'] = date_field(d, age, L, r['notes'])
                # band
                if i is not None and L['header'] and i in L['header']:
                    fld['band'] = 'header' if abs(L['header'][i] - nu) < 0.12 * nu else ''
                elif i is not None and L['freqcol'] is not None and L['freqcol'] < len(L['cells']):
                    fc = numbers(L['cells'][L['freqcol']])
                    fld['band'] = 'column' if any(abs(n - nu) < 0.06 * nu or abs(n - 1000 * nu) < 60 * nu for n in fc) else ''
                else:
                    others = list(L['nums'])
                    for v in (f * sc, (e or 0) * sc):
                        if v and near(others, v):
                            others.remove(min(others, key=lambda n: abs(abs(n) - abs(v))))
                    if any(abs(n - nu) < 0.06 * nu or abs(n - 1000 * nu) < 60 * nu for n in others) \
                            or any(abs(29.9792458 / n - nu) < 0.06 * nu for n in others if 0.3 < n < 100):
                        fld['band'] = 'line'
                # limit marker
                if i is not None:
                    piece = L['cells'][i]
                    marked = bool(LIMIT.search(piece)) or any(abs(n + f * sc) < 1e-9 for n in numbers(piece) if n < 0)
                else:
                    marked = any(abs(n + f * sc) < 1e-9 for n in L['nums'] if n < 0)
                    for m in NUM.finditer(L['line']):
                        try:
                            v = float(m.group())
                        except ValueError:
                            continue
                        if abs(abs(v) - abs(f * sc)) <= 1e-6 * max(1, abs(f * sc)):
                            marked = marked or bool(LIMIT.search(L['line'][max(0, m.start() - 14):m.start()]))
                    marked = marked or bool(re.search(r'^\S+\s+L\s', L['line']))
                fld['limit'] = 'ok' if marked == lim else ''
                if not L['table']:       # running text of a paper: the value is quoted, not tabulated
                    fld['date'] = fld['band'] = fld['limit'] = ''
                score = sum(1 for v in fld.values() if v)
                if best is None or score > best[0]:
                    best = (score, dict(fld, unit=sc, terms=fld_terms))
                if score == 5:
                    return dict(fld, unit=sc, terms=fld_terms)
    return best[1] if best else None


FIELDS = ('flux', 'error', 'date', 'band', 'limit')


def status_of(fld):
    if fld is None:
        return 'absent'
    return 'verified' if all(fld[k] for k in FIELDS) else 'partial'


def check_object(name, src, cache, rows=None, units=None):
    """units: flux unit (1 = mJy, 1000 = micro-Jy, 0.001 = Jy) of each paper;
    found here as the commonest unit of the fully matched rows, so that a row
    cannot be matched in a different unit from the rest of its paper."""
    rows = rows if rows is not None else read_csv(name)
    if units is None:
        units = {}
        first = check_object(name, src, cache, rows, units={})
        votes = defaultdict(Counter)
        for r, status, fld in first:
            if status == 'verified':
                votes[r['reference']][fld['unit']] += 1
        units.update({ref: c.most_common(1)[0][0] for ref, c in votes.items()})
        check_object.units[name] = units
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
        if not r['flux_mJy']:
            res.append([r, 'no flux', None])
            continue
        fld = check_row(r, cache[ref], (units[ref],) if ref in units else (1.0, 1000.0, 1e-3))
        res.append([r, status_of(fld), fld])
    return res


check_object.units = {}


def selftest(names, src, cache):
    """Deliberately wrong archives must not be accepted."""
    print('negative controls: perturbed rows still accepted / rows perturbed (of those verified)')
    tot = defaultdict(lambda: [0, 0])
    for name in names:
        rows = read_csv(name)
        base = {x[0]['obs_id']: x for x in check_object(name, src, cache)}
        ok = {k for k, x in base.items() if x[1] == 'verified'}
        tests = {}
        tests['errors x 10'] = [dict(r, err_mJy='%.6g' % (10 * float(r['err_mJy']))) if r['err_mJy'] else None for r in rows]
        wrong = []
        for r in rows:
            fld = base[r['obs_id']][2]
            new = None
            if fld and fld.get('terms') and r['reference'] in WRONG_RECIPE and not int(r['limit_flag'] or 0):
                e0 = float(r['err_mJy'])
                alt = [w for w in WRONG_RECIPE[r['reference']](float(r['flux_mJy']), fld['terms'])
                       if abs(w - e0) > 2.5e-3 * e0]
                if alt:
                    new = dict(r, err_mJy='%.4g' % max(alt, key=lambda w: abs(w - e0)))
            wrong.append(new)
        tests['constructed error with one tabulated term used twice'] = wrong
        tests['year + 1 (age unchanged)'] = [dict(r, date_iso=str(int(r['date_iso'][:4]) + 1) + r['date_iso'][4:])
                                             if not r['date_iso'].endswith('02-29') else None for r in rows]
        swapped = []
        for r in rows:
            fr = Counter(x['freq_GHz'] for x in rows if x['reference'] == r['reference']).most_common(2)
            if len(fr) == 2 and r['freq_GHz'] in (fr[0][0], fr[1][0]) \
                    and abs(math.log(float(fr[0][0]) / float(fr[1][0]))) > 0.2:
                swapped.append(dict(r, freq_GHz=fr[1][0] if r['freq_GHz'] == fr[0][0] else fr[0][0]))
            else:
                swapped.append(None)
        tests['two band labels exchanged'] = swapped
        tests['limit flags inverted'] = [dict(r, limit_flag=str(1 - int(r['limit_flag'] or 0))) for r in rows]
        for lab, new in tests.items():
            sel = [(r, n) for r, n in zip(rows, new) if n is not None and r['obs_id'] in ok]
            if lab.startswith('year'):
                weak = [x for x in sel if base[x[0]['obs_id']][2]['date'] != 'ok']
                sel = [x for x in sel if base[x[0]['obs_id']][2]['date'] == 'ok']
                k = 'year + 1, tables without a printed year (not detectable)'
                tot[k][1] += len(weak)
                tot[k][0] += sum(1 for x in check_object(name, src, cache, [n for _, n in weak], check_object.units[name]) if x[1] == 'verified')
            if lab.startswith('two band'):
                weak = [x for x in sel if base[x[0]['obs_id']][2]['band'] == 'line']
                sel = [x for x in sel if base[x[0]['obs_id']][2]['band'] != 'line']
                k = 'two band labels exchanged, band matched as a number on the line'
                tot[k][1] += len(weak)
                tot[k][0] += sum(1 for x in check_object(name, src, cache, [n for _, n in weak], check_object.units[name]) if x[1] == 'verified')
            got = [x for x in check_object(name, src, cache, [n for _, n in sel], check_object.units[name]) if x[1] == 'verified']
            acc = len(got)
            if acc and '--verbose' in sys.argv:
                print('      %s: %s: %d, e.g. %s %s' % (name, lab, acc, got[0][0]['obs_id'], got[0][0]['reference']))
            tot[lab][0] += acc
            tot[lab][1] += len(sel)
    for lab, (a, n) in tot.items():
        print('   %-52s %d / %d' % (lab, a, n))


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
    sys.path.insert(0, str(ROOT / 'code'))
    import contextlib
    from bound_test import read_table, select
    from cases_extension import EXTENSION
    from robustness import HEADLINE, headline
    args = args or list(EXTENSION)
    cache, total, allres, fitted, missing = {}, Counter(), [], Counter(), Counter()
    for name in args:
        res = check_object(name, src, cache)
        ids = set()
        if name in HEADLINE:
            with contextlib.redirect_stdout(io.StringIO()):
                ids = {r['id'] for r in select(read_table(name), **headline(name))}
        per = defaultdict(Counter)
        for r, status, fld in res:
            per[r['reference']][status] += 1
            total[status] += 1
            if r['obs_id'] in ids:
                fitted[status] += 1
            if status == 'verified':
                total['date by age only' if fld['date'] == 'age' else 'date by calendar'] += 0
                missing['date: day, month and year printed'] += fld['date'] == 'ok'
                missing['date: day and month printed, no year'] += fld['date'] == 'no year'
                missing['date: tabulated age or epoch only (calendar date rests on the adopted explosion or discovery date)'] += fld['date'] == 'age'
                missing['band: column header names the frequency'] += fld['band'] == 'header'
                missing['band: frequency column of the table'] += fld['band'] == 'column'
                missing['band: a number on the line (column not identified)'] += fld['band'] == 'line'
                missing['error: recomputed from tabulated terms'] += fld['error'] == 'recomputed'
        print('%-10s %s' % (name, '; '.join('%s: %s' % (ref[:19], ', '.join(
            '%d %s' % (n, s) for s, n in c.items())) for ref, c in per.items()
            if set(c) - {'no source'})))
        for r, status, fld in res:
            allres.append([name, r['obs_id'], r['reference'], status]
                          + [(fld or {}).get(k, '') for k in FIELDS] + [int(r['obs_id'] in ids)])
            if status in ('partial', 'absent', 'source missing'):
                bad = ', '.join(k for k in FIELDS if fld and not fld[k]) if fld else ''
                print('     %-7s%s %s %s %s GHz  %s +/- %s  limit=%s  [not matched: %s]  %s' % (
                    status, '*' if r['obs_id'] in ids else ' ', r['obs_id'], r['date_iso'],
                    r['freq_GHz'], r['flux_mJy'], r['err_mJy'] or '-', r['limit_flag'],
                    bad or 'flux', r['notes'][:50]))
    total = +total
    nsrc = sum(v for k, v in total.items() if k not in ('no source', 'source missing', 'no flux'))
    print()
    print('rows: %d;  %s' % (sum(total.values()), ', '.join('%s %d' % kv for kv in total.most_common())))
    print('verified in all five fields: %d of %d rows with a source' % (total['verified'], nsrc))
    for k, v in missing.items():
        print('   of which %s: %d' % (k, v))
    print('rows of the headline fits (marked * above): %s' % ', '.join('%s %d' % kv for kv in fitted.most_common()))
    if '--selftest' in sys.argv:
        print()
        selftest(args, src, cache)
    if '--write' in sys.argv:
        with open(DATA / 'transcription_check.csv', 'w', newline='') as fh:
            w = csv.writer(fh, lineterminator='\n')
            w.writerow(['object', 'obs_id', 'reference', 'status'] + list(FIELDS) + ['in_headline_fit'])
            w.writerows(allres)
        print('wrote data/transcription_check.csv')
