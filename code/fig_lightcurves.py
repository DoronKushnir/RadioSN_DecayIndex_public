"""One appendix figure per census object, using the existing headline selections.

Recomputes the weighted fit and checks it against census_results.json without
changing the census. Left: all positive archived fluxes at their actual frequency,
with selected detections coloured. Right: selected fluxes scaled to 5 GHz with
the fitted alpha, the best-fit curve, and residuals of the original joint fit.
"""
import csv
import json
import shutil
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter
import numpy as np

from bound_test import read_table, select, fit_joint
from cases import CASES

ROOT = Path(__file__).resolve().parents[1]
FIGURES = ROOT/'figures'
PAPER = ROOT/'paper/mnras'
HEADLINE = [
    ('sn1957d', '1990-2011 (CRB94', 'SN 1957D'),
    ('sn1970g', 'cliff only', 'SN 1970G'),
    ('sn1978k', 'thin decline, 14-40', 'SN 1978K'),
    ('sn1979c', 'late decline, 21.5-42 yr, >=1.2', 'SN 1979C'),
    ('sn1980k', 'across the drop', 'SN 1980K'),
    ('sn1986j', 'BB17 fit window', 'SN 1986J shell'),
    ('sn1988z', 'late decline, 5.4', 'SN 1988Z'),
    ('sn1993j', 'post-break, 8.6', 'SN 1993J'),
    ('sn1994i', 'decline, 0.15', 'SN 1994I'),
    ('sn1996cr', 'post-turnover', 'SN 1996cr'),
    ('sn2001gd', 'post-break', 'SN 2001gd'),
    ('sn2001ig', 'decline, 0.75', 'SN 2001ig'),
    ('sn2003l', 'decline, 0.55', 'SN 2003L'),
    ('sn2003bg', 'final decline', 'SN 2003bg'),
    ('sn2004c', 'decline, 2.0', 'SN 2004C'),
    ('sn2006jd', 'late epochs', 'SN 2006jd'),
    ('sn2008iz', 'clean decline', 'SN 2008iz'),
    ('sn2011dh', 'decline, 0.15', 'SN 2011dh'),
]
from cases_extension import EXT_HEADLINE, EXT_NAMES, EXT_NOTES  # noqa: E402
HEADLINE += [(n, EXT_HEADLINE[n], EXT_NAMES[n]) for n in EXT_NAMES]
assert {x[0] for x in HEADLINE} == set(CASES)

CAPTION_NOTES = {
    'sn1957d': r'The 20-cm band, alternative reductions, and stacked measurements are excluded.',
    'sn1970g': r'The conditional fit describes the 2001--2011 drop, and the earlier plateau is not fitted.',
    'sn1978k': r'Duplicate 1992 July reductions, unpublished survey points, and uncertain epochs are excluded.',
    'sn1979c': r'The renewed late decline is fitted, and the earlier flattening and the 146-MHz point are excluded.',
    'sn1980k': r'This is an effective slope across a step, not a smooth physical power-law phase. Superseded reductions are excluded.',
    'sn1986j': r'The low-frequency total flux isolates the shell over this interval, and the central component is not fitted.',
    'sn1988z': r'The late decline is fitted after the absorption-dominated rise.',
    'sn1993j': r'Only the post-break decline is fitted, and the earlier interacting phase is shown for context.',
    'sn1994i': r'The lower-frequency bands are excluded from this fit.',
    'sn1996cr': r'Only the post-turnover decline is fitted, and unpublished survey points are excluded.',
    'sn2001gd': r'The post-break decline is fitted, and early observations and upper limits remain visible for context.',
    'sn2001ig': r'The selected early decline is separate from the much later rebrightening.',
    'sn2003l': r'The selected interval follows the radio maximum in the fitted bands.',
    'sn2003bg': r'The final decline after the radio bumps is fitted, and the low-frequency band is excluded.',
    'sn2004c': r'The selected late interval is fitted jointly across the retained bands.',
    'sn2006jd': r'These observations remain near the radio maximum and provide only a weak test of decline.',
    'sn2008iz': r'The confused low-frequency bands are excluded, and residual structure remains in the selected interval.',
    'sn2011dh': r'Low-frequency observations and rows with uncertain or approximate epochs are excluded.',
}

CAPTION_NOTES.update(EXT_NOTES)

plt.rcParams.update({'font.family': 'serif', 'font.serif': ['STIXGeneral'],
                     'mathtext.fontset': 'stix', 'font.size': 9,
                     'axes.labelsize': 9, 'axes.titlesize': 9,
                     'xtick.labelsize': 8, 'ytick.labelsize': 8,
                     'pdf.fonttype': 42})


# Objects whose figure stays in the paper (the six below the floor, the target
# of the proposed observation, and the delayed interaction SN 2001em); all
# the online supplementary material shows all objects, these included.
IN_PAPER=['sn1986j','sn1957d','sn1996cr','sn1993j','sn1970g','sn2004cc',
          'sn1979c','sn2001em']


def main():
    census=json.loads((ROOT/'data/census_results.json').read_text())
    manifest=[]
    appendix={}                      # name -> figure environment
    raw_count=0
    usable_count=0
    for index,(name,key,title) in enumerate(HEADLINE):
        (label,selection),=[x for x in CASES[name] if key in x[0]]
        expected,=[r for r in census if r['name']==name and key in r['label']]
        rows=read_table(name)
        fitted=select(rows, **selection)
        usable_count+=len(rows)
        p,V,chi2,dof=fit_joint(fitted)
        infl=max(1., np.sqrt(chi2/dof)) if dof>0 else 1.
        eb,ea=infl*np.sqrt(np.diag(V)[1:])
        for got,want in [(p[1],expected['b']),(p[2],expected['alpha']),
                         (eb,expected['eb']),(ea,expected['ea']),
                         (chi2,expected['chi2']),(len(fitted),expected['N'])]:
            assert np.isclose(got,want,rtol=1e-8,atol=1e-10),(name,got,want)
        t,nu,flux,err=np.array([[r[q] for r in fitted] for q in ('t','nu','f','e')])
        tp,nup=np.exp(np.mean(np.log(t))),np.exp(np.mean(np.log(nu)))
        model=np.exp(p[0])*(t/tp)**p[1]*(nu/nup)**(-p[2])
        residual=np.log(flux/model)/(err/flux)
        assert np.isclose(np.sum(residual**2),chi2)
        raw=list(csv.DictReader((ROOT/'data'/f'{name}.csv').open()))
        raw_count+=len(raw)

        fig=plt.figure(figsize=(7.0,3.6))
        gs=fig.add_gridspec(2,2,width_ratios=(1,1),height_ratios=(2.3,1),
                            left=.085,right=.97,bottom=.25,top=.84,
                            wspace=.27,hspace=.07)
        ax=fig.add_subplot(gs[:,0])
        fitax=fig.add_subplot(gs[0,1])
        resax=fig.add_subplot(gs[1,1],sharex=fitax)
        for islimit,marker in [(False,'o'),(True,'v')]:
            context=[]
            for r in raw:
                try:
                    a,ff=float(r['age_yr']),float(r['flux_mJy'])
                    lim=bool(int(r.get('limit_flag') or 0))
                    if a>0 and ff>0 and lim==islimit:
                        context.append((a,ff))
                except (ValueError,TypeError):
                    continue
            if context:
                aa,ff=np.array(context).T
                ax.scatter(aa,ff,s=9 if not islimit else 15,marker=marker,
                           color='0.72',alpha=.55,zorder=1,linewidths=0)
        ax.axvspan(selection['t_min'],selection['t_max'],color='#dce7ef',alpha=.5,zorder=0)
        band_edges=[0,2,4,6,10,20,40,np.inf]
        band_labels=['<2','2–4','4–6','6–10','10–20','20–40','≥40']
        colors=['#1f77b4','#17a4a4','#d48100','#b33b37','#9467bd','#488638','#5e548e']
        legend=[]
        for lo,hi,lab,color in zip(band_edges[:-1],band_edges[1:],band_labels,colors):
            mask=(nu>=lo)&(nu<hi)
            if not mask.any():continue
            ax.errorbar(t[mask],flux[mask],yerr=err[mask],fmt='o',ms=3,
                        lw=.65,color=color,capsize=0,zorder=3)
            scale=(nu[mask]/5.)**p[2]
            fitax.errorbar(t[mask],flux[mask]*scale,yerr=err[mask]*scale,
                          fmt='o',ms=3,lw=.65,color=color,zorder=3)
            resax.scatter(t[mask],residual[mask],s=10,color=color,zorder=3)
            legend.append(Line2D([],[],color=color,marker='o',ls='',ms=3,label=lab))
        tt=np.geomspace(t.min(),t.max(),200)
        fitax.plot(tt,np.exp(p[0])*(tt/tp)**p[1]*(5/nup)**(-p[2]),'k-',lw=1.2)
        resax.axhline(0,color='0.3',lw=.7)
        for a in (ax,fitax,resax):
            a.set_xscale('log')
            a.grid(alpha=.16,lw=.5)
            a.tick_params(which='both',direction='in',top=True,right=True)
        ax.set_yscale('log');fitax.set_yscale('log')
        ax.xaxis.set_major_locator(FixedLocator(np.geomspace(*ax.get_xlim(),4)))
        ax.xaxis.set_major_formatter(FuncFormatter(lambda x,pos: f'{x:.2g}'))
        ax.xaxis.set_minor_formatter(NullFormatter())
        ax.set_xlabel('Age since explosion (yr)')
        resax.set_xlabel('Age since explosion (yr)')
        ax.set_ylabel(r'$F_\nu$ (mJy)')
        fitax.set_ylabel(r'$F_{5\,\mathrm{GHz}}$ (mJy)')
        resax.set_ylabel(r'$\Delta\ln F/\sigma_{\ln F}$')
        fitax.tick_params(labelbottom=False,which='both')
        resax.xaxis.set_major_locator(FixedLocator(np.geomspace(t.min(),t.max(),3)))
        resax.xaxis.set_major_formatter(FuncFormatter(lambda x,pos: f'{x:.2g}'))
        resax.xaxis.set_minor_formatter(NullFormatter())
        ax.set_title('Archived photometry; shaded fit interval',pad=5)
        fitax.set_title('Selected data + joint fit, scaled to 5 GHz',pad=5)
        fig.suptitle(title+rf'  |  $b={p[1]:.2f}\pm{eb:.2f}$, '
                     rf'$\alpha={p[2]:.2f}\pm{ea:.2f}$  |  '
                     rf'$N={len(fitted)}$, $\chi^2/\mathrm{{dof}}={chi2:.1f}/{dof}$',
                     y=.995,fontsize=10)
        legend.append(Line2D([],[],color='0.7',marker='o',ls='',ms=3,label='outside fit'))
        legend.append(Line2D([],[],color='0.7',marker='v',ls='',ms=3,label='upper limit'))
        fig.legend(handles=legend,loc='lower center',ncol=len(legend),
                   fontsize=7,frameon=False,bbox_to_anchor=(.52,-.005),
                   title='Observed frequency (GHz); grey points retain their observed flux',
                   title_fontsize=7,handletextpad=.3,columnspacing=1.1)
        filename=f'fig_lightcurve_{name}.pdf'
        fig.savefig(FIGURES/filename)
        fig.savefig(FIGURES/filename.replace('.pdf','.png'),dpi=130)
        plt.close(fig)
        if (PAPER/'figures').is_dir():   # manuscript tree present
            shutil.copyfile(FIGURES/filename,PAPER/'figures'/filename)
        freqs=sorted(set(nu))
        entry=dict(name=name,title=title,filename=filename,label=label,
                   selection=selection,N=len(fitted),b=float(p[1]),alpha=float(p[2]),
                   eb=float(eb),ea=float(ea),chi2=chi2,dof=dof,
                   log_amplitude=float(p[0]),time_pivot=float(tp),frequency_pivot=float(nup),
                   actual_age_range=[float(t.min()),float(t.max())],
                   selected_frequencies=freqs,archive_rows=len(raw))
        manifest.append(entry)
        appendix[name]=(r'\begin{figure*}'+'\n'+r'\centering'+
                        '\n'+r'\includegraphics[width=\textwidth]{figures/'+filename+'}\n'+
                        r'\caption{'+title+'. '+CAPTION_NOTES[name]+
                        (f" The fit selection is ${float(t.min()):.3g}\\leq t\\leq {float(t.max()):.3g}$~yr, with each band starting at its own age, and the "
                         if 'bands' in selection else
                         f" The fit selection is ${selection['t_min']:g}\\leq t\\leq {selection['t_max']:g}$~yr, and the ")+
                        f"retained frequencies span {min(freqs):g}--{max(freqs):g}~GHz. "+
                        'PANELS}'+
                        '\n'+r'\label{fig:lightcurve_'+name+'}\n'+
                        r'\end{figure*}'+'\n')
        print(f'{title}: {len(fitted)} points; census parameters reproduced')
    output=dict(objects=len(manifest),archive_rows=raw_count,
                usable_detections=usable_count,
                selected_detections=sum(x['N'] for x in manifest),fits=manifest)
    (ROOT/'data/lightcurve_fit_manifest.json').write_text(json.dumps(output,indent=2)+'\n')
    if (PAPER/'figures').is_dir():       # LaTeX fragments: paper appendix and supplement
        def block(names,panels):
            out=[]
            for k,n in enumerate(names):
                out.append(appendix[n].replace('PANELS',panels))
                if k%2==1:out.append(r'\clearpage'+'\n')
            return '\n'.join(out)
        rest=[n for n,*_ in HEADLINE]      # the supplement shows all objects
        (FIGURES/'lightcurve_appendix.tex').write_text(block(
            IN_PAPER,r'The panel conventions are defined in Appendix~\ref{app:lightcurves}.'))
        (FIGURES/'lightcurve_supplement.tex').write_text(block(
            rest,'The panel conventions are defined at the start of this document.'))
        shutil.copyfile(FIGURES/'lightcurve_supplement.tex',
                        PAPER/'figures'/'lightcurve_supplement.tex')
    print({k:v for k,v in output.items() if k!='fits'})


if __name__=='__main__':main()
