"""
Phase 7: the bound as a zero-parameter dynamical discriminant for TDEs/FBOTs.

Test: F_nu ~ t^b nu^-alpha optically thin  =>  any shock (driven, Sedov, snowplow,
coasting) in a k<3 power-law CSM with constant microphysics obeys
b >= -1.5(1+alpha).  A violation proves the system is dynamically finite
(impulsive shell / engine shutoff / CSM cliff) -- no CSM modelling needed.

Regime lines (theory_checks.py S9, all symbolic):
    Sedov (exact):      b = -3(1+alpha)/(5-k)   -> ceiling -(3/5)(1+alpha) at k=0
    snowplow:           b = -1.5(1+alpha) + alpha(3-k)/(4-k)
    coasting (m=1):     b = 3 - k(alpha+3)/2
    fossil band (m=1):  b in [-2p, (1-3p)/2]    (betaB in [1,2]; below the floor
                                                 for alpha > 1/3)

Sample: every TDE/FBOT with a PUBLISHED post-peak optically thin decline index
(literature sweep of 2026-09-04, all values verified against the papers;
see literature/transient_decline_sweep_2026-09-04.md).  tier:
  'fit'   = formal power-law fit with quoted uncertainty
  'slope' = descriptive / two-epoch slope, no published uncertainty
alpha_note marks non-simultaneous or assumed spectral indices.
"""
import json
import numpy as np

def floor_of(al):   return -1.5*(1 + al)
def sedov_ceiling(al): return -0.6*(1 + al)

# name, class, tier, b, eb, alpha, ea, window, band, ref, note
from transient_refits import REFITS


def _refit(name, alpha=None, ea=None):
    """(b, eb, alpha, ea) computed from data/transient_refits.csv; alpha is the
    published value where one is passed in."""
    r = REFITS[name]
    return (r['b'], r['eb'], r['alpha'] if alpha is None else alpha,
            r['ea'] if ea is None else ea)


_W = REFITS['AT2024wpp (cm, late)']

TRANSIENTS = [
    ('CSS161010', 'FBOT', 'fit', -5.1, 0.3, 1.31, 0.03,
     '99-357 d', '8 GHz',
     'Coppejans+2020 ApJL 895 L23',
     'simultaneous alpha at 99 d (p=3.6); mildly relativistic (>=0.55c).'),
    ('AT2018lug (Koala)', 'FBOT', 'fit', -6.8, 0.9, 1.0, None,
     '~340-400 d', '6 GHz',
     'Ho+2020 ApJ 895 49',
     'alpha never measured thin -- ASSUMED 1.0 (their nu^-1); even alpha=2 '
     'leaves a -2.3 margin, compliance needs alpha>=3.5 (p=8). 10 GHz: '
     '-3.2+/-1.4. Few epochs.'),
    ('AT2020vwl flare 2', 'TDE', 'fit', -5.4, 1.4, 0.95, 0.13,
     '~900-1160 d', '5.5 GHz',
     'Goodwin+2025 ApJ 981 122',
     'broken-power-law fit, 67% CI (+1.5/-1.2 symmetrized); 11 GHz -6.6+/-2, '
     '2.75 GHz -5.4+/-2.4 agree; alpha from p=2.90+/-0.26; v~0.05-0.1c '
     '(non-relativistic); delayed second flare.'),
    ('AT2020xnd', 'FBOT', 'slope', -4.3, 0.5, 1.0, None,
     '75-148 d', 'cm (implied)',
     'Bright+2022 ApJ 926 112 (+Ho+2022 ApJ 932 116)',
     'derived from their F_pk~t^-2.2+/-0.2, nu_pk~t^-2.1+/-0.4 with their '
     'FIXED beta2=-1 (alpha=1); Ho+22 quote a descriptive t^-4. mm alpha at '
     '46 d is 2.0+/-0.23 (thermal-e interpretation).'),
    ('ASASSN-15oi flare 2', 'TDE', 'slope', -7.0, None, 0.48, 0.16,
     '2660-2970 d', '~7.5 GHz',
     'Hajela+2025 ApJ 983 29 (+Anumarlapudi+2024: t^-3 at 887 MHz)',
     'two-epoch slope, no published error; alpha_thin 0.64+/-0.03 (2129 d) '
     'to 0.32 (2970 d) -- floor evaluated at the mean; non-relativistic '
     'delayed flare.'),
    ('AT2024tvd flare 2', 'TDE', 'slope', -12.0, None, 0.55, 0.10,
     '~194+ d', 'mm (ALMA/SMA)',
     'Sfaradi+2025 ApJL (arXiv:2508.03807)',
     'descriptive slope, no error; p=2.14 at 151-154 d; rise t^+18 -- '
     'impulsive by inspection; mm cooling caveat.'),
    # ---- passers (control group) ----
    ('AT2018cow (sub-GHz)', 'FBOT', 'fit', -2.07, 0.19, 0.80, 0.50,
     '~100-570 d', '0.4-1.25 GHz',
     'Nayana & Chandra 2021 ApJL 912 L9',
     'inhomogeneous-SSA model fit; p=2.33+/-0.33. The one FBOT segment with '
     'a formally fitted thin decline that PASSES.'),
    ('AT2020mrf', 'FBOT', 'slope', -2.8, 0.2, 1.0, 0.1,
     '261-417 d', '~6 GHz',
     'Yao+2022 ApJ 934 104',
     'two-epoch slope (only two radio epochs exist); alpha at 261 d.'),
    ('AT2019azh', 'TDE', 'slope', -2.3, None, 0.98, 0.02,
     '~300+ d', 'model',
     'Burn+2025 (arXiv:2509.17525): Sedov-Taylor model, p=2.95, k=0.24',
     'implied thin decline of their explicit Sedov fit -- the control case: '
     'the gamma_min>1 Sedov branch b = -3(1+a)/(5-k) + 2(p-2)[2/(5-k)-1] at '
     'their (k,p) gives -2.35, matching; still above the floor, as S4 of the '
     'theory guarantees for p<3.8.'),
    # ---- added in review round 10 (literature/candidate_objects_sweep_2026-12-10.md);
    # b and alpha COMPUTED HERE from the flux table of Perley+2026 (Table 5),
    # statistical errors only; no fitted index is published.
    ('AT2024wpp (mm)', 'FBOT', 'fit', *_refit('AT2024wpp (mm)'),
     '44-113 d', '97.5 GHz',
     'Perley+2026 MNRAS accepted (arXiv:2601.03337)',
     '3-point weighted fit to ALMA 97.5 GHz (43.6, 71.6, 113.5 d); alpha from '
     '97.5-203 GHz at 44 d (1.04+/-0.29 at 72 d); v/c ~ 0.14-0.4 (mildly '
     'relativistic).'),
    ('AT2024wpp (cm, late)', 'FBOT', 'slope', *_refit('AT2024wpp (cm, late)'),
     '112-193 d', '15 GHz',
     'Perley+2026 MNRAS accepted (arXiv:2601.03337)',
     'two-epoch VLA 15 GHz slope; alpha = 1.01+/-0.13 is the 15-33 GHz index '
     'at 112 d; the 10-15 GHz index at 193 d is 1.60+/-0.32, for which the '
     'floor is -3.9 and the decline passes: AT THE FLOOR, alpha-dependent. '
     '10 GHz 193-299 d: b < -4.06 (3 sigma), alpha unmeasured.'),
    # ---- review round 11: the Type Ia-CSM SN 2020eyj, moved here from the
    # census discussion (not a core-collapse SN). b COMPUTED HERE: 5-point
    # weighted fit to the 6 GHz VLA fluxes of Liu Z.-W.+2026 (Table 1);
    # alpha = their joint optically thin index.
    ('SN 2020eyj', 'Ia-CSM', 'fit', *_refit('SN 2020eyj', 0.84, 0.12),
     '842-1302 d', '6 GHz',
     'Liu Z.-W.+2026 (arXiv:2611.20669); Kool+2023 Nature',
     'days since discovery; 6 GHz flat over 623-841 d, then declining; '
     'authors favour a shell whose interaction ends at ~910 d; v ~ 0.08c.'),
]
# Excluded: Sw J1644+57 (relativistic jet; radio decline ~t^-1 anyway,
# Cendes+2021); IGR J12580+0134 (published decline t^-5/3, thin alpha~0.5:
# passes trivially; the recalled t^-5 is not in the literature); AT2018hyz
# (still rising through 2160 d, Cendes+2026); AT2022tsd, AT2023fhn (no
# published post-peak thin decline).

if __name__ == '__main__':
    print('='*100)
    print('PHASE 7: the discriminant applied to TDE/FBOT steep decliners')
    print('  floor = -1.5(1+alpha); margin = b - floor; negative = violation')
    print('  => violation proves finite/impulsive dynamics, zero parameters')
    print('='*100)
    rows = []
    for (name, cls, tier, b, eb, al, ea, win, band, ref, note) in TRANSIENTS:
        fl = floor_of(al)
        marg = b - fl
        if eb is not None:
            efl = 1.5*ea if ea is not None else 0.0
            em = np.hypot(eb, efl)
            sig = -marg/em if marg < 0 else None
            mtxt = '%+.2f +/- %.2f' % (marg, em)
        else:
            em, sig = None, None
            mtxt = '%+.2f (no error published)' % marg
        verdict = ('VIOLATES (%.1f sigma)' % sig if sig else
                   ('VIOLATES (unquantified)' if marg < 0 else 'passes'))
        print()
        print('%-22s %-5s [%s]  %s, %s   (%s)' % (name, cls, tier, win, band, ref))
        print('   b = %+0.2f%s   alpha = %.2f%s   floor = %+0.2f   margin = %s'
              % (b, ('+/-%.2f' % eb) if eb else '',
                 al, ('+/-%.2f' % ea) if ea else ' (assumed)', fl, mtxt))
        print('   %s   note: %s' % (verdict, note))
        rows.append(dict(name=name, cls=cls, tier=tier, b=b, eb=eb, alpha=al,
                         ea=ea, window=win, band=band, ref=ref, floor=fl,
                         margin=marg, emargin=em, sigma=sig, note=note))

    print()
    print('='*100)
    print('robustness of the alpha-free cases (how large must alpha be to comply?)')
    print('='*100)
    for name, b in [('AT2018lug', -6.8), ('ASASSN-15oi flare 2', -7.0),
                    ('AT2024tvd flare 2', -12.0), ('AT2020xnd', -4.3)]:
        al_req = -b/1.5 - 1
        print('   %-22s b = %+5.1f -> compliance needs alpha >= %.2f (p >= %.1f)'
              % (name, b, al_req, 2*al_req + 1))

    print()
    print('='*100)
    print('the control case: AT2019azh against the exact Sedov line')
    print('='*100)
    al, k, p = 0.98, 0.24, 2.95
    m_sed = 2/(5 - k)
    b_base = -3*(1 + al)/(5 - k)
    b_gmin = b_base + 2*(p - 2)*(m_sed - 1)
    print('   Burn+2025 fit Sedov with k = %.2f, p = %.2f (alpha = %.2f):' % (k, p, al))
    print('   exact Sedov line (gamma_min=1):  b = -3(1+alpha)/(5-k) = %+0.2f' % b_base)
    print('   their regime is gamma_min>1 (relativistic injection), which adds')
    print('   2(p-2)(m-1) = %+0.2f  =>  b = %+0.2f -- matching their implied -2.3.'
          % (2*(p - 2)*(m_sed - 1), b_gmin))
    print('   Still above the floor %+0.2f, as S4 of the theory guarantees (p<3.8):'
          % (-1.5*(1 + al)))
    print('   the one steeply-declining TDE with an explicit blast-wave model is')
    print('   exactly reproduced by the formula and obeys the bound; the violators')
    print('   sit 1.3-9.7 units below their floors.')

    print()
    print('='*100)
    print('GRB Sedov-phase afterglows against the two k=0 Sedov lines')
    print('  fixed cutoff (deep Newtonian): b = -(3/5)(1+alpha)')
    print('  moving cutoff (gamma_min>1):   b = (21-15p)/10 = 3/5 - 3 alpha')
    print('='*100)
    # name, b, eb, alpha, ea, broadband p (literature/grb_kn_sweep_2026-09-05.md)
    for name, b, eb, al, ea, p_bb in [('GRB 970508', -1.14, 0.06, 0.50, 0.06, 2.2),
                                      ('GRB 030329', -1.08, 0.03, 0.54, 0.02, 2.12)]:
        b_dn, e_dn = -0.6*(1 + al), np.hypot(eb, 0.6*ea)
        b_mv, e_mv = 0.6 - 3*al, np.hypot(eb, 3*ea)
        print('   %s: b = %+.2f+/-%.2f, alpha = %.2f+/-%.2f' % (name, b, eb, al, ea))
        print('      fixed-cutoff line  %+.3f -> b - line = %+.2f +/- %.2f (%.1f sigma)'
              % (b_dn, b - b_dn, e_dn, abs(b - b_dn)/e_dn))
        print('      moving-cutoff line %+.3f +/- %.2f (radio alpha) -> b - line = %+.2f +/- %.2f (%.1f sigma)'
              % (b_mv, 3*ea, b - b_mv, e_mv, abs(b - b_mv)/e_mv))
        print('      moving-cutoff line at broadband p = %.2f: %+.2f' % (p_bb, (21 - 15*p_bb)/10))
        print('      margin over the floor: %+.2f' % (b + 1.5*(1 + al)))

    print()
    print('='*100)
    print('SN candidates considered in review round 10 (not in the census)')
    print('  literature/candidate_objects_sweep_2026-12-10.md')
    print('='*100)
    # SN 1987A prompt burst: Ball+1995 843 MHz, days 4-300; no contemporaneous alpha.
    b = -1.17
    print('   SN 1987A prompt (843 MHz): b = %+.2f -> passes for any alpha > %.2f'
          % (b, -b/1.5 - 1))
    print('   AT2024wpp late 15 GHz at the 193 d index alpha = 1.60+/-0.32: margin %+.2f +/- %.2f'
          % (_W['b'] + 1.5*(1 + _W['late']['alpha']), np.hypot(_W['eb'], 1.5*_W['late']['ea'])))
    print('   AT2024wpp 10 GHz 193-299 d: b < -4.06 (3 sigma) -> compliance needs alpha > %.2f'
          % (4.06/1.5 - 1))

    with open('../data/transient_results.json', 'w') as f:
        json.dump(rows, f, indent=1)
    print()
    print('wrote ../data/transient_results.json')
