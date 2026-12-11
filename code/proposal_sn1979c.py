"""
Phase 8: the one observation -- a second sub-GHz epoch of SN 1979C.

SN 1979C (t0 = 1979-04-04) sits AT the universal floor (margin +0.12+/-0.23,
census) and BELOW its m-informed floor with P = 0.66 (phase 4: m = 0.91+/-0.09,
inverted n = 4.3 straddling the n>5 boundary). Three hypotheses for the next
decade, with distinct sub-GHz signatures:

  A. INTERACTION CONTINUES (steep k ~ 2.9): every band declines at the measured
     b = -2.32 +/- 0.19; the SED shape is frozen (alpha = 0.63 everywhere below
     any break).
  B. COOLING BREAK at nu_c ~ 1.5 GHz (Lundqvist+2026): bands below nu_c are
     uncooled and decline SHALLOWER by (1/2) dln nu_c/dln t, with
     dln nu_c/dln t = 1 - (3/2)(2-k) m  (theory_checks.py S5). With the
     interaction solution (k = 2.86 +/- 0.15, m = 0.91 +/- 0.09) nu_c RISES
     (~t^+2.2), so each GHz band should also FLATTEN as nu_c sweeps past it.
     The +2 cooled-floor bound assumes p>2. Interpreting alpha=0.63 as
     a cooled index instead gives p=1.26, so that bound cannot exclude B.
     An electron high-energy cutoff would be required for its normalization.
  C. FOSSIL CROSSING (the phase 4-6 forecast): injection ends, all bands
     follow an illustrative flux-frozen tangential-field shell model with
     thickness ell ~ R^s, uniform s in [0,1], and the existing m prior.
     This is a geometry-dependent forecast, not a unique fossil prediction.

Anchors (data/sn1979c.csv, all from Lundqvist+2026 Table 1):
  0.146 GHz: 4.60 +/- 0.36 mJy at 39.79 yr   (LOFAR/LoTSS)
  0.650 GHz: 1.76 +/- 0.09 mJy at 40.79 yr   (uGMRT band 4)
  1.26  GHz: 1.22 +/- 0.05 mJy at 40.79 yr   (uGMRT band 5)
  1.50  GHz: 1.014 +/- 0.033 mJy at 41.41 yr (e-MERLIN)
  6.1   GHz: 0.37 +/- 0.02 mJy at 41.62 yr   (VLA)
"""
import numpy as np
import json
from pathlib import Path
from fossil_model import slope

rng = np.random.default_rng(3)
NMC = 100_000

b_obs, eb = -2.32, 0.19
al, ea = 0.63, 0.07
m_v, em = 0.91, 0.09
k_v, ek = 2.86, 0.15
p = 2*al + 1

T_OBS = 48.2   # proposed epoch, ~2027 Jun (uGMRT Cycle 52 window Apr-Sep 2027)

ANCHORS = [   # (nu GHz, F mJy, err, t_anchor yr, instrument)
    (0.146, 4.60, 0.36, 39.79, 'LOFAR HBA'),
    (0.650, 1.76, 0.09, 40.79, 'uGMRT band 4'),
    (1.26,  1.22, 0.05, 40.79, 'uGMRT band 5'),
    (1.50,  1.014, 0.033, 41.41, 'e-MERLIN L'),
    (6.1,   0.37, 0.02, 41.62, 'VLA C'),
]

# scenario decline indices (MC where errors matter)
bs_A = rng.normal(b_obs, eb, NMC)
ms = np.clip(rng.normal(m_v, em, NMC), 0.05, 0.999)
ks = rng.normal(k_v, ek, NMC)
dlnnuc = 1 - 1.5*(2 - ks)*ms                    # dln nu_c / dln t
bs_B_low = bs_A + 0.5*dlnnuc                    # below the (rising) break
shell_s = rng.uniform(0, 1, NMC)
ps = 2*np.clip(rng.normal(al, ea, NMC), 0.05, None) + 1
bs_C = slope(ps, shell_s, ms, field='tangential')

def q16_50_84(x): return np.percentile(x, [16, 50, 84])

print('='*92)
print('PHASE 8: predictions for a %.1f yr (2027) epoch of SN 1979C' % T_OBS)
print('='*92)
print('scenario decline indices:')
for lab, arr in [('A interaction (all bands)', bs_A),
                 ('B cooling: below-break bands', bs_B_low),
                 ('C fossil band (all bands)', bs_C)]:
    lo, md, hi = q16_50_84(arr)
    print('   %-30s b = %+.2f (+%.2f/-%.2f)' % (lab, md, hi - md, md - lo))
lo, md, hi = q16_50_84(dlnnuc)
print('   dln nu_c/dln t = %+.2f (+%.2f/-%.2f)  -> nu_c RISES; from 1.5 GHz at'
      ' 41.4 yr:' % (md, hi - md, md - lo))
nuc = 1.5*(T_OBS/41.41)**dlnnuc
lo, mdn, hi = q16_50_84(nuc)
print('   nu_c(%.1f yr) = %.1f (+%.1f/-%.1f) GHz -- the 1.5 GHz band exits the'
      ' cooled branch' % (T_OBS, mdn, hi - mdn, mdn - lo))

print()
print('cooling interpretation: if alpha=%.2f is cooled, p=2*alpha=%.2f < 2.'
      % (al, 2*al))
print('   The adiabatic +2 cooled-floor bound assumes p>2 and cannot be applied.')
print('   A high-energy cutoff must be specified for the electron normalization.')
print('   A downward-moving break needs k < 2-2/(3m) = %.2f, whereas the adopted'
      % (2 - 2/(3*m_v)))
print('   interaction parameters give a rising break. B remains an illustrative track.')

print()
print('predicted fluxes at %.1f yr (mJy):' % T_OBS)
print('   %-14s %-9s %9s %9s %9s   %s' % ('band', 'anchor', 'A', 'B', 'C',
                                          'A-B / A-C separation'))
rows = []
for nu, F0, eF0, t0, inst in ANCHORS:
    lr = np.log(T_OBS/t0)
    F0s = rng.normal(F0, eF0, NMC)
    FA = F0s*np.exp(bs_A*lr)
    # B: sub-break bands (nu < nu_c track) fade shallow; bands still above
    # nu_c at T_OBS keep the cooled (steep) decline -- for 6 GHz use A-like.
    below = nu < nuc
    FB = np.where(below, F0s*np.exp(bs_B_low*lr), F0s*np.exp(bs_A*lr))
    # C: continue at b_obs until a break at t_br = 43 yr, then fossil
    t_br = 43.0
    lr1, lr2 = np.log(min(t_br, T_OBS)/t0), np.log(T_OBS/max(t_br, t0))
    FC = F0s*np.exp(bs_A*np.maximum(lr1, 0))*np.exp(bs_C*np.maximum(lr2, 0))
    qa, qb, qc = q16_50_84(FA), q16_50_84(FB), q16_50_84(FC)
    # discrimination: required 1-sigma flux error for 3-sigma A-B separation
    for_ab = abs(qa[1] - qb[1])/3.0
    for_ac = abs(qa[1] - qc[1])/3.0
    print('   %-14s %5.2f mJy  %9s %9s %9s   need sigma_F < %.0f / %.0f uJy'
          % ('%.3f GHz' % nu, F0,
             '%.2f' % qa[1], '%.2f' % qb[1], '%.2f' % qc[1],
             1e3*for_ab, 1e3*for_ac))
    rows.append((nu, inst, qa, qb, qc, for_ab, for_ac))

# ---------------------------------------------------------------------------
# Review round 11: what a NEW epoch can decide, band by band.
# A measurement with fractional error f (calibration + noise) of a flux equal
# to the median of scenario X rejects scenario A at
#     N = |F_X - F_A| / sqrt(sigma_A^2 + (f F_X)^2),
# where sigma_A is the half-width of the 68 per cent interval of the A
# prediction (anchor error and the uncertainty of b_A included).
# The 3 GHz anchor is interpolated between the 1.5 and 6.1 GHz anchors
# (no pointed 3 GHz flux exists; the VLASS points are too shallow to anchor).
# ---------------------------------------------------------------------------
al_hi = np.log(1.014/0.37)/np.log(6.1/1.50)
F3 = 1.014*(3.0/1.50)**(-al_hi)
eF3 = F3*np.hypot(0.033/1.014, 0.02/0.37)/np.sqrt(2)
t3 = 0.5*(41.41 + 41.62)
print()
print('3 GHz anchor (interpolated, alpha(1.5-6.1 GHz) = %.2f): %.3f +/- %.3f mJy at %.2f yr'
      % (al_hi, F3, eF3, t3))
BANDS_NEW = ANCHORS + [(3.0, F3, eF3, t3, 'VLA S (interpolated anchor)')]
new_epoch = {'anchor_3GHz': [F3, eF3, t3, al_hi], 'epochs': {}}
for T_NEW, lab in [(47.75, '2027.0 (now)'), (T_OBS, 'proposed 2027 epoch'),
                   (51.0, '2030.2')]:
    print()
    print('new epoch at %.2f yr [%s]: fractional separations and N_sigma for a 3%% / 5%% flux measurement'
          % (T_NEW, lab))
    print('   %-10s %8s %8s %8s   %-22s %-22s' % ('band', 'A', 'B', 'C',
          'B vs A: sep, N(3%),N(5%)', 'C vs A: sep, N(3%),N(5%)'))
    out = []
    for nu, F0, eF0, t0, inst in BANDS_NEW:
        lr = np.log(T_NEW/t0)
        F0s = rng.normal(F0, eF0, NMC)
        FA = F0s*np.exp(bs_A*lr)
        nuc_new = 1.5*(T_NEW/41.41)**dlnnuc
        FB = np.where(nu < nuc_new, F0s*np.exp(bs_B_low*lr), FA)
        lr1, lr2 = np.log(min(t_br, T_NEW)/t0), np.log(T_NEW/max(t_br, t0))
        FC = F0s*np.exp(bs_A*np.maximum(lr1, 0))*np.exp(bs_C*np.maximum(lr2, 0))
        qa = q16_50_84(FA); sA = 0.5*(qa[2] - qa[0])
        mb, mc = np.median(FB), np.median(FC)
        res = {}
        for name, mx in [('B', mb), ('C', mc)]:
            sep = (mx - qa[1])/qa[1]
            res[name] = [sep] + [abs(mx - qa[1])/np.hypot(sA, f*mx) for f in (0.03, 0.05)]
        print('   %-10s %8.3f %8.3f %8.3f   %+5.0f%%  %4.1f %4.1f         %+5.0f%%  %4.1f %4.1f'
              % ('%.3f GHz' % nu, qa[1], mb, mc,
                 100*res['B'][0], res['B'][1], res['B'][2],
                 100*res['C'][0], res['C'][1], res['C'][2]))
        out.append({'nu_GHz': nu, 'A': qa[1], 'sigma_A': sA, 'B': mb, 'C': mc,
                    'B_vs_A': res['B'], 'C_vs_A': res['C']})
    new_epoch['epochs'][lab] = {'t_yr': T_NEW, 'bands': out}
# decline index measured against the 2020 VLA 6.1 GHz anchor alone
for f in (0.03, 0.05):
    sb = np.hypot(0.02/0.37, f)/np.log(T_OBS/41.62)
    print('   6.1 GHz two-epoch index (anchor 5.4%%, new %.0f%%): sigma_b = %.2f -> A vs C median: %.1f sigma'
          % (100*f, sb, abs(np.median(bs_C) - b_obs)/sb))

print()
print('spectral-index predictions (0.146-0.650 GHz) at %.1f yr:' % T_OBS)
lnr = np.log(0.650/0.146)
F146 = {'A': 4.60*np.exp(np.median(bs_A)*np.log(T_OBS/39.79)),
        'B': 4.60*np.exp(np.median(bs_B_low)*np.log(T_OBS/39.79))}
F650 = {'A': 1.76*np.exp(np.median(bs_A)*np.log(T_OBS/40.79)),
        'B': 1.76*np.exp(np.median(bs_B_low)*np.log(T_OBS/40.79))}
print('   A (frozen SED):        alpha_low = %.2f (unchanged)' % al)
print('   B (break rising away): alpha_low -> alpha - 0.5 = %.2f asymptotically;'
      % (al - 0.5))
print('      at %.1f yr both sub-GHz bands are uncooled, so alpha_low stays %.2f'
      % (T_OBS, al))
print('      but the 1.5/0.65 GHz ratio flattens as 1.5 GHz exits the break.')
print('   C (fossil): alpha unchanged at first (adiabatic dimming preserves p).')

print()
print('the m-informed forecast (phase 4): at m = 0.91+/-0.09 the m-floor is')
print('   -1.5 m (1+alpha) = %+.2f +/- %.15g; current b = %+.2f is below it'
      % (-1.5*m_v*(1 + al), round(1.5*(1 + al)*em, 2), b_obs))
print('   with P = 0.66. If interaction continues 7 more years unchanged, the')
print('   inverted n falls further below 5 -> scenario A becomes self-'
      'inconsistent;')
print('   the natural resolution is C, with the break epoch dating the outer')
print('   edge of the red-supergiant wind: R_edge = mean_velocity * t_br.')

output = {
    'description': 'C assumes a tangential frozen field, uniform shell s in [0,1], and the existing clipped Gaussian m prior.',
    'b_A': q16_50_84(bs_A).tolist(),
    'b_B': q16_50_84(bs_B_low).tolist(),
    'b_C': q16_50_84(bs_C).tolist(),
    'T_BR': t_br, 'T_OBS': T_OBS,
    'new_epoch': new_epoch,
    'fluxes': [{'nu_GHz': nu, 'A': qa.tolist(), 'B': qb.tolist(),
                'C': qc.tolist(), 'sigma_AB_mJy': ab, 'sigma_AC_mJy': ac}
               for nu, inst, qa, qb, qc, ab, ac in rows],
}
(Path(__file__).resolve().parents[1]/'data/proposal_results.json').write_text(
    json.dumps(output, indent=2)+'\n')
