"""Candidate ledger of the census: one row per supernova considered.

    python tools/build_candidate_ledger.py [--fetch]

--fetch downloads the publisher's machine-readable flux table of Bietenholz et
al. (2021) if it is absent (URL and SHA-256 below); the file is not
redistributed here.

Writes data/candidate_ledger.csv from
  - the list of radio-detected supernovae in the parent compilations
    (literature/census_extension_2026-12-11/REPORT_F.md, section 2);
  - the per-object verdicts of REPORT_[A-F].md;
  - the installed tables (data/<name>.csv), the transcribed but unfitted tables
    (staging/<name>.csv), and the machine-readable flux table of Bietenholz et
    al. (2021, ApJ 908, 75), to which the eligibility rule is applied by code;
  - the decisions below (DECISION), one per unfitted object.

Decision categories
  fitted                  in the census (Table 1 of the paper)
  excluded class          relativistic or engine-driven, or not a classified SN
  no usable window        passes the letter of the rule; no window in which the
                          fitted bands decline together
  insufficient coverage   fails the rule on the published tables (one frequency,
                          one epoch, or too few post-maximum detections)
  no table                fluxes published only in figures, circulars or
                          telegrams
  table not obtained      a table exists or may exist; we could not obtain it
"""
import csv
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'code'))
from cases import CASES                     # noqa: E402
from robustness import headline             # noqa: E402

EXT = ROOT / 'literature' / 'census_extension_2026-12-11'
COMP = {'B21': 'Bietenholz21', 'W00': 'Weiler02', 'CF06': 'ChevalierFransson06',
        'M25': 'MatsuokaMaeda25', 'S21': 'Stroh21', 'Sf25': 'Sfaradi25b'}

# Flux table of Bietenholz et al. (2021): publisher's machine-readable file.
MRT_URL = ('https://content.cld.iop.org/journals/0004-637X/908/1/75/revision3/'
           'apjabccd9t1_mrt.txt')
MRT_SHA256 = '7371347cc2345516003c6d1c578f8ddff5d250b9c4edc0ff61d6d042a1bc2480'

X, C, T, W, N = ('excluded class', 'insufficient coverage', 'no table',
                 'no usable window', 'table not obtained')
DECISION = {
    '1923A': (W, 'no significant decline within one consistent series; H II complex'),
    '1950B': (W, 'no significant decline within one consistent series; H II complex'),
    '1965G': (C, 'single frequency'),
    '1968D': (C, 'one epoch at each of two frequencies'),
    '1985L': (N, 'primary paper could not be obtained'),
    '1986E': (C, 'a single detection'),
    '1987A': (N, 'tables of the prompt 1987 emission not obtained; remnant still rising'),
    '1992ad': (C, 'single band in the Bietenholz et al. (2021) table; no other table'),
    '1996N': (C, 'three measurements'), '1996cb': (C, 'too few measurements'),
    '1997X': (C, 'too few measurements'),
    '1997eg': (C, 'single frequency'),
    '1998S': (C, 'tabulated fluxes do not give two post-maximum detections at each of two frequencies; the early multi-frequency light curves are published as figures'),
    '1998bw': (X, 'relativistic, engine-driven'),
    '1999em': (C, 'tabulated fluxes do not give two post-maximum detections at each of two frequencies'),
    '1999gq': (C, 'single measurement'), '2001B': (C, 'too few measurements'),
    '2001ci': (C, 'too few measurements'), '2002cj': (C, 'too few measurements'),
    '2002hh': (C, 'too few post-maximum detections'),
    '2002hi': (C, 'single frequency and epoch'),
    '2003ed': (T, 'circulars only'),
    '2004et': (C, 'post-maximum detections tabulated at one frequency only; the multi-frequency light curves are published as figures'),
    '2005ha': (C, 'single frequency'),
    '2006aj': (X, 'relativistic (also too few post-maximum detections)'),
    '2007C': (C, 'too few measurements'), '2008jb': (C, 'single measurement'),
    '2009bb': (X, 'relativistic; passes the letter of the rule'),
    '2009fi': (C, 'single frequency and epoch'),
    '2009gj': (T, 'circulars only'),
    '2009ip': (C, 'no secure multi-frequency detections'),
    '2010as': (C, 'single band tabulated'),
    '2010bh': (X, 'relativistic (also too few post-maximum detections)'),
    '2010jl': (C, 'too few post-maximum detections'),
    '2011cb': (C, 'too few measurements'),
    '2011ja': (C, 'one epoch of detections'),
    '2012ap': (T, 'relativistic; early declining fluxes published in a figure only'),
    '2012at': (C, 'single frequency'), '2012cc': (C, 'single frequency and epoch'),
    'PTF12gzk': (C, 'too few post-maximum detections'),
    '2013df': (C, 'too few post-maximum detections'),
    '2013ej': (C, 'no published radio detection in a table'),
    '2014C': (C, 'the decline is tabulated with uncertainties at one frequency only '
                 '(15.7 GHz); the multi-frequency light curves are published as figures'),
    '2015J': (C, 'one post-maximum detection in one of two bands'),
    '2016aqf': (T, 'telegram only'),
    '2016bas': (W, 'neither band declines consistently after its maximum'),
    '2016bau': (C, 'too few measurements'),
    '2017eaw': (C, 'no post-maximum detection tabulated'),
    '2017hcb': (C, 'single frequency and epoch'),
    '2017iuk': (X, 'relativistic (GRB 171205A); passes the letter of the rule'),
    '2018bvw': (C, 'one declining frequency'),
    '2018cow': (X, 'not a classified supernova; treated with the FBOTs'),
    '2018gep': (C, 'too few post-maximum detections'),
    '2020bvc': (X, 'engine-driven candidate'),
    'ASASSN-15oz': (C, 'too few post-maximum detections'),
    'PSN J14102342-4318437': (T, 'telegram only'),
    'PSN J22460504-1059484': (T, 'telegram only'),
    'SDSS-II SN 12882': (C, 'single frequency'), 'SDSS-II SN 8524': (C, 'single frequency'),
}
# Detections of Kilpatrick et al. (2026) that are also in the other compilations.
ALSO_K26 = ('1998S', '2005ip')
# Objects outside the union of the first six compilations.
OUTSIDE = [('2008fq', 'IIn', 'Kilpatrick26'), ('PTF11iqb', 'IIn', 'Kilpatrick26'),
           ('2018ivc', 'II-L', 'none (recent literature)'),
           ('2020ywx', 'IIn', 'none (recent literature)'),
           ('2023fyq', 'Ibn', 'none (recent literature)')]


def key(sn):
    k = sn.lower().replace(' ', '')
    if k in ('ptf11qcj', 'ptf11iqb'):
        return k
    return {'2014ge': 'at2014ge', 'at2014ge': 'at2014ge', '2018cow': 'at2018cow'}.get(k, 'sn' + k)


def coverage(path):
    rows = list(csv.DictReader(open(path)))
    det = [r for r in rows if r['limit_flag'] == '0' and r['flux_mJy'] and float(r['flux_mJy']) > 0]
    return len(rows), len(det), len({round(float(r['freq_GHz']), 1) for r in det})


def b21_table():
    """Rows of the Bietenholz et al. (2021) flux table and the rule applied to them."""
    out = defaultdict(list)
    path = EXT / 'compilations' / 'apjabccd9t1_mrt.txt'
    if not path.exists():
        if '--fetch' not in sys.argv:
            sys.exit('The machine-readable Table 1 of Bietenholz et al. (2021, ApJ 908, 75) is '
                     'needed at\n  %s\nRun with --fetch to download it from\n  %s\n'
                     '(sha256 %s).' % (path, MRT_URL, MRT_SHA256))
        import urllib.request
        path.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(MRT_URL, headers={'User-Agent': 'Mozilla/5.0'})
        path.write_bytes(urllib.request.urlopen(req, timeout=60).read())
    import hashlib
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    assert digest == MRT_SHA256, 'unexpected content of %s (sha256 %s)' % (path, digest)
    for l in path.read_text().split('\n')[29:]:
        if len(l) < 50 or not l[:2].isalpha():
            continue
        sid = l[0:9].strip().replace('SN', '', 1)
        t = int(l[12:16]) + (int(l[17:19]) - 1) / 12 + float(l[20:25]) / 365.25
        out[sid.lower()].append((t, float(l[35:40]), float(l[41:49]), l[10] == 'L'))
    res = {}
    for sid, v in out.items():
        det = [r for r in v if not r[3] and r[2] > 0]
        bands = defaultdict(list)
        for r in det:
            bands[round(r[1]) if r[1] > 3 else round(r[1], 1)].append(r)
        post = []
        for rs in bands.values():
            rs.sort()
            post.append(len(rs) - 1 - max(range(len(rs)), key=lambda i: rs[i][2]))
        ok = sum(1 for n in post if n >= 2) >= 2 and sum(post) >= 5
        res[sid] = (len(v), len(det), len(bands), ok)
    return res


def main():
    text = (EXT / 'REPORT_F.md').read_text()
    sec = text[text.index('## 2. Full list of detected objects'):]
    cand = []
    for l in sec.split('\n'):
        if l.startswith('## 3'):
            break
        c = [x.strip() for x in l.strip().strip('|').split('|')]
        if l.startswith('| ') and len(c) >= 8 and c[0] not in ('SN', '') and not c[0].startswith('---'):
            comp = [COMP[k] for k in c[2].split(',')] + (['Kilpatrick26'] if c[0] in ALSO_K26 else [])
            cand.append((c[0], c[1], ','.join(comp), c[4]))
    assert len(cand) == 111, len(cand)
    cand += [(n, t, comp, '') for n, t, comp in OUTSIDE]
    section = {}
    for f in sorted(EXT.glob('REPORT_[A-F].md')):
        for m in re.finditer(r'^## ((?:SN|PTF|AT) ?[0-9A-Za-z]+)', f.read_text(), flags=re.M):
            section.setdefault(m.group(1).replace('SN ', '').replace(' ', '').lower(), f.name)
    b21 = b21_table()
    out = []
    for sn, typ, comp, refs in cand:
        k = key(sn)
        data, stag = ROOT / 'data' / f'{k}.csv', EXT / 'staging' / f'{k}.csv'
        fitted = k in CASES and k != 'sn1998bw'
        if fitted:
            decision = 'fitted'
            sel = headline(k)
            reason = 'window %s-%s yr' % (sel['t_min'], sel['t_max'])
        else:
            decision, reason = DECISION[sn]
        src, cov = '', ('', '', '')
        if data.exists():
            cov, src = coverage(data), 'data/%s.csv' % k
        elif stag.exists():
            cov, src = coverage(stag), 'staging/%s.csv' % k
        elif sn.lower() in b21:
            cov, src = b21[sn.lower()][:3], 'Bietenholz21 flux table'
        rule = ''
        if sn.lower() in b21:
            rule = 'passes' if b21[sn.lower()][3] else 'fails'
        out.append([sn, typ, comp, decision, reason, *cov, src, rule,
                    section.get(sn.replace(' ', '').lower(), 'REPORT_F.md'), refs])
    with open(ROOT / 'data' / 'candidate_ledger.csv', 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['name', 'type', 'parent_compilations', 'decision', 'reason', 'rows',
                    'detections', 'frequencies', 'counted_from',
                    'rule_on_Bietenholz21_table', 'report', 'flux_table_references'])
        w.writerows(out)
    count = defaultdict(int)
    for r in out:
        count[r[3]] += 1
    print('candidates: %d (%d in the first six compilations, %d from Kilpatrick26 only, %d outside)' % (
        len(out), 111, 2, len(OUTSIDE) - 2))
    for k_, v in sorted(count.items(), key=lambda x: -x[1]):
        print('  %-22s %d' % (k_, v))
    bad = [r[0] for r in out if r[9] == 'passes' and r[3] not in ('fitted', X, W)]
    print('pass the rule on the Bietenholz21 table but are neither fitted nor excluded with a reason:', bad or 'none')
    odd = [r[0] for r in out if r[9] == 'fails' and r[3] == 'fitted']
    print('fitted from other tables (fail on the Bietenholz21 table alone): %d' % len(odd))


if __name__ == '__main__':
    main()
