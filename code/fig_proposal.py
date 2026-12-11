"""
fig_proposal.pdf -- phase 8. SN 1979C late light curves in four bands, with the
three scenario tracks (A interaction / B cooling break / C fossil crossing)
projected from the 2019-2020 anchors, and the proposed 2027 epoch marked.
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

with open('../data/proposal_results.json') as f:
    forecast = json.load(f)
b_A, b_B, b_C = (forecast[k][1] for k in ('b_A', 'b_B', 'b_C'))
T_BR, T_OBS = forecast['T_BR'], forecast['T_OBS']

F3, eF3, t3, _ = forecast['new_epoch']['anchor_3GHz']   # interpolated 1.5-6.1 GHz
with open('../data/vlass_sn1979c.json') as f:
    VLASS = [(r['age_yr'], r['forced_mJy'], r['sigma_forced_empirical_mJy'])
             for r in json.load(f)['quicklook']]

BANDS = [   # (nu_lo, nu_hi, label, anchor: (t0, F0), B applies?)
    (0.10, 0.20, '0.146 GHz (LOFAR)', (39.79, 4.60), True),
    (0.55, 0.75, '0.65 GHz (uGMRT b4)', (40.79, 1.76), True),
    (1.30, 1.70, '1.4-1.5 GHz', (41.41, 1.014), True),
    (2.9, 3.1,   '3 GHz (VLASS; interpolated anchor)', (t3, F3), False),
    (4.3, 8.0,   '4.5-6.1 GHz', (41.62, 0.37), False),
]

rows = []
with open('../data/sn1979c.csv') as f:
    for r in csv.DictReader(f):
        if float(r['age_yr']) > 15 and r['limit_flag'] == '0':
            rows.append((float(r['age_yr']), float(r['freq_GHz']),
                         float(r['flux_mJy']), float(r['err_mJy'])))

fig, axes = plt.subplots(2, 3, figsize=(10.2, 6.2), sharex=True)
tt = np.linspace(39.5, 50.5, 200)
handles = None
for ax, (nlo, nhi, lab, (t0, F0), has_B) in zip(axes.flat, BANDS):
    sel = [(t, F, e) for (t, nu, F, e) in rows if nlo <= nu <= nhi and 39.4 <= t <= 50.5]
    for t, F, e in sel:
        ax.errorbar(t, F, yerr=e, fmt='o', ms=4, color='0.25', capsize=2,
                    elinewidth=0.9)
    if 'VLASS' in lab:
        for t, F, e in VLASS:
            ax.errorbar(t, F, yerr=e, fmt='s', ms=4, mfc='white', color='0.25',
                        capsize=2, elinewidth=0.9)
        ax.plot(t0, F0, 'x', ms=6, color='0.25')
    lA, = ax.plot(tt, F0*(tt/t0)**b_A, '-', color='steelblue', lw=1.6)
    lB, = ax.plot(tt, F0*(tt/t0)**b_B if has_B else np.nan*tt, '--',
                  color='seagreen', lw=1.6)
    tC = np.where(tt < T_BR, F0*(tt/t0)**b_A,
                  F0*(T_BR/t0)**b_A*(tt/T_BR)**b_C)
    lC, = ax.plot(tt, tC, ':', color='crimson', lw=1.8)
    ax.axvline(T_OBS, color='0.6', lw=1.0, ls='-.')
    ax.set_yscale('log')
    ax.set_title(lab, fontsize=9.5)
    for axis_fmt in (ax.yaxis.set_major_formatter, ax.yaxis.set_minor_formatter):
        axis_fmt(FuncFormatter(lambda v, _: f'{v:g}'))
    ax.grid(alpha=0.25, lw=0.5)
    handles = [lA, lB, lC]
axes[0, 0].text(T_OBS - 0.25, 4.55, 'proposed\nepoch', fontsize=7.5, ha='right',
                va='top', color='0.4')
axL = axes[1, 2]
axL.axis('off')
axL.legend(handles + [plt.Line2D([], [], marker='o', ls='', ms=4, color='0.25'),
                      plt.Line2D([], [], marker='s', ls='', ms=4, mfc='white',
                                 color='0.25'),
                      plt.Line2D([], [], marker='x', ls='', ms=6, color='0.25')],
           [rf'A: interaction, $t^{{{b_A:.2f}}}$',
            rf'B: below cooling break, $t^{{{b_B:.2f}}}$',
            rf'C: shell model, $t^{{{b_C:.1f}}}$ past {T_BR:g} yr',
            'pointed observations (Lundqvist et al.)',
            'VLASS Quick Look (this work)',
            '3 GHz anchor (interpolated)'],
           loc='center', fontsize=8.5, frameon=False)
for ax in list(axes[1, :2]) + [axes[0, 2]]:
    ax.set_xlabel('age [yr]')
    ax.tick_params(labelbottom=True)
for ax in axes[:, 0]:
    ax.set_ylabel(r'$F_\nu$ [mJy]')
axes[0, 0].set_xlim(39.4, 50.5)
fig.tight_layout()
fig.savefig('../figures/fig_proposal.pdf')
print('wrote ../figures/fig_proposal.pdf')
