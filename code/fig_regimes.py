"""
fig_regimes.pdf -- phase 7. The (alpha, b) plane partitioned by the closed-form
regime lines (theory_checks.py S9), with the SN census as grey context and the
TDE/FBOT decliners as stars.
"""
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fossil_model import band
from plot_style import use_paper_fonts

# match the paper font (mnras + newtx = Times): STIX is the closest
# Times-compatible family with a matching math font
use_paper_fonts()

with open('../data/census_results.json') as f:
    census = {(r['name'], r['label']): r for r in json.load(f)}
with open('../data/transient_results.json') as f:
    trans = json.load(f)

HEADLINE = [
    ('sn1986j', 'same, BB17 fit window 14-29.1 yr'),
    ('sn1957d', '6cm+9GHz, 1990-2011 (CRB94/Stockdale06/Long12)'),
    ('sn1996cr', 'post-turnover, 15.5-26.5 yr, 1.2-40 GHz (ATCA/MeerKAT)'),
    ('sn1993j', 'post-break, 8.6-13.6 yr, 1.2-23 GHz'),
    ('sn1970g', 'cliff only, 2001-2011 (Stockdale01 -> Dittmann14)'),
    ('sn1988z', 'late decline, 5.4-12.2 yr, all bands'),
    ('sn1979c', 'late decline, 21.5-42 yr, >=1.2 GHz'),
    ('sn1980k', 'across the drop, 8.7-16.0 yr (step, not power law - effective b)'),
    ('sn1978k', 'thin decline, 14-40 yr, 1.2-40 GHz'),
    ('sn1994i', 'decline, 0.15-2.6 yr, >=4.5 GHz'),
    ('sn2001gd', 'post-break, 1.55-3.1 yr, all bands (violator candidate)'),
    ('sn2001ig', 'decline, 0.75-2.0 yr, all bands'),
    ('sn2003l', 'decline, 0.55-1.6 yr, >=4.5 GHz'),
    ('sn2003bg', 'final decline, 1.55-2.7 yr, >=4.8 GHz'),
    ('sn2004c', 'decline, 2.0-7.7 yr, >=4.8 GHz'),
    ('sn2006jd', 'late epochs 2.8-5.5 yr, >=4.5 GHz (near peak - weak test)'),
    ('sn2008iz', 'clean decline, 1.1-4.0 yr, >=4.5 GHz'),
    ('sn2011dh', 'decline, 0.15-3.5 yr, >=4.4 GHz'),
]

from cases_extension import EXT_HEADLINE  # noqa: E402
HEADLINE += list(EXT_HEADLINE.items())   # objects of the census extension

# The TDE/FBOT/GRB points are named in fig_transients.py; here they would
# crowd the map (review round 10).
LABEL_TRANSIENTS = False

fig, ax = plt.subplots(figsize=(7.4, 5.6))
aa = np.linspace(0.05, 1.55, 300)
floor = -1.5*(1 + aa)
sedov = -0.6*(1 + aa)
snowp = -1.5 - 0.75*aa
p = 2*aa + 1
fos_lo, fos_hi = band(aa)     # homologous / fixed-thickness tangential limits

YMIN, YMAX = -8.0, 3.7
ax.fill_between(aa, floor, 3.0, color='#eef6ee', zorder=0)
ax.fill_between(aa, floor, sedov, color='#dce9f5', zorder=1)
ax.fill_between(aa, YMIN, floor, color='0.88', zorder=1)
ax.fill_between(aa, 3.0, YMAX, color='0.88', zorder=1)
ax.fill_between(aa, fos_lo, fos_hi, facecolor='none', edgecolor='0.55',
                hatch='///', lw=0.5, zorder=2)
ax.plot(aa, floor, 'k-', lw=1.6, zorder=3)
ax.plot(aa, sedov, 'k--', lw=1.1, zorder=3)
ax.plot(aa, snowp, ':', color='0.15', lw=1.5, zorder=3)
ax.plot(aa, 3.0 + 0*aa, 'k-.', lw=1.2, zorder=3)

# k = 1, 2 members of each family (thin, faint; same linestyle as the
# family's k=0 ceiling). Closed forms from theory_checks.py S9:
#   Sedov    b = -3(1+alpha)/(5-k)
#   snowplow b = -3/2(1+alpha) + alpha(3-k)/(4-k)
#   coasting b = 3 - k(alpha+3)/2
for kk in (1.0, 2.0):
    ax.plot(aa, -3*(1 + aa)/(5 - kk), 'k--', lw=0.6, alpha=0.5, zorder=2)
    ax.plot(aa, -1.5*(1 + aa) + aa*(3 - kk)/(4 - kk), ':', color='0.15',
            lw=0.8, alpha=0.5, zorder=2)
    ax.plot(aa, 3 - kk*(aa + 3)/2, 'k-.', lw=0.6, alpha=0.5, zorder=2)

# Finite-n driven waves: the same master relation as theory_checks.py,
# with m=(n-3)/(n-k). Label each n=10 curve in its matching colour.
for nn, colour, style in [(10, '#a27e45', '-')]:
    for kk in (0.0, 1.0, 2.0):
        mm = (nn - 3)/(nn - kk)
        bb = 3*mm + ((2 - kk)*mm - 2)*(aa + 3)/2
        ax.plot(aa, bb, color=colour, ls=style, lw=0.8, alpha=0.8,
                zorder=2)
        label_alpha = 0.12
        label_b = 3*mm + ((2 - kk)*mm - 2)*(label_alpha + 3)/2
        label_offset = -3 if kk < 2 else 3
        ax.annotate(rf'$n={nn},\ k={int(kk)}$', (label_alpha, label_b),
                    xytext=(0, label_offset), textcoords='offset points',
                    color=colour, fontsize=7, ha='left',
                    va='top' if label_offset < 0 else 'bottom',
                    zorder=7,
                    bbox=dict(facecolor='#eef6ee', alpha=0.8,
                              edgecolor='none', pad=0.5))
# label the k=1,2 members of all three families just outside the right
# spine, at the y-value where each line meets the frame (kept in the saved
# file by bbox_inches='tight'); notation as in the paper: b_ST, b_sp, b_cvl
AMAX = 1.55


def bsym(fam, k):
    """b_fam(k=n) in bold with the paper's math style: italic variables,
    upright subscript/digits."""
    return (rf'$\mathbfit{{b}}_{{\mathbf{{{fam}}}}}'
            rf'(\mathbfit{{k}}=\mathbf{{{k}}})$')


KLAB = [(3 - (AMAX + 3)/2,            bsym('cvl', 1)),
        (3 - (AMAX + 3),              bsym('cvl', 2)),
        (-3*(1 + AMAX)/4,             bsym('ST', 1)),
        (-3*(1 + AMAX)/3,             bsym('ST', 2)),
        (-1.5*(1 + AMAX) + AMAX*2/3,  bsym('sp', 1)),
        (-1.5*(1 + AMAX) + AMAX*1/2,  bsym('sp', 2))]
for yk, lab in KLAB:
    ax.text(AMAX + 0.015, yk, lab, fontsize=7, ha='left', va='center',
            color='0.35', clip_on=False)
ax.text(0.45, 2.82, bsym('cvl', 0)[:-1] + r'=\mathbf{3}$',
        fontsize=8, ha='center', va='top', color='0.2', fontweight='bold')
ax.text(0.45, 3.32,
        r'faster than $\mathbfit{t}^{\mathbf{3}}$: no $\mathbfit{k}\geq\mathbf{0}$ solution',
        fontsize=8, ha='center', color='0.35', fontweight='bold')

ax.text(0.24, 2.1, 'driven wave required',
        fontsize=8.5, ha='left', color='#9cbd9c', fontweight='bold')


def slope_deg(m):
    """Data-space angle of a line b = m*alpha + c; pass to text() together
    with transform_rotates_text=True so the on-screen angle matches the
    plotted line whatever the axes aspect."""
    return np.degrees(np.arctan(m))


# line labels near the right edge of the box, each hugging its line; where
# a faint k-line crosses the text, a translucent mask keeps it readable
# (the masked lines stay visible up to the frame for the outside k-labels)
MASK = dict(facecolor='white', alpha=0.78, edgecolor='none', pad=1.2)
ax.text(0.20, -0.6*(1 + 0.20) - 0.05,
        bsym('ST', 0)[:-1] + r'=\mathbf{-\frac{3}{5}(1+}\mathbfit{\alpha}\mathbf{)}$',
        fontsize=8, rotation=slope_deg(-0.6), transform_rotates_text=True,
        rotation_mode='anchor', ha='left', va='top', fontweight='bold',
        zorder=7, bbox=MASK)
ax.text(1.52, -0.675*(1 + 1.52), 'decelerating blast allowed', fontsize=8,
        rotation=slope_deg(-0.675), transform_rotates_text=True,
        rotation_mode='anchor', ha='right', va='center', color='#4f86b5',
        fontweight='bold')
ax.text(1.535, -1.5 - 0.75*1.535 - 0.11,
        bsym('sp', 0)[:-1] + r'=\mathbf{-\frac{3}{2}-\frac{3}{4}}\mathbfit{\alpha}$',
        fontsize=8, rotation=slope_deg(-0.75), transform_rotates_text=True,
        rotation_mode='anchor', ha='right', va='top', color='0.2',
        fontweight='bold', zorder=7, bbox=MASK)
ax.text(1.52, -1.5*(1 + 1.52) + 0.06,
        r'floor ($\mathbfit{k}=\mathbf{3}$)  '
        r'$\mathbfit{b}=\mathbf{-\frac{3}{2}(1+}\mathbfit{\alpha}\mathbf{)}$',
        fontsize=8, rotation=slope_deg(-1.5), transform_rotates_text=True,
        rotation_mode='anchor', ha='right', va='bottom', color='k',
        fontweight='bold')
ax.text(0.32, -5.55, r'no shock in a $\mathbfit{k}<\mathbf{3}$ power law',
        fontsize=9, ha='center', color='0.42', fontweight='bold')
ax.text(1.435, -7.05, r'fossil band ($\mathbfit{m}=\mathbf{1}$)', fontsize=8,
        rotation=slope_deg(-3.5), transform_rotates_text=True,
        rotation_mode='anchor', ha='center', color='0.30', fontweight='bold')

# census context
SN_C = 'crimson'
for key in HEADLINE:
    r = census[key]
    ax.errorbar(r['alpha'], r['b'], xerr=r['ea'], yerr=r['eb'], fmt='o',
                ms=3.2, color=SN_C, elinewidth=0.6, capsize=0, alpha=0.85,
                zorder=4)
ax.plot([], [], 'o', ms=3.2, color=SN_C, label='core-collapse SN census')

# transients -- one color for all TDE/FBOT decliners (pass/violate is
# carried by position relative to the floor, not by color)
TDE_C = '0.45'
IA_C = 'seagreen'
for t in trans:
    if t['cls'] == 'Ia-CSM':
        ax.errorbar(t['alpha'], t['b'], xerr=t['ea'], yerr=t['eb'], fmt='^',
                    ms=7, color=IA_C, mec='k', mew=0.4, elinewidth=0.9,
                    capsize=2, zorder=6)
        continue
    c = TDE_C
    b_plot = max(t['b'], YMIN + 0.45)
    clipped = t['b'] < YMIN + 0.45
    ax.errorbar(t['alpha'], b_plot,
                xerr=t['ea'] if t['ea'] else None,
                yerr=t['eb'] if t['eb'] else None,
                fmt='*', ms=11, color=c, elinewidth=0.9, capsize=2, zorder=6,
                mec='k', mew=0.4)
    if clipped:
        ax.annotate('', xy=(t['alpha'], YMIN + 0.06),
                    xytext=(t['alpha'], b_plot - 0.05),
                    arrowprops=dict(arrowstyle='->', color=c, lw=1.2), zorder=6)
    if LABEL_TRANSIENTS:
        lab = t['name'].replace(' flare 2', '\nflare 2').replace(' (sub-GHz)', '\n(sub-GHz)')
        dx, dy, ha = 0.03, 0.12, 'left'
        if t['name'] == 'CSS161010':          dx, dy, ha = 0.03, -0.16, 'left'
        if t['name'] == 'AT2018cow (sub-GHz)': dx, dy, ha = -0.03, 0.24, 'right'
        if t['name'] == 'AT2020mrf':          dx, dy, ha = 0.035, -0.05, 'left'
        if t['name'] == 'AT2019azh':          dx, dy, ha = -0.035, -0.22, 'right'
        if t['name'] == 'AT2024tvd flare 2':  dx, dy, ha = 0.035, 0.55, 'left'
        if t['name'] == 'ASASSN-15oi flare 2': dx, dy, ha = -0.04, 0.35, 'right'
        if t['name'] == 'AT2020vwl flare 2':  dx, dy, ha = -0.10, -0.10, 'right'
        if t['name'] == 'AT2020xnd':          dx, dy, ha = 0.03, 0.12, 'left'
        if t['name'] == 'AT2018lug (Koala)':  dx, dy, ha = 0.03, -0.2, 'left'
        ax.text(t['alpha'] + dx, b_plot + dy, lab, fontsize=7.2, color=c, ha=ha,
                va='bottom' if dy > 0 else 'top', zorder=6)

ax.plot([], [], '*', ms=11, color=TDE_C, mec='k', mew=0.4,
        label='TDE/FBOT decliners')

# GRB late-time (Sedov-phase, k=0) anchors -- verified sweep 2026-09-05:
# 970508: Frail, Waxman & Kulkarni 2000 (joint fit t>110 d, 4.86+8.46 GHz)
# 030329: van der Horst et al. 2008 (t>100 d, 1.4-22.5 GHz; fitted k~0.33)
GRBS = [('GRB 970508', -1.14, 0.06, 0.50, 0.06, (-0.02, -0.30, 'center')),
        ('GRB 030329', -1.08, 0.03, 0.54, 0.02, (0.035, 0.16, 'left'))]
for name, gb, geb, ga, gea, (dx, dy, ha) in GRBS:
    ax.errorbar(ga, gb, xerr=gea, yerr=geb, fmt='D', ms=6,
                color='darkslateblue', mec='k', mew=0.4, elinewidth=0.9,
                capsize=2, zorder=6)
    if LABEL_TRANSIENTS:
        ax.text(ga + dx, gb + dy, name, fontsize=7.2, color='darkslateblue',
                ha=ha, va='bottom' if dy > 0 else 'top', zorder=6)
ax.plot([], [], 'D', ms=6, color='darkslateblue', mec='k', mew=0.4,
        label='GRB afterglow')
ax.plot([], [], '^', ms=7, color=IA_C, mec='k', mew=0.4,
        label='SN Ia-CSM (SN 2020eyj)')

ax.set_xlabel(r'optically thin spectral index $\alpha$   ($F_\nu\propto\nu^{-\alpha}$)')
ax.set_ylabel(r'decay index $b\equiv{\rm d}\ln F_\nu/{\rm d}\ln t$')
ax.set_xlim(0.05, 1.55); ax.set_ylim(YMIN, YMAX)
ax.legend(fontsize=7.5, loc='upper right', frameon=True, framealpha=0.95,
          edgecolor='0.7')
ax.grid(alpha=0.2, lw=0.5, zorder=0)
fig.tight_layout()
fig.savefig('../figures/fig_regimes.pdf', bbox_inches='tight', pad_inches=0.02)
print('wrote ../figures/fig_regimes.pdf')
