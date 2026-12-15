"""
Phase 4: the over-determined (b, alpha, m) test for VLBI-resolved SNe.

With a measured expansion index m (R ~ t^m), the master formula
    b = 3m + [(2-k)m - 2] q,   q = (p+5)/4,  p = 2 alpha + 1
has one unknown: k is a MEASUREMENT (theory.tex Sec. "What a measured expansion
index adds", verified in theory_checks.py Sec. 8):
    k = 2[m(p+11) - 2b - (p+5)] / [m (p+5)],     n = (3 - m k)/(1 - m).
Verdicts, in three tiers:
  (i)   b < -1.5(1+alpha)                      universal violation (m-free);
  (ii)  b < -1.5 m (1+alpha)                   violates the m-informed floor
                                               (driven-wave family at measured m);
  (iii) otherwise: unique (k, n); physical iff k < 3 and n > 5.
Momentum floor (weakest dynamics): b >= 3m - (2m+1) q  <=>  k <= 4 - 1/m.

(b, alpha) come from the census fits (data/census_results.json, cases.py windows);
m values below are transcribed from the VLBI literature (see VLBI dict for refs),
matched as closely as the published expansion curves allow to the flux-fit windows.
Errors propagated by Monte Carlo (Gaussian, 200k draws), with the b-alpha
correlation ignored (it is small after the sqrt(chi2/dof) inflation) and m
independent by construction (different observable).
"""
import json, numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
NMC = 200_000

def k_of(b, m, p):  return 2*(m*(p + 11) - 2*b - (p + 5))/(m*(p + 5))
def n_of(m, k):     return (3 - m*k)/(1 - m)
def b_model(m, k, p): return 3*m + ((2 - k)*m - 2)*(p + 5)/4.

# ---------------------------------------------------------------------------
# VLBI expansion indices (literature sweep of 2026-09-04, all values verified
# against the papers).  m_window = years since explosion the m fit spans;
# census = (name, label) of the (b, alpha) selection in census_results.json.
# ---------------------------------------------------------------------------
TESTS = [
    dict(disp='SN 1993J (post-break)',
         census=('sn1993j', 'post-break, 8.6-13.6 yr, 1.2-23 GHz'),
         m=0.796, em=0.005, m_window='1.1-12.6 yr (day 390-4600)',
         ref='Marti-Vidal+2011a A&A 526 A142 (5-22 GHz, both groups homogenized)',
         note=('post-day-4000 sizes fall BELOW the power law -> true late m < '
               '0.796: using 0.796 is conservative (higher m = lower floor). '
               'Variant: m = 0.87+/-0.02 at 1.7 GHz.')),
    dict(disp='SN 1986J shell',
         census=('sn1986j', 'same, BB17 fit window 14-29.1 yr'),
         m=0.69, em=0.03, m_window='5.5-25.6 yr (compatible through 31.6 yr)',
         ref='Bietenholz, Bartel & Rupen 2010 ApJ 712 1057',
         note='theta_90% of shell; window matches the flux fit well.'),
    dict(disp='SN 1996cr',
         census=('sn1996cr', 'post-turnover, 15.5-26.5 yr, 1.2-40 GHz (ATCA/MeerKAT)'),
         m=0.608, em=0.139, m_window='11.8-24.5 yr (LBA, 3 epochs)',
         ref='Bietenholz+2023 MNRAS 521 2239',
         note=('m applies only after the dense-shell interaction (~11.8 yr); '
               'excellent window match to the flux fit.')),
    dict(disp='SN 1979C (late)',
         census=('sn1979c', 'late decline, 21.5-42 yr, >=1.2 GHz'),
         m=0.91, em=0.09, m_window='3.7-25.9 yr',
         ref='Marcaide+2009 A&A 503 869',
         note=('VLBI ends at 25.9 yr; flux window extends to 42 yr -- '
               'extrapolation. Variant below: broken fit m = 0.74+/-0.17 past '
               '~17 yr (Bartel & Bietenholz 2003 ApJ 591 301).')),
    dict(disp='SN 1979C (late, broken-fit m)',
         census=('sn1979c', 'late decline, 21.5-42 yr, >=1.2 GHz'),
         m=0.74, em=0.17, m_window='17-22 yr (marginal deceleration)',
         ref='Bartel & Bietenholz 2003 ApJ 591 301 (broken-fit branch)',
         note='variant of the above; single-power-law m = 0.95+/-0.03.'),
    dict(disp='SN 2008iz',
         census=('sn2008iz', 'clean decline, 1.1-4.0 yr, >=4.5 GHz'),
         m=0.86, em=0.02, m_window='0.2-3.8 yr (day 73-1400)',
         ref='Kimani+2016 A&A 593 A18',
         note='cleanest m of the sample; window matches the flux fit.'),
    dict(disp='SN 2011dh',
         census=('sn2011dh', 'decline, 0.15-3.5 yr, >=4.4 GHz'),
         m=0.92, em=0.10, m_window='0.01-1.2 yr (day 4-453)', kind='VLBI+SSA',
         ref='Bietenholz+2012 ApJ 751 125 (+de Witt+2016 m=0.97+/-0.01 stat)',
         note=('hybrid VLBI+SSA fit, model-dependent; VLBI-only pair gives '
               'm ~ 1.0 +/- 0.35. Covers only the first third of the flux '
               'window.')),
]
# SN 2014C (m = 0.77+/-0.03 over 1.1-4.8 yr, Bietenholz+2021 MNRAS 502 1694)
# is excluded: its radio light curve is flat over those epochs (shock inside /
# exiting the dense shell) -- there is no declining power-law b to test.

def load_census():
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, '..', 'data', 'census_results.json')) as f:
        rows = json.load(f)
    return {(r['name'], r['label']): r for r in rows}

def truncated_normal(mean, sigma, lo, hi, size):
    """Gaussian restricted to lo < x < hi by rejection (NOT clipping: clipped
    draws would pile up on the boundary, at the singularity of n(m, k))."""
    out = np.empty(0)
    while out.size < size:
        x = rng.normal(mean, sigma, 2*size)
        out = np.concatenate([out, x[(x > lo) & (x < hi)]])
    return out[:size]


def run_object(name, b, eb, al, ea, m, em, label='', rho=0.0):
    """Monte-Carlo the inversion; return summary dict and print a block.

    (b, alpha) are drawn jointly with the correlation rho of the flux fit
    (census_results.json; the covariance scaling leaves rho unchanged).
    m is drawn from the quoted Gaussian truncated to 0 < m < 1, the prior of a
    decelerating shock; frac_m_gt1 is the part of the untruncated Gaussian that
    the prior removes.
    """
    cov = [[eb**2, rho*eb*ea], [rho*eb*ea, ea**2]]
    bs, als = rng.multivariate_normal([b, al], cov, NMC).T
    als = np.clip(als, 0.05, None)
    ms = truncated_normal(m, em, 0.0, 1.0, NMC)
    frac_gt1 = float(np.mean(rng.normal(m, em, NMC) >= 1.0))
    # the same probability with the untruncated Gaussian (procedure dependence)
    P_m_gauss = float(np.mean(bs < -1.5*rng.normal(m, em, NMC)*(1 + als)))
    ps = 2*als + 1
    ks = k_of(bs, ms, ps)
    ns = n_of(ms, ks)

    floor_u = -1.5*(1 + als)                    # universal
    floor_m = -1.5*ms*(1 + als)                 # m-informed driven wave
    floor_p = 3*ms - (2*ms + 1)*(ps + 5)/4.     # momentum
    P_u = np.mean(bs < floor_u)                 # prob of universal violation
    P_m = np.mean(bs < floor_m)
    P_p = np.mean(bs < floor_p)
    phys = (ks < 3) & (ns > 5)
    P_phys = np.mean(phys)

    kq = np.percentile(ks, [16, 50, 84])
    nq = np.percentile(ns, [16, 50, 84])
    marg_m = bs - floor_m
    mq_ = np.percentile(marg_m, [16, 50, 84])
    sig_m = mq_[1]/(0.5*(mq_[2] - mq_[0])) if mq_[1] < 0 else np.nan

    print('%s  [%s]' % (name, label))
    print('   inputs: b = %+.2f +/- %.2f, alpha = %.2f +/- %.2f (rho = %+.2f), m = %.2f +/- %.2f'
          ' (%.0f%% of the Gaussian above m = 1, removed by the prior)'
          % (b, eb, al, ea, rho, m, em, 100*frac_gt1))
    print('   inversion: k = %.2f (+%.2f/-%.2f)   n = %.1f (+%.1f/-%.1f)'
          % (kq[1], kq[2]-kq[1], kq[1]-kq[0], nq[1], nq[2]-nq[1], nq[1]-nq[0]))
    print('   m-informed floor -1.5 m (1+alpha) = %+.2f ; margin %+.2f (+%.2f/-%.2f)'
          % (np.median(floor_m), mq_[1], mq_[2]-mq_[1], mq_[1]-mq_[0]))
    print('   P(violate universal) = %.4f   P(violate m-floor) = %.4f'
          '   P(violate momentum) = %.4f' % (P_u, P_m, P_p))
    print('   P(physical (k<3, n>5) solution exists) = %.4f' % P_phys)
    if P_phys > 0.5:
        kok = np.percentile(ks[phys], [16, 50, 84])
        nok = np.percentile(ns[phys], [16, 50, 84])
        print('   physical-branch solution: k = %.2f (+%.2f/-%.2f), n = %.1f (+%.1f/-%.1f)'
              % (kok[1], kok[2]-kok[1], kok[1]-kok[0],
                 nok[1], nok[2]-nok[1], nok[1]-nok[0]))
    print()
    return dict(name=name, b=b, eb=eb, al=al, ea=ea, rho=rho, m=m, em=em,
                frac_m_gt1=frac_gt1, P_m_gauss=P_m_gauss, sigma_m=float(sig_m),
                k=kq[1], k_lo=kq[1]-kq[0], k_hi=kq[2]-kq[1],
                n=nq[1], n_lo=nq[1]-nq[0], n_hi=nq[2]-nq[1],
                P_u=P_u, P_m=P_m, P_p=P_p, P_phys=P_phys,
                margin_m=mq_[1], em_lo=mq_[1]-mq_[0], em_hi=mq_[2]-mq_[1])

if __name__ == '__main__':
    census = load_census()
    print('='*88)
    print('PHASE 4: over-determined (b, alpha, m) test, %d MC draws per object' % NMC)
    print('='*88)
    print()
    results = []
    for T in TESTS:
        r = census[T['census']]
        print('   VLBI m: %s (%s)' % (T['ref'], T['m_window']))
        print('   note: %s' % T['note'])
        res = run_object(T['disp'], r['b'], r['eb'], r['alpha'], r['ea'],
                         T['m'], T['em'], label=r['label'], rho=r['rho'])
        res['disp'] = T['disp']
        res['m_kind'] = T.get('kind', 'VLBI')
        res['m_window'] = T['m_window']
        res['flux_window'] = [r['t_min'], r['t_max']]
        results.append(res)

    with open('../data/vlbi_results.json', 'w') as f:
        json.dump(results, f, indent=1)
    print('wrote ../data/vlbi_results.json')

    # -----------------------------------------------------------------------
    # Second referee round: the m-informed margin of the three objects below
    # the bound for the alternative selections of robustness.py. The quoted
    # significance must not be read from the headline selection alone.
    # -----------------------------------------------------------------------
    import contextlib, io
    from bound_test import fit_joint, read_table, select
    import robustness as rb
    VARIANTS = {
        'sn1993j': [('nu >= 1.2 GHz (headline)', {}), ('nu >= 4.5 GHz', dict(nu_min=4.5)),
                    ('nu >= 8 GHz', dict(nu_min=8.0)),
                    ('later half, 10.5-13.6 yr', dict(t_min=10.5))],
        'sn1986j': [('headline', {}), ('nu >= 1.2 GHz (without the 0.32 GHz flux)', dict(nu_min=1.2))],
        'sn1996cr': [('headline', {}),
                     ('one of the two same-day 2.1 GHz fluxes',
                      dict(exclude_ids=('sn1996cr-103',), independent=())),
                     ('with the two RACS catalogue fluxes', dict(exclude_refs=(), sources=None))],
    }
    MOF = {T['census'][0]: T for T in TESTS[:3]}
    print()
    print('='*88)
    print('m-informed margin for alternative selections')
    print('='*88)
    variants = {}
    for name, vs in VARIANTS.items():
        with contextlib.redirect_stdout(io.StringIO()):
            allrows = read_table(name)
        T = MOF[name]
        variants[name] = []
        for lab, change in vs:
            rows = select(allrows, **dict(rb.headline(name), **change))
            p, V, chi2, dof = fit_joint(rows)
            s = rb.summary(p, V, chi2, dof)
            rho = float(V[1, 2]/np.sqrt(V[1, 1]*V[2, 2]))
            with contextlib.redirect_stdout(io.StringIO()):
                res = run_object(T['disp'], s['b'], s['eb'], s['alpha'], s['ea'],
                                 T['m'], T['em'], label=lab, rho=rho)
            v = dict(label=lab, N=len(rows), chi2=chi2, dof=dof, delta=s['delta'], ed=s['ed'],
                     margin_m=float(res['margin_m']), em_lo=float(res['em_lo']),
                     em_hi=float(res['em_hi']), sigma_m=-res['sigma_m'], P_m=float(res['P_m']))
            variants[name].append(v)
            print('%-9s %-44s N=%2d chi2/dof=%6.1f/%-2d  Delta=%+.2f+/-%.2f (%.1f sigma)  Delta_m=%+.2f (+%.2f/-%.2f)  %.1f sigma' % (
                name, lab, v['N'], chi2, dof, v['delta'], v['ed'], -v['delta']/v['ed'],
                v['margin_m'], v['em_hi'], v['em_lo'], v['sigma_m']))
    with open('../data/vlbi_variants.json', 'w') as f:
        json.dump(variants, f, indent=1)
    print('wrote ../data/vlbi_variants.json')
