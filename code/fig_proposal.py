"""
fig_proposal.pdf -- SN 1979C late light curves in five bands, with three tracks
projected from the latest measurement in each band (proposal_sn1979c.py):
A continued achromatic decline / S continued spectral steepening (decline index
depends on frequency) / C illustrative shell model after T_BR. The mid-2027
epoch is marked.
"""
import csv
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from plot_style import use_paper_fonts

use_paper_fonts()
# Drawn at the printed size (MNRAS text width, 7 in) so that the font sizes
# below are the sizes on the page: 9 pt labels, as the body text.
matplotlib.rcParams.update({'font.size': 9, 'axes.labelsize': 9,
                            'xtick.labelsize': 8, 'ytick.labelsize': 8})

with open('../data/proposal_results.json') as f:
    forecast = json.load(f)
b_A, b_C = (forecast[k][1] for k in ('b_A', 'b_C'))
b_S = {float(k): v[1] for k, v in forecast['b_S'].items()}
T_BR, T_OBS = forecast['T_BR'], forecast['T_OBS']

F3, eF3, t3, _ = forecast['new_epoch']['anchor_3GHz']   # interpolated 1.5-6.1 GHz
with open('../data/vlass_sn1979c.json') as f:
    VLASS = [(r['age_yr'], r['forced_mJy'], r['sigma_forced_empirical_mJy'])
             for r in json.load(f)['quicklook']]

ANCH = {f['nu_GHz']: (f['anchor'][2], f['anchor'][0]) for f in forecast['fluxes']}
BANDS = [   # (nu_lo, nu_hi, label, anchor frequency)
    (0.10, 0.20, '0.146 GHz', 0.146),
    (0.55, 0.75, '0.65 GHz', 0.65),
    (1.30, 1.70, '1.4-1.5 GHz', 1.5),
    (2.9, 3.1,   '3 GHz (VLASS)', 3.0),
    (4.3, 8.0,   '4.5-6.1 GHz', 6.1),
]

rows = []
with open('../data/sn1979c.csv') as f:
    for r in csv.DictReader(f):
        if float(r['age_yr']) > 15 and r['limit_flag'] == '0':
            rows.append((float(r['age_yr']), float(r['freq_GHz']),
                         float(r['flux_mJy']), float(r['err_mJy'])))

fig, axes = plt.subplots(2, 3, figsize=(7.0, 4.7), sharex=True)
tt = np.linspace(39.5, 50.5, 200)
handles = None
for ax, (nlo, nhi, lab, nu_a) in zip(axes.flat, BANDS):
    t0, F0 = ANCH[nu_a]
    sel = [(t, F, e) for (t, nu, F, e) in rows if nlo <= nu <= nhi and 39.4 <= t <= 50.5]
    for t, F, e in sel:
        ax.errorbar(t, F, yerr=e, fmt='o', ms=3, color='0.25', capsize=2,
                    elinewidth=0.9)
    if 'VLASS' in lab:
        for t, F, e in VLASS:
            ax.errorbar(t, F, yerr=e, fmt='s', ms=3, mfc='white', color='0.25',
                        capsize=2, elinewidth=0.9)
        ax.plot(t0, F0, 'x', ms=6, color='0.25')
    lA, = ax.plot(tt, F0*(tt/t0)**b_A, '-', color='steelblue', lw=1.2)
    lB, = ax.plot(tt, F0*(tt/t0)**b_S[nu_a], '--', color='seagreen', lw=1.2)
    ax.text(0.05, 0.06, rf'S: $t^{{{b_S[nu_a]:.1f}}}$', transform=ax.transAxes,
            ha='left', va='bottom', fontsize=9, color='seagreen')
    tC = np.where(tt < T_BR, F0*(tt/t0)**b_A,
                  F0*(T_BR/t0)**b_A*(tt/T_BR)**b_C)
    lC, = ax.plot(tt, tC, ':', color='crimson', lw=1.4)
    ax.axvline(T_OBS, color='0.6', lw=1.0, ls='-.')
    ax.set_yscale('log')
    ax.set_title(lab, fontsize=9)
    for axis_fmt in (ax.yaxis.set_major_formatter, ax.yaxis.set_minor_formatter):
        axis_fmt(FuncFormatter(lambda v, _: f'{v:g}'))
    ax.grid(alpha=0.25, lw=0.5)
    handles = [lA, lB, lC]
axes[0, 0].text(T_OBS - 0.25, 0.04, 'mid-2027', fontsize=8, ha='right',
                va='bottom', color='0.4',
                transform=axes[0, 0].get_xaxis_transform())
axL = axes[1, 2]
axL.axis('off')
axL.legend(handles + [plt.Line2D([], [], marker='o', ls='', ms=4, color='0.25'),
                      plt.Line2D([], [], marker='s', ls='', ms=4, mfc='white',
                                 color='0.25'),
                      plt.Line2D([], [], marker='x', ls='', ms=6, color='0.25')],
           [rf'A: achromatic, $t^{{{b_A:.2f}}}$',
            'S: continued steepening',
            rf'C: shell, $t^{{{b_C:.1f}}}$ past {T_BR:g} yr',
            'pointed observations',
            'VLASS Quick Look',
            '3 GHz anchor'],
           loc='center', fontsize=9, frameon=False,
           handlelength=1.8, borderaxespad=0)
for ax in list(axes[1, :2]) + [axes[0, 2]]:
    ax.set_xlabel('age [yr]')
    ax.tick_params(labelbottom=True)
for ax in axes[:, 0]:
    ax.set_ylabel(r'$F_\nu$ [mJy]')
axes[0, 0].set_xlim(39.4, 50.5)
fig.tight_layout()
fig.savefig('../figures/fig_proposal.pdf')
print('wrote ../figures/fig_proposal.pdf')
