"""
fig_transients.pdf -- the regime map of fig_regimes.py restricted to the
non-supernova sources of Section 6, with every object named: the TDE/FBOT
decliners (extensions.py -> data/transient_results.json) and the two
Sedov-phase GRB afterglows (literature/grb_kn_sweep_2026-09-05.md).

Lines (theory_checks.py S9):
    floor                       b = -3/2 (1+alpha)
    Sedov k=0, fixed cutoff     b = -3/5 (1+alpha)       (deep Newtonian)
    Sedov k=0, moving cutoff    b = (21-15p)/10 = 3/5 - 3 alpha
    snowplow k=0                b = -3/2 - 3/4 alpha
"""
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from fossil_model import band
from plot_style import use_paper_fonts

use_paper_fonts()

with open('../data/transient_results.json') as f:
    trans = json.load(f)

# verified sweep 2026-09-05 (same values as fig_regimes.py)
GRBS = [('GRB 970508', -1.14, 0.06, 0.50, 0.06, (-7, -14, 'right')),
        ('GRB 030329', -1.08, 0.03, 0.54, 0.02, (3, 9, 'left'))]

AMIN, AMAX = 0.25, 1.45
YMIN, YMAX = -8.6, -0.2
aa = np.linspace(AMIN, AMAX, 300)
floor = -1.5*(1 + aa)
sedov = -0.6*(1 + aa)
sedov_moving = 0.6 - 3*aa
snowp = -1.5 - 0.75*aa
fos_lo, fos_hi = band(aa)


def slope_deg(m):
    return np.degrees(np.arctan(m))


fig, ax = plt.subplots(figsize=(7.4, 5.4))
ax.fill_between(aa, floor, YMAX, color='#eef6ee', zorder=0)
ax.fill_between(aa, floor, sedov, color='#dce9f5', zorder=1)
ax.fill_between(aa, YMIN, floor, color='0.88', zorder=1)
ax.fill_between(aa, fos_lo, fos_hi, facecolor='none', edgecolor='0.55',
                hatch='///', lw=0.5, zorder=2)
ax.plot(aa, floor, 'k-', lw=1.6, zorder=3)
ax.plot(aa, sedov, 'k--', lw=1.1, zorder=3)
ax.plot(aa, snowp, ':', color='0.15', lw=1.5, zorder=3)
GRB_C = 'darkslateblue'
ax.plot(aa, sedov_moving, ls=(0, (5, 1.5, 1, 1.5)), color=GRB_C, lw=1.1,
        zorder=3)

MASK = dict(facecolor='white', alpha=0.75, edgecolor='none', pad=1.0)
ax.text(1.44, -0.6*(1 + 1.44) + 0.04,
        r'Sedov $k=0$, fixed cutoff:  $b=-\frac{3}{5}(1+\alpha)$',
        fontsize=8, rotation=slope_deg(-0.6), transform_rotates_text=True,
        rotation_mode='anchor', ha='right', va='bottom', zorder=7)
ax.text(1.44, -1.5 - 0.75*1.44 - 0.05,
        r'snowplow $k=0$:  $b=-\frac{3}{2}-\frac{3}{4}\alpha$',
        fontsize=8, rotation=slope_deg(-0.75), transform_rotates_text=True,
        rotation_mode='anchor', ha='right', va='top', zorder=7)
ax.text(1.44, -1.5*(1 + 1.44) - 0.06,
        r'floor ($k\to3$):  $b=-\frac{3}{2}(1+\alpha)$',
        fontsize=8.5, rotation=slope_deg(-1.5), transform_rotates_text=True,
        rotation_mode='anchor', ha='right', va='top', zorder=7)
ax.text(0.585, 0.6 - 3*0.585 - 0.05,
        r'Sedov $k=0$, moving cutoff:  $b=\frac{3}{5}-3\alpha$',
        fontsize=8, color=GRB_C, rotation=slope_deg(-3.0),
        transform_rotates_text=True, rotation_mode='anchor', ha='left',
        va='bottom', zorder=7)
ax.text(1.33, -6.9, r'fossil band ($m=1$)', fontsize=8,
        rotation=slope_deg(-3.5), transform_rotates_text=True,
        rotation_mode='anchor', ha='center', color='0.30', zorder=7,
        bbox=MASK)

TDE_C, FBOT_C = '#b5651d', '0.35'
# label offsets in points: (dx, dy, ha)
OFF = {'CSS161010': (9, -13, 'left'),
       'AT2018lug (Koala)': (9, -4, 'left'),
       'AT2020vwl flare 2': (-9, 5, 'right'),
       'AT2020xnd': (9, -4, 'left'),
       'ASASSN-15oi flare 2': (-9, 6, 'right'),
       'AT2024tvd flare 2': (9, 4, 'left'),
       'AT2018cow (sub-GHz)': (-7, 8, 'right'),
       'AT2020mrf': (-9, -14, 'right'),
       'AT2019azh': (9, 4, 'left'),
       'AT2024wpp (mm)': (0, 10, 'center'),
       'AT2024wpp (cm, late)': (-9, -13, 'right')}
IA_C = 'seagreen'
for t in trans:
    if t['cls'] == 'Ia-CSM':
        ax.errorbar(t['alpha'], t['b'], xerr=t['ea'], yerr=t['eb'], fmt='^',
                    ms=8, color=IA_C, mec='k', mew=0.4, elinewidth=0.9,
                    capsize=2, zorder=6)
        ax.annotate(t['name'], (t['alpha'], t['b']), textcoords='offset points',
                    xytext=(-9, 5), fontsize=7.5, color=IA_C, ha='right',
                    zorder=7)
        continue
    c = TDE_C if t['cls'] == 'TDE' else FBOT_C
    clipped = t['b'] < YMIN + 0.5
    b_plot = max(t['b'], YMIN + 0.5)
    ax.errorbar(t['alpha'], b_plot,
                xerr=t['ea'] if t['ea'] else None,
                yerr=None if clipped else (t['eb'] if t['eb'] else None),
                fmt='*', ms=11, color=c, elinewidth=0.9, capsize=2, zorder=6,
                mec='k', mew=0.4)
    lab = t['name'].replace(' (Koala)', '')
    if clipped:
        ax.annotate('', xy=(t['alpha'], YMIN + 0.08),
                    xytext=(t['alpha'], b_plot - 0.08),
                    arrowprops=dict(arrowstyle='->', color=c, lw=1.2),
                    zorder=6)
        lab += r' ($b\simeq%g$)' % t['b']
    if t['ea'] is None:
        lab += r' [$\alpha$ assumed]'
    dx, dy, ha = OFF.get(t['name'], (9, 4, 'left'))
    ax.annotate(lab, (t['alpha'], b_plot), textcoords='offset points',
                xytext=(dx, dy), fontsize=7.5, color=c, ha=ha, zorder=7)
ax.plot([], [], '*', ms=11, color=FBOT_C, mec='k', mew=0.4, label='FBOT')
ax.plot([], [], '*', ms=11, color=TDE_C, mec='k', mew=0.4, label='TDE')
ax.plot([], [], '^', ms=8, color=IA_C, mec='k', mew=0.4, label='SN Ia-CSM')

for name, gb, geb, ga, gea, (dx, dy, ha) in GRBS:
    ax.errorbar(ga, gb, xerr=gea, yerr=geb, fmt='D', ms=6, color=GRB_C,
                mec='k', mew=0.4, elinewidth=0.9, capsize=2, zorder=6)
    ax.annotate(name, (ga, gb), textcoords='offset points', xytext=(dx, dy),
                fontsize=7.5, color=GRB_C, ha=ha, zorder=7)
ax.plot([], [], 'D', ms=6, color=GRB_C, mec='k', mew=0.4,
        label='GRB afterglow (Sedov phase)')

ax.set_xlabel(r'optically thin spectral index $\alpha$   ($F_\nu\propto\nu^{-\alpha}$)')
ax.set_ylabel(r'decay index $b\equiv{\rm d}\ln F_\nu/{\rm d}\ln t$')
ax.set_xlim(AMIN, AMAX); ax.set_ylim(YMIN, YMAX)
ax.legend(fontsize=8, loc='center left', bbox_to_anchor=(0.01, 0.40),
          frameon=True, framealpha=0.95, edgecolor='0.7')
ax.grid(alpha=0.2, lw=0.5, zorder=0)
fig.tight_layout()
fig.savefig('../figures/fig_transients.pdf', bbox_inches='tight',
            pad_inches=0.02)
print('wrote ../figures/fig_transients.pdf')
