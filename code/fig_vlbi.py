"""
fig_vlbi.pdf -- phase 4, two panels.

Left:  the (m, b/(1+alpha)) plane. The m-informed driven-wave floor is the
       diagonal b/(1+alpha) = -1.5 m; the universal floor is the horizontal
       -1.5. The wedge between them is forbidden only once m is measured.
Right: the exact inversion k(b,alpha,m), n(m,k) as Monte-Carlo clouds against
       the physical domain (k < 3, n > 5). Violators land outside in BOTH
       coordinates; passers land inside with tight k and (correctly) loose n.
"""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from plot_style import use_paper_fonts

use_paper_fonts()
from vlbi_test import TESTS, load_census, k_of, n_of

rng = np.random.default_rng(11)
NS = 4000
census = load_census()

OBJS = []   # skip the 1979C broken-fit variant in the figure (text-only)
for T in TESTS:
    if 'broken-fit' in T['disp']:
        continue
    r = census[T['census']]
    OBJS.append((T['disp'], r['b'], r['eb'], r['alpha'], r['ea'], T['m'], T['em']))

COLS = {'SN 1993J (post-break)': 'crimson',
        'SN 1986J shell':        'darkorange',
        'SN 1996cr':             'firebrick',
        'SN 1979C (late)':       'mediumpurple',
        'SN 2008iz':             'seagreen',
        'SN 2011dh':             'steelblue'}

fig, (axL, axR) = plt.subplots(1, 2, figsize=(9.8, 4.1))

# ---------------- left: (m, b/(1+alpha)) ----------------
mm = np.linspace(0.4, 1.02, 200)
axL.fill_between(mm, -1.5*mm, -3.4, color='0.88', zorder=0)
axL.plot(mm, -1.5*mm, 'k-', lw=1.3, zorder=2)
axL.axhline(-1.5, color='k', ls=':', lw=1.0, zorder=1)
axL.text(0.43, -1.44, r'universal floor $-\frac{3}{2}$', fontsize=8, va='bottom')
axL.text(0.565, -1.5*0.565 + 0.05, r'$m$-informed floor $-\frac{3}{2}m$',
         fontsize=8, va='bottom', ha='center', rotation=-16)
axL.text(0.72, -3.15, 'forbidden at measured $m$', fontsize=8.5, ha='center',
         color='0.35')
for disp, b, eb, al, ea, m, em in OBJS:
    y = b/(1 + al)
    ey = np.hypot(eb/(1 + al), b*ea/(1 + al)**2)
    c = COLS[disp]
    axL.errorbar(m, y, xerr=em, yerr=ey, fmt='o', ms=4.5, color=c,
                 elinewidth=1.1, capsize=2, zorder=4)
    dx, dy, ha = 0.015, 0.05, 'left'
    if disp == 'SN 1996cr':   dx, dy, ha = 0.0, 0.17, 'center'
    if disp == 'SN 1979C (late)': dx, dy, ha = 0.02, -0.33, 'left'
    if disp == 'SN 2011dh':   dx, dy, ha = -0.015, 0.05, 'right'
    axL.text(m + dx, y + dy, disp.replace(' (post-break)', '\n(post-break)'),
             fontsize=7.5, color=c, ha=ha, va='bottom')
axL.set_xlabel(r'VLBI expansion index $m$   ($R\propto t^{\,m}$)')
axL.set_ylabel(r'$b\,/\,(1+\alpha)$')
axL.set_xlim(0.4, 1.02); axL.set_ylim(-3.4, 0.2)
axL.grid(alpha=0.25, lw=0.5, zorder=0)

# ---------------- right: the (k, n) inversion ----------------
axR.axvspan(3.0, 4.6, color='0.88', zorder=0)
axR.axhspan(-2, 5.0, xmin=0, xmax=(3.0 - 1.2)/(4.6 - 1.2), color='0.88', zorder=0)
axR.axvline(3, color='k', lw=1.0, zorder=1)
axR.plot([1.2, 3.0], [5, 5], 'k-', lw=1.0, zorder=1)
axR.text(3.72, 26, 'no CSM\npower law\n($k\\geq3$)', fontsize=8, ha='center',
         color='0.35')
axR.text(2.05, 2.4, 'no self-similar ejecta ($n\\leq5$)', fontsize=8,
         ha='center', color='0.35')
for disp, b, eb, al, ea, m, em in OBJS:
    bs = rng.normal(b, eb, NS)
    als = np.clip(rng.normal(al, ea, NS), 0.05, None)
    ms = np.clip(rng.normal(m, em, NS), 0.05, 0.999)
    ks = k_of(bs, ms, 2*als + 1)
    ns = n_of(ms, ks)
    c = COLS[disp]
    axR.scatter(ks, ns, s=1.2, color=c, alpha=0.10, lw=0, zorder=3,
                rasterized=True)
    kmed, nmed = np.median(ks), np.median(ns)
    axR.plot(kmed, nmed, 'o', ms=4.5, mfc=c, mec='k', mew=0.6, zorder=5)
    dx, dy, ha = 0.06, 1.0, 'left'
    if disp == 'SN 1986J shell':        dx, dy, ha = 0.10, 2.6, 'left'
    if disp == 'SN 1996cr':             dx, dy, ha = 0.12, -2.6, 'left'
    if disp == 'SN 1993J (post-break)': dx, dy, ha = -0.08, -0.6, 'right'
    if disp == 'SN 1979C (late)':       dx, dy, ha = -0.02, 3.2, 'right'
    if disp == 'SN 2011dh':             dx, dy, ha = 0.10, 1.5, 'left'
    axR.text(kmed + dx, nmed + dy, disp, fontsize=7.5, color=c, ha=ha)
axR.set_xlabel(r'inverted CSM slope $k$')
axR.set_ylabel(r'inverted ejecta slope $n$')
axR.set_xlim(1.2, 4.6); axR.set_ylim(-2, 42)
axR.grid(alpha=0.25, lw=0.5, zorder=0)

fig.tight_layout()
fig.savefig('../figures/fig_vlbi.pdf', dpi=200)
print('wrote ../figures/fig_vlbi.pdf')
