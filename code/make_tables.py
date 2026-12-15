"""LaTeX rows of the paper's census, expansion and robustness tables, generated
from data/*.json so that no table entry is typed by hand. Output:
code/tables_output.tex (printed; run_all.py stores it)."""
import json
from pathlib import Path

from robustness import HEADLINE

ROOT = Path(__file__).resolve().parents[1]
census = json.loads((ROOT / 'data/census_results.json').read_text())
vlbi = json.loads((ROOT / 'data/vlbi_results.json').read_text())
rob = json.loads((ROOT / 'data/robustness_results.json').read_text())

ORDER = ['sn1986j', 'sn1957d', 'sn1996cr', 'sn1993j', 'sn1970g', 'sn1988z', 'sn1979c',
         'sn1980k', 'sn1978k', 'sn1994i', 'sn2001gd', 'sn2001ig', 'sn2003l', 'sn2003bg',
         'sn2004c', 'sn2006jd', 'sn2008iz', 'sn2011dh']
NAMES = {'sn1986j': 'SN 1986J shell', 'sn1957d': 'SN 1957D', 'sn1996cr': 'SN 1996cr',
         'sn1993j': 'SN 1993J', 'sn1970g': 'SN 1970G', 'sn1988z': 'SN 1988Z',
         'sn1979c': 'SN 1979C', 'sn1980k': 'SN 1980K (step)', 'sn1978k': 'SN 1978K',
         'sn1994i': 'SN 1994I', 'sn2001gd': 'SN 2001gd (post-break)', 'sn2001ig': 'SN 2001ig',
         'sn2003l': 'SN 2003L', 'sn2003bg': 'SN 2003bg (final)', 'sn2004c': 'SN 2004C',
         'sn2006jd': 'SN 2006jd', 'sn2008iz': 'SN 2008iz', 'sn2011dh': 'SN 2011dh'}


def head(name):
    (r,) = [x for x in census if x['name'] == name and HEADLINE[name] in x['label']]
    return r


def pm(v, e, sign=False):
    return ('$%+.2f\\pm%.2f$' if sign else '$%.2f\\pm%.2f$') % (v, e)


def g(x):
    return ('%.3g' % x) if x < 1 else ('%.1f' % x).rstrip('0').rstrip('.')


from cases_extension import EXT_NAMES  # noqa: E402
from robustness import headline as robustness_headline  # noqa: E402
ORIGINAL = list(ORDER)
NAMES.update(EXT_NAMES)

# Second referee round: one numerical rule for all objects, and a separate
# statement of whether the two-index power law is an adequate description.
#   numerical class   below (Delta < -2 sigma), within 2 sigma, above (> +2 sigma)
#   fit status        'ok'     chi2/dof <= 5 with at least 3 degrees of freedom
#                     'd'      chi2/dof > 5: effective indices, descriptive only
#                     'f'      fewer than 3 degrees of freedom: formal error only
#                     's'      the spectrum demonstrably evolves inside the
#                              window; not an optically thin measurement
NOT_THIN = {'sn2004cc'}      # alpha changes from 0.58 to 1.42 within the window


def nsigma(r):
    return r['delta'] / r['ed']


def klass(name, r):
    x = nsigma(r)
    return 0 if x < -2 else 1 if x <= 2 else 2


def status(name, r):
    if name in NOT_THIN:
        return 's'
    if r['dof'] < 3:
        return 'f'
    if r['chi2'] / r['dof'] > 5:
        return 'd'
    return 'ok'


def year(name):
    y = int(''.join(c for c in name if c.isdigit())[:4] if name.startswith('sn') or name.startswith('at')
            else '20' + name[3:5])
    return y


ext = sorted(EXT_NAMES, key=lambda n: (year(n), n))
ORDER = sorted(ORIGINAL + ext, key=lambda n: (klass(n, head(n)), year(n), n))

print('% ---- Table 1 (census): object & window & N/N_d & nu [GHz] & chi2/dof & b & alpha & Delta & Delta/sigma & fit status')
last = None
for name in ORDER:
    r = head(name)
    k = klass(name, r)
    if last is not None and k != last:
        print('\\midrule')
    last = k
    st = status(name, r)
    print('%s & %s--%s & %d/%d & %s--%s & %.1f/%d & %s & %s & %s & $%+.1f$ & %s\\\\' % (
        NAMES[name], g(r['t_min']), g(r['t_max']), r['N'], r['n_dates'],
        g(r['nu_min']), g(r['nu_max']), r['chi2'], r['dof'],
        pm(r['b'], r['eb'], True), pm(r['alpha'], r['ea']), pm(r['delta'], r['ed'], True),
        nsigma(r), '' if st == 'ok' else st))
n_sel = sum(head(n)['N'] for n in ORDER)
KL = ('below', 'within', 'above')
print('%% objects: %d; selected fluxes: %d; numerical classes below/within/above: %s' % (
    len(ORDER), n_sel, [sum(1 for n in ORDER if klass(n, head(n)) == k) for k in range(3)]))
for k in range(3):
    print('%%   %s: %s' % (KL[k], ', '.join(NAMES[n] for n in ORDER if klass(n, head(n)) == k)))
for st in ('ok', 'd', 'f', 's'):
    mem = [n for n in ORDER if status(n, head(n)) == st]
    print('%%   status %s: %d  (below %d, within %d, above %d)%s' % (
        st, len(mem), *[sum(1 for n in mem if klass(n, head(n)) == k) for k in range(3)],
        '' if st == 'ok' else ': ' + ', '.join('%s[%s]' % (NAMES[n], KL[klass(n, head(n))]) for n in mem)))
from scipy.stats import chi2 as _chi2  # noqa: E402
okfits = [n for n in ORDER if status(n, head(n)) == 'ok']
pv = {n: float(_chi2.sf(head(n)['chi2'], head(n)['dof'])) for n in okfits}
lowp = sorted([n for n in okfits if pv[n] < 0.01], key=lambda n: pv[n])
print('%% fits passing the residual screen: %d; of these with nominal goodness-of-fit probability < 0.01: %d (%s)' % (
    len(okfits), len(lowp), ', '.join('%s %.1f/%d p=%.1e' % (NAMES[n], head(n)['chi2'], head(n)['dof'], pv[n]) for n in lowp)))
for n in ('sn1986j', 'sn1996cr', 'sn2001em'):
    print('%%   %s: chi2/dof = %.1f/%d, p = %.2g' % (NAMES[n], head(n)['chi2'], head(n)['dof'], pv[n]))
print('% windows of the objects below -2 sigma: ' + ', '.join(
    '%s %.3g-%.3g yr (%.1f sigma)' % (n, head(n)['t_min'], head(n)['t_max'], -nsigma(head(n)))
    for n in ORDER if klass(n, head(n)) == 0))
print('%% bands entering at different ages: %d objects' % sum(
    1 for n in ORDER if robustness_headline(n).get('bands')))

print()
print('% ---- Table 2 (expansion): object & m & k & n & margin & sigma / P')
for r in vlbi:
    def asym(v, lo, hi, fmt='%.2f'):
        if abs(lo - hi) < 0.03 * max(1, abs(v)) or (fmt == '%.2f' and round(lo, 2) == round(hi, 2)):
            return '$' + fmt % v + '\\pm' + fmt % (0.5 * (lo + hi)) + '$'
        return '$' + fmt % v + '^{+' + fmt % hi + '}_{-' + fmt % lo + '}$'
    print('%s & $%.3g\\pm%.3g$ & %s & %s & %s & P_m=%.2f (untruncated %.2f), sigma=%.1f, P_phys=%.3f, m>1: %.0f%%, %s, m window %s, flux window %.1f-%.1f\\\\' % (
        r['disp'], r['m'], r['em'], asym(r['k'], r['k_lo'], r['k_hi']),
        asym(r['n'], r['n_lo'], r['n_hi'], '%.1f'),
        asym(r['margin_m'], r['em_lo'], r['em_hi']).replace('$-', '$-').replace('$1', '$+1').replace('$2', '$+2'),
        r['P_m'], r['P_m_gauss'], -r['sigma_m'] if r['sigma_m'] == r['sigma_m'] else float('nan'),
        r['P_phys'], 100 * r['frac_m_gt1'], r['m_kind'], r['m_window'], *r['flux_window']))

print()
def tex(lab):
    import re
    lab = lab.replace('same, ', '').replace('nu >=', r'$\nu\geq$').replace('>=', r'$\geq$').replace('+', r'$+$')
    return re.sub(r'(\d)-(\d)', r'\1--\2', lab)


# Wording of the variant rows of the first 18 objects, as printed in the paper
# (the keys are the variant labels of robustness.py).
VARIANT_TEX = {
    'nu >= 1.2 GHz (drops the 0.32 GHz point)':
        '$\\nu\\geq1.2$ GHz (without the 0.32 GHz flux)',
    'Stockdale06 reduction of the 1990 observation':
        'other reduction of the 1990 observation',
    'with the two RACS catalogue points':
        'with the two RACS catalogue fluxes',
    'one of the two 2011 May 9 2.1 GHz entries':
        'one of the two same-day 2.1 GHz fluxes',
    'nu >= 8 GHz':
        '$\\nu\\geq8$ GHz',
    'late half, 10.5-13.6 yr':
        'later half, 10.5--13.6 yr',
    'with the 0.146 GHz point':
        'with the 0.146 GHz flux',
    'corrected for the Williams+02 clumpy absorption':
        'corrected for the published clumpy absorption',
    'later half, 6.5-12.2 yr':
        'later half, 6.5--12.2 yr',
}


def robust_rows(names):
    for name in names:
        v = rob[name]

        def c(x):
            return ('$%+.2f\\pm%.2f$' % (x['delta'], x['ed'])) if x else '--'
        jk = v['jackknife']
        cv = v['curvature']
        lim = '--'
        if v['flux_lim']:
            lim = c(v['flux_lim']) + ' (%d%s)' % (v['n_limits'], '$^{\\rm u}$' if v['n_unknown'] else '')
        print('%s & %s & %s & %s & %s & %s & %s & %s\\\\' % (
            NAMES[name].replace(' shell', '').replace(' (step)', '').replace(' (post-break)', '').replace(' (final)', ''),
            c(v['log']), c(v['flux']), lim, c(v['hi']),
            ('$%+.2f$ to $%+.2f$' % tuple(jk)) if jk else '--', c(v['cal5']),
            ' / '.join('--' if cv[k] is None else '%.0f' % cv[k] for k in ('tt', 'tnu', 'nunu'))))
        if v.get('forced'):
            x = v['forced']
            print('\\quad all formal fluxes ($+%d$ below the cut), flux space & %s & \\multicolumn{6}{l}{$N=%d$, $\\chi^2/{\\rm dof}=%.1f/%d$}\\\\' % (
                v['n_forced'], c(x), x['N'], x['chi2'], x['dof']))
        for lab, x in v['extra'].items():
            if x is None:
                continue
            print('\\quad %s & %s & \\multicolumn{6}{l}{$N=%d$, $\\chi^2/{\\rm dof}=%.1f/%d$}\\\\' % (
                VARIANT_TEX.get(lab, tex(lab) if name not in ORIGINAL else lab), c(x), x['N'], x['chi2'], x['dof']))


print('% ---- Table B1 (robustness, all objects in the order of Table 1): object & log & flux & flux+limits (n) & nu>=4.5 GHz & jackknife & 5 per cent floor & chi2 drops')
robust_rows(ORDER)
print('% minimum S/N of a selected flux: ' + ', '.join(
    '%s %.1f' % (n, rob[n]['snr_min']) for n in ORDER if rob[n]['snr_min'] < 3))
print('% chi2/dof > 5: ' + ', '.join(NAMES[n] for n in sorted(ORDER, key=lambda n: (year(n), n))
                                    if head(n)['chi2'] / head(n)['dof'] > 5))


def kl(x):
    s_ = x['delta'] / x['ed']
    return 0 if s_ < -2 else 1 if s_ <= 2 else 2


print('% ---- robustness summary (second referee round)')
wl = [n for n in ORDER if rob[n]['flux_lim']]
print('%% objects with non-detections inside the window: %d (%d rows); with limits of unstated level: %d (%d rows)' % (
    len(wl), sum(rob[n]['n_limits'] for n in wl), sum(1 for n in wl if rob[n]['n_unknown']),
    sum(rob[n]['n_unknown'] for n in wl)))
d32 = {n: rob[n]['flux_lim2']['delta'] - rob[n]['flux_lim']['delta'] for n in wl if rob[n]['flux_lim2']}
nmax = max(d32, key=lambda n: abs(d32[n]))
print('%% largest change of Delta between assumed 3 sigma and 2 sigma for unstated limits: %+.2f (%s)' % (d32[nmax], NAMES[nmax]))
dl = {n: rob[n]['flux_lim']['delta'] - rob[n]['flux']['delta'] for n in wl}
for n in sorted(dl, key=lambda n: -abs(dl[n]))[:4]:
    print('%%   censored minus flux-only: %s %+.2f  (%s -> %s)' % (NAMES[n], dl[n], '%+.2f+-%.2f' % (rob[n]['flux']['delta'], rob[n]['flux']['ed']), '%+.2f+-%.2f' % (rob[n]['flux_lim']['delta'], rob[n]['flux_lim']['ed'])))
dc = {n: rob[n]['cal5']['delta'] - rob[n]['log']['delta'] for n in ORDER}
big = [n for n in ORDER if abs(dc[n]) > 0.1]
print('%% 5 per cent error floor: |change of Delta| > 0.1 in %d objects: %s' % (len(big), ', '.join(
    '%s %+.2f (chi2 %.1f -> %.1f/%d)' % (NAMES[n], dc[n], rob[n]['log']['chi2'], rob[n]['cal5']['chi2'], rob[n]['cal5']['dof']) for n in big)))
print('%% chi2/dof > 5 with the 5 per cent floor: %d objects (%s)' % (
    sum(1 for n in ORDER if rob[n]['cal5']['chi2'] / rob[n]['cal5']['dof'] > 5),
    ', '.join(NAMES[n] for n in ORDER if rob[n]['cal5']['chi2'] / rob[n]['cal5']['dof'] > 5)))
for key_ in ('flux', 'flux_lim', 'flux_lim2', 'cal5', 'hi', 'forced'):
    ch = [(n, kl(rob[n]['log']), kl(rob[n][key_])) for n in ORDER if rob[n].get(key_) and kl(rob[n][key_]) != kl(rob[n]['log'])]
    print('%%   numerical class changes under %s: %s' % (key_, ', '.join('%s %s->%s (%+.2f+-%.2f)' % (
        NAMES[n], KL[a_], KL[b_], rob[n][key_]['delta'], rob[n][key_]['ed']) for n, a_, b_ in ch) or 'none'))
fo = [n for n in ORDER if rob[n].get('forced')]
print('%% forced-flux variant: %s' % ', '.join('%s %+.2f+-%.2f (flux %+.2f+-%.2f, +%d rows)' % (
    NAMES[n], rob[n]['forced']['delta'], rob[n]['forced']['ed'], rob[n]['flux']['delta'], rob[n]['flux']['ed'], rob[n]['n_forced']) for n in fo))
print('%% S/N cut in the headline selection: %s' % ', '.join(
    '%s (%g)' % (NAMES[n], robustness_headline(n)['min_snr']) for n in ORDER if robustness_headline(n).get('min_snr')))

# ---- sources of the photometry of the objects of cases_extension.py
import contextlib
import csv
import io
from bound_test import read_table, select
from cases_extension import EXTENSION

BIBKEY = {
    '1986ApJ...300L..55P': 'Panagia86', '1986ApJ...301..790W': 'Weiler86',
    '1992ApJ...391..629L': 'Lonsdale92', '1992ApJ...396..195V': 'VanDyk92',
    '1993ApJ...409..162V': 'VanDyk93', '1994ApJ...420..152Y': 'Yin94',
    '2002ApJ...577L...5B': 'Berger02', '2006ApJ...638..938A': 'Alberdi06',
    '2008Natur.453..469S': 'Soderberg08', '2009ApJ...690.1839C': 'Chandra09',
    '2009ApJ...694L...6B': 'Bietenholz09', '2009MNRAS.399.1641P': 'PerezTorres09',
    '2010ApJ...725..922S': 'Soderberg10', '2011ApJ...726...99V': 'VanDerHorst11',
    '2012ApJ...752...17W': 'Wellons12', '2013ApJ...767...71M': 'Milisavljevic13',
    '2013MNRAS.428.1207S': 'Salas13', '2013MNRAS.434.2032R': 'Roy13',
    '2014ApJ...782...30Y': 'Yadav14', '2014ApJ...797....2K': 'Kamble14',
    '2014MNRAS.439.1807B': 'Bufano14', '2014MNRAS.440.1067R': 'RomeroCanizales14',
    '2016MNRAS.462.1101D': 'Dwarkadas16', '2018ApJ...863..163N': 'Nayana18',
    '2019ApJ...872..201P': 'Palliyaguru19', '2019ApJ...877...79C': 'Chandra19',
    '2019ApJ...883..147T': 'Terreran19', '2020ApJ...902...55C': 'Chandra20',
    '2020ApJ...903..132H': 'Horesh20', '2021ApJ...908...75B': 'Bietenholz21',
    '2022A&A...660A.138S': 'Srinivasaragavan22', '2022A&A...666A..82R': 'RuizCarmona22',
    '2022ApJ...934..186N': 'Nayana22', '2023ApJ...945L...3M': 'Maeda23',
    '2024A&A...686A.129S': 'Sfaradi24', '2026arXiv260516546K': 'Kilpatrick26',
    '2025ApJ...983..101B': 'BaerWay25', '2025ApJ...995L..49B': 'BaerWay25b',
}
# The 18 objects of the first census carry short source tags in their CSVs;
# each tag is matched by its leading substring.
ORIG_BIBKEY = [
    ('1994ApJ...434..128C', 'Cowan94'), ('2006AJ....131..889S', 'Stockdale06'),
    ('2012ApJ...756...18L', 'Long12'), ('2001ApJ...559L.139S', 'Stockdale01'),
    ('2014ApJ...788...38D', 'Dittmann14'), ('Bietenholz+2002', 'Bietenholz02'),
    ('Bietenholz+2010', 'Bietenholz10'), ('Bietenholz&Bartel2017', 'BB17b'),
    ('Weiler+2007', 'Weiler07'), ('S05', 'Soderberg05'), ('S06', 'Soderberg06'),
    ('DeM22', 'DeMarchi22'), ('C12', 'Chandra12'), ('K16t1', 'Kimani16'),
    ('Meunier2013', 'Meunier13'), ('Bietenholz2022', 'Bietenholz23'),
    ('Bartel&Bietenholz 2003', 'BartelBietenholz03'), ('Marcaide+2009', 'Marcaide09c'),
    ('Bartel&Bietenholz 2008', 'BartelBietenholz08'), ('Lundqvist+2026', 'Lundqvist26'),
    ('Weiler+1992', 'Weiler92'), ('Montes+1998', 'Montes98'), ('Weiler+2011', 'Weiler11'),
    ('Stockdale+2007', 'Stockdale07'), ('Ryder+2004', 'Ryder04'),
    ('Krauss+2012', 'Krauss12'), ('Bietenholz+2012', 'Bietenholz12'),
    ('Kundu+2019', 'Kundu19'), ('Venkattu+2023', 'Venkattu23'),
    ('Williams2002', 'Williams02'), ('Schlegel1999', 'Schlegel99'),
    ('Smith2007', 'Smith07'), ('Smith2019', 'Smith19'), ('Ryder2016', 'Ryder16'),
]


def bibkey(ref):
    if ref in BIBKEY:
        return BIBKEY[ref]
    (key,) = [k for tag, k in ORIG_BIBKEY if ref.startswith(tag)]
    return key


import robustness  # noqa: E402
import re  # noqa: E402
BIB = (ROOT / 'paper' / 'mnras' / 'references.bib')
bibyear = dict(re.findall(r'@\w+\{(\w+),.*?year\s*=\s*\{?(\d{4})', BIB.read_text(), flags=re.S)) if BIB.exists() else {}
print()
print('% ---- Table (sources): object & archive rows & sources of the fitted fluxes (x2), all objects, by explosion year')
cells = []
for name in sorted(ORDER, key=lambda n: (year(n), n)):
    with open(ROOT / 'data' / f'{name}.csv') as f:
        n_raw = sum(1 for _ in csv.DictReader(f))
    with contextlib.redirect_stdout(io.StringIO()):     # read_table prints a note
        rows = read_table(name)
    keys = {bibkey(r['ref']) for r in select(rows, **robustness.headline(name))}
    keys = sorted(keys, key=lambda k: (bibyear.get(k, '0'), k))
    cells.append('%s & %d & \\citet{%s}' % (
        NAMES[name].replace(' shell', '').replace(' (step)', '').replace(' (post-break)', '').replace(' (final)', ''),
        n_raw, ','.join(keys)))
half = (len(cells) + 1) // 2
for a, b in zip(cells[:half], cells[half:] + [' & & '] * (2 * half - len(cells))):
    print(a + ' & ' + b + '\\\\')
r = head('sn2004cc')
print('%% SN 2004cc: window %.0f-%.0f d; decline below the floor for alpha < %.2f' % (
    r['t_min'] * 365.25, r['t_max'] * 365.25, -r['b'] / 1.5 - 1))

# ---- counts quoted in Section 3.2 (second referee round)
late = [n for n in ORDER if head(n)['t_min'] > 5]
print('%% windows starting later than 5 yr: %d; below/within/above: %s' % (len(late), [
    ', '.join(NAMES[n] for n in late if klass(n, head(n)) == k) for k in range(3)]))
low = [n for n in ORDER if klass(n, head(n)) < 2]
print('%% below or within 2 sigma: %d; window starts: %s' % (len(low), ', '.join(
    '%s %.3g yr' % (NAMES[n], head(n)['t_min']) for n in sorted(low, key=lambda n: head(n)['t_min']))))
early = [n for n in ORDER if head(n)['t_max'] < 8]
ab = [n for n in early if klass(n, head(n)) == 2]
print('%% windows ending before 8 yr: %d; above: %d (smallest Delta/sigma %.1f); others: %s' % (
    len(early), len(ab), min(nsigma(head(n)) for n in ab),
    ', '.join('%s[%s, %+.1f sigma]' % (NAMES[n], KL[klass(n, head(n))], nsigma(head(n))) for n in early if n not in ab)))

# ---- SN 2004cc: spectral index of the fitted bands at each date (weighted fit of ln F on ln nu)
import numpy as np  # noqa: E402
with contextlib.redirect_stdout(io.StringIO()):
    rows = select(read_table('sn2004cc'), **robustness.headline('sn2004cc'))
for d in sorted({r['date'] for r in rows}):
    rr = [r for r in rows if r['date'] == d]
    if len(rr) < 2:
        continue
    x = np.log([r['nu'] for r in rr]); y = np.log([r['f'] for r in rr])
    w = np.array([r['f'] / r['e'] for r in rr])
    A = np.column_stack([np.ones_like(x), -x]) * w[:, None]
    V = np.linalg.inv(A.T @ A)
    p = V @ A.T @ (y * w)
    print('%% SN 2004cc %s (%.0f d, %d bands %s GHz): alpha = %.2f +- %.2f' % (
        d, rr[0]['t'] * 365.25, len(rr), '/'.join('%g' % r['nu'] for r in rr), p[1], V[1, 1] ** .5))
