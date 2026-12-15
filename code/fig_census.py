"""Master census figure: every headline (alpha, b) fit on one plane."""
import json
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from plot_style import use_paper_fonts

use_paper_fonts()
from fossil_model import band, radial_upper

DATA = Path(__file__).resolve().parent.parent / 'data'
results = json.load(open(DATA / 'census_results.json'))

# (object, label substring) -> (plot label, class)
# The class of a headline fit is computed (second referee round) by the rule of
# Table 1: 'violator' = below -2 sigma with an adequate fit; 'conditional' =
# below -2 sigma with a qualification (fewer than 3 degrees of freedom,
# chi2/dof > 5, an evolving spectrum, or the low-frequency absorption of
# SN 1988Z); 'floor' = within 2 sigma; 'pass' = above +2 sigma. The class
# written in the list is used only for the earlier, non-headline windows.
QUALIFIED = {'sn2004cc', 'sn1988z'}
EARLIER = {'1993J early', '1979C early', '1980K', '2001gd'}


def klass(obj, r):
    x = r['delta'] / r['ed']
    if x > 2:
        return 'pass'
    if x >= -2:
        return 'floor'
    ok = r['dof'] >= 3 and r['chi2'] / r['dof'] <= 5 and obj not in QUALIFIED
    return 'violator' if ok else 'conditional'



HEADLINE = [
    ('sn1986j', 'BB17 fit window',      '1986J shell',        'violator'),
    ('sn1957d', '1990-2011 (CRB94',     '1957D',              'violator'),
    ('sn1993j', 'post-break, 8.6',      '1993J post-break',   'violator'),
    ('sn1996cr', 'post-turnover',       '1996cr',             'violator'),
    ('sn1970g', 'cliff only',           '1970G',      'conditional'),
    ('sn1988z', 'late decline, 5.4',    '1988Z',              'floor'),
    ('sn1979c', 'late decline, 21.5-42 yr, >=1.2', '1979C late', 'floor'),
    ('sn1993j', 'interacting phase',    '1993J early',        'pass'),
    ('sn1979c', 'interacting decline',  '1979C early',        'pass'),
    ('sn1980k', 'pre-drop',             '1980K',              'pass'),
    ('sn1980k', 'across the drop',      '1980K step',         'pass'),
    ('sn1978k', 'thin decline, 14-40',  '1978K',              'pass'),
    ('sn1994i', 'decline, 0.15',        '1994I',              'pass'),
    ('sn2001gd', 'pre-break',           '2001gd',             'pass'),
    ('sn2001gd', 'post-break',          '2001gd post',        'pass'),
    ('sn2001ig', 'decline, 0.75',       '2001ig',             'pass'),
    ('sn2003l', 'decline, 0.55',        '2003L',              'pass'),
    ('sn2003bg', 'final decline',       '2003bg',             'pass'),
    ('sn2004c', 'decline, 2.0',         '2004C',              'pass'),
    ('sn2006jd', 'late epochs',         '2006jd',             'pass'),
    ('sn2008iz', 'clean decline',       '2008iz',             'pass'),
    ('sn2011dh', 'decline, 0.15',       '2011dh',             'pass'),
]
STYLE = {'violator': ('o', 'crimson', 7),
         'conditional': ('D', 'darkorange', 6),
         'floor': ('s', 'goldenrod', 6),
         'pass': ('o', '0.45', 4)}

fig, ax = plt.subplots(figsize=(7.2, 5.4))
al = np.linspace(0, 1.4, 200)
floor = -1.5*(1 + al)
ax.fill_between(al, floor, -6.4, color='0.90', zorder=0)
ax.plot(al, floor, 'k-', lw=1.4, zorder=2)
ax.text(1.385, -1.5*(1 + 1.385) + 0.05,
        r'floor  $b=-\frac{3}{2}(1+\alpha)$  (Sedov $k\to3$)',
        rotation=np.degrees(np.arctan(-1.5)), transform_rotates_text=True,
        rotation_mode='anchor', ha='right', va='bottom', fontsize=9.5)
# the exact Sedov-Taylor lines b = -3(1+alpha)/(5-k) for k = 0, 1, 2;
# the floor is their k -> 3 limit
for kk in (0, 1, 2):
    ax.plot(al, -3*(1 + al)/(5 - kk), ls='--', color='0.55', lw=0.9, zorder=1)
    lab = (r'Sedov $k=%d$' % kk) if kk == 0 else (r'$k=%d$' % kk)
    ax.text(1.355, -3*(1 + 1.4)/(5 - kk) + 0.05, lab,
            fontsize=7.5, color='0.4', ha='right', va='bottom')
# the k=0 snowplow ceiling (dotted, as in fig_regimes.py): below it every
# dynamical family has a solution
ax.plot(al, -1.5 - 0.75*al, ':', color='0.15', lw=1.3, zorder=1)
ax.text(0.43, -1.5 - 0.75*0.43 + 0.04, r'snowplow $k=0$', fontsize=7.5,
        color='0.25', ha='left', va='bottom', rotation=np.degrees(np.arctan(-0.75)),
        transform_rotates_text=True, rotation_mode='anchor')
fossil_lower, fossil_upper = band(al)
ax.fill_between(al, fossil_upper, fossil_lower, color='steelblue', alpha=0.15,
                zorder=0)
ax.plot(al, fossil_upper, '-', color='steelblue', lw=0.8, alpha=0.7, zorder=1)
ax.plot(al, fossil_lower, '-', color='steelblue', lw=0.8, alpha=0.7, zorder=1)
# fixed-thickness shell with a radial field (interior line of the band)
ax.plot(al, radial_upper(al), '--', color='steelblue', lw=0.8, alpha=0.7,
        zorder=1)
ax.text(1.11, -5.05, 'fossil band', rotation=-31, fontsize=9,
        color='steelblue')

OFFSETS = {'1986J shell': (-9, -15), '1957D': (-8, 6), '1993J post-break': (9, 6),
           '1996cr': (-8, -14), '1970G': (8, -13), '1988Z': (7, -13),
           '1979C late': (8, 3), '1993J early': (6, 4), '1979C early': (6, -12),
           '1980K': (-6, -13), '1980K step': (-7, -13), '1978K': (6, 4),
           '1994I': (8, 3), '2001gd': (-8, 3), '2001gd post': (7, 2),
           '2001ig': (-8, 5), '2003L': (8, 3), '2003bg': (6, 3),
           '2004C': (8, -11), '2006jd': (-8, 4), '2008iz': (-8, 4),
           '2011dh': (6, -11)}
for obj, key, lab, cls in HEADLINE:
    r = next(r for r in results if r['name'] == obj and key in r['label'])
    if lab not in EARLIER:
        cls = klass(obj, r)
    mk, c, ms = STYLE[cls]
    ax.errorbar(r['alpha'], r['b'], xerr=r['ea'], yerr=r['eb'], fmt=mk, ms=ms,
                color=c, capsize=2, lw=1.1, zorder=4 if cls != 'pass' else 3)
    dx, dy = OFFSETS.get(lab, (6, 4))
    ax.annotate(lab, (r['alpha'], r['b']), textcoords='offset points',
                xytext=(dx, dy), fontsize=7.5, color=c,
                ha='left' if dx > 0 else 'right')

# Intrinsic spectral-index estimates for the two H II-flattened violators
# (formerly the separate fig_fossil.py): (label, measured-fit key, alpha, ea).
#   SN 1957D: best intrinsic estimate; SN 1970G: 2011 two-frequency index.
for obj, key, a_int, ea_int, cls in [
        ('sn1957d', '1990-2011 (CRB94', 0.55, 0.10, 'conditional'),
        ('sn1970g', 'cliff only', 0.79, 0.20, 'conditional')]:
    r = next(r for r in results if r['name'] == obj and key in r['label'])
    mk, c, ms = STYLE[cls]
    ax.errorbar(a_int, r['b'], xerr=ea_int, fmt=mk, ms=ms, mfc='white',
                mec=c, ecolor=c, capsize=2, lw=0.9, alpha=0.9, zorder=4)
    # arrow drawn slightly off the points so that it does not hide the
    # horizontal error bars
    # (closer to the points for SN 1957D, to stay clear of SN 2004cc)
    y_arrow = r['b'] + (-0.07 if obj == 'sn1957d' else -0.13)
    ax.annotate('', xy=(a_int, y_arrow), xytext=(r['alpha'], y_arrow),
                arrowprops=dict(arrowstyle='->', color=c, lw=0.9, alpha=0.7),
                zorder=3)

# Objects added in the census extension: unlabelled unless they lie within
# 2 sigma of the floor or below it.
from cases_extension import EXT_HEADLINE, EXT_NAMES  # noqa: E402
EXT_OFFSETS = {'sn2004cc': (-8, -13), 'sn2001em': (-8, 4), 'sn1995n': (10, -11),
               'ptf11iqb': (8, 5), 'sn2008fq': (8, 4), 'sn2005ip': (10, 3)}
for obj, key in EXT_HEADLINE.items():
    r = next(r for r in results if r['name'] == obj and r['label'] == key)
    near = r['delta'] <= 2 * r['ed'] or obj == 'sn2005ip'
    cls = klass(obj, r)
    mk, c, ms = STYLE[cls]
    ax.errorbar(r['alpha'], r['b'], xerr=r['ea'], yerr=r['eb'], fmt=mk, ms=ms,
                color=c, capsize=2, lw=0.8 if cls == 'pass' else 1.1,
                alpha=0.55 if cls == 'pass' else 1.0, zorder=2 if cls == 'pass' else 4)
    if near:
        dx, dy = EXT_OFFSETS.get(obj, (6, 4))
        ax.annotate(EXT_NAMES[obj].replace('SN ', ''), (r['alpha'], r['b']),
                    textcoords='offset points', xytext=(dx, dy), fontsize=7.5,
                    color=c, ha='left' if dx > 0 else 'right')

for cls, lab in [('violator', r'below $-2\sigma$, passes residual screen'),
                 ('conditional', r'below $-2\sigma$, qualified'),
                 ('floor', r'within $2\sigma$ of the floor'), ('pass', r'above $+2\sigma$')]:
    mk, c, ms = STYLE[cls]
    ax.plot([], [], mk, ms=ms, color=c, label=lab)
ax.plot([], [], 'D', ms=6, mfc='white', mec='darkorange',
        label=r'intrinsic-$\alpha$ estimate')
ax.legend(fontsize=8, loc='lower left', frameon=True, framealpha=0.95)

ax.set_xlabel(r'spectral index $\alpha$   ($F_\nu\propto\nu^{-\alpha}$)')
ax.set_ylabel(r'decay index $b$   ($F_\nu\propto t^{\,b}$)')
ax.set_xlim(0, 1.4)
ax.set_ylim(-6.4, 0.9)
ax.grid(alpha=0.25, lw=0.5, zorder=0)
fig.tight_layout()
fig.savefig('../figures/fig_census.pdf')
print('wrote ../figures/fig_census.pdf')
