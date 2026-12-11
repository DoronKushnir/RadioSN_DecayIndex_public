"""
SN 1979C: what the late data say, and what a new epoch can decide.

Rebuilt in the referee round (2026-12). The earlier version contained a sign
error: it made bands below a rising cooling break fade SHALLOWER. Equation (5)
of the paper gives, at a fixed observing frequency,

    b_cooled = b_uncooled + (1/2) eta_c,      eta_c = dln nu_c / dln t,

so if the >= 1.5 GHz bands are cooled and the break rises (eta_c > 0), the
bands below it are uncooled and fade STEEPER, b_uncooled = b_cooled - eta_c/2.

Everything here is computed from the archive and from the fits of the other
scripts; no number is typed in:
  data/sn1979c.csv            late photometry (21.5-42 yr), anchors by obs_id
  data/census_results.json    headline late fit (>= 1.2 GHz): b, alpha, covariance
  data/vlbi_results.json      m prior and the inverted k for the late window

Models fitted to the late photometry (0.146-8.5 GHz, log space, covariance
scaled by max(1, chi2/dof) as everywhere else):
  A   one power law in time and frequency (achromatic decline, frozen SED)
  S   A plus spectral steepening, alpha(t) = alpha_0 + a_1 ln(t/T0); then
      dlnF/dlnt = b_0 - a_1 ln(nu/NU0) depends on frequency
  K   A with a sharp cooling break (Delta alpha = 1/2) at
      nu_c = nu_c0 (t/T0)^eta_c: eta_c profiled, and eta_c fixed to the value
      the interaction solution requires (eq. 10 with the inverted k and m)

Forecasts for a new epoch are made per band from the latest measurement in
that band (same instrument, so calibration and host systematics largely cancel
in the ratio), with the logarithmic slope of each scenario:
  A   b_A for all bands (headline fit)
  S   b_0 - a_1 ln(nu/NU0) (continued spectral steepening; an extrapolation
      in frequency below 1.2 GHz, where only one epoch exists)
  C   A until T_BR, then the illustrative adiabatic shell model of
      fossil_model.py (tangential field, uniform s in [0,1], m prior)
  B   the corrected cooling reading: bands above the rising break keep b_A,
      bands below fade at b_A - eta_c/2; a band switches when the break
      passes it. Reported for completeness; it is not self-consistent (k was
      inferred assuming uncooled emission) and the data do not ask for it.
"""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares

from bound_test import read_table, select
from fossil_model import slope
from vlbi_test import truncated_normal

ROOT = Path(__file__).resolve().parents[1]
rng = np.random.default_rng(3)
NMC = 100_000
T0, NU0 = 41.0, 1.5            # pivots of the fits (yr, GHz)
T_BR = 43.0                    # assumed onset of fossil fading in scenario C
T_OBS = 48.2                   # mid-2027
EPOCHS = [(47.75, '2027.0'), (T_OBS, '2027.5'), (51.0, '2030.2')]
ANCHOR_IDS = {                 # latest measurement in each band
    0.146: 'sn1979c-187', 0.65: 'sn1979c-189', 1.26: 'sn1979c-190',
    1.5: 'sn1979c-193', 6.1: 'sn1979c-194'}


def q16_50_84(x):
    return np.percentile(x, [16, 50, 84])


# ---------------------------------------------------------------- inputs
census = {(r['name'], r['label']): r for r in
          json.loads((ROOT / 'data/census_results.json').read_text())}
head = census[('sn1979c', 'late decline, 21.5-42 yr, >=1.2 GHz')]
vlbi = {r['disp']: r for r in json.loads((ROOT / 'data/vlbi_results.json').read_text())}
vl = vlbi['SN 1979C (late)']

allrows = read_table('sn1979c')
late = select(allrows, t_min=21.5, t_max=42.0, nu_min=0.1)
byid = {r['id']: r for r in allrows}
ANCHORS = [(nu, byid[i]['f'], byid[i]['e'], byid[i]['t']) for nu, i in ANCHOR_IDS.items()]

t = np.array([r['t'] for r in late]); nu = np.array([r['nu'] for r in late])
f = np.array([r['f'] for r in late]); e = np.array([r['e'] for r in late])
y, w = np.log(f), f / e
lt, ln = np.log(t / T0), np.log(nu / NU0)


def fit(model, p0):
    sol = least_squares(lambda p: (model(p) - y) * w, p0, x_scale='jac')
    chi2 = float(np.sum(sol.fun ** 2)); dof = len(y) - len(p0)
    # pinv: the break position is unconstrained when it lies outside the data
    V = np.linalg.pinv(sol.jac.T @ sol.jac) * max(1.0, chi2 / dof)
    return sol.x, V, chi2, dof


def model_A(p):
    return p[0] + p[1] * lt - p[2] * ln


def model_S(p):
    return p[0] + p[1] * lt - (p[2] + p[3] * lt) * ln


def model_K(p, eta):
    x = ln - (p[3] + eta * lt)               # ln(nu / nu_c(t))
    return p[0] + p[1] * lt - p[2] * ln - 0.5 * np.maximum(x, 0.0)


print('=' * 92)
print('SN 1979C, late photometry: %d fluxes, %.1f-%.1f yr, %.3f-%.1f GHz'
      % (len(late), t.min(), t.max(), nu.min(), nu.max()))
print('=' * 92)
pA, VA, chiA, dofA = fit(model_A, [0, -2.3, 0.6])
pS, VS, chiS, dofS = fit(model_S, [0, -2.3, 0.6, 0.0])
print('A  single power law        : b = %+.2f +/- %.2f, alpha = %.2f +/- %.2f, chi2/dof = %.1f/%d'
      % (pA[1], np.sqrt(VA[1, 1]), pA[2], np.sqrt(VA[2, 2]), chiA, dofA))
print('S  + spectral steepening   : b_0 = %+.2f +/- %.2f, alpha_0 = %.2f +/- %.2f, a_1 = %+.2f +/- %.2f,'
      ' chi2/dof = %.1f/%d' % (pS[1], np.sqrt(VS[1, 1]), pS[2], np.sqrt(VS[2, 2]),
                               pS[3], np.sqrt(VS[3, 3]), chiS, dofS))
print('   (pivots %.0f yr, %.1f GHz; chi2 falls by %.1f for one parameter; both fits remain'
      ' formally poor)' % (T0, NU0, chiA - chiS))
print('   per-band decline under S: ' + ', '.join(
    '%.3g GHz: %+.2f' % (x, pS[1] - pS[3] * np.log(x / NU0)) for x in (0.146, 0.65, 1.5, 3.0, 6.1)))

# cooling break: eta_c required by the interaction solution, and profile over eta_c
ms = truncated_normal(vl['m'], vl['em'], 0.0, 1.0, NMC)
ks = rng.normal(vl['k'], 0.5 * (vl['k_lo'] + vl['k_hi']), NMC)
eta_int = 1 - 1.5 * (2 - ks) * ms
eta_q = q16_50_84(eta_int)


def best_K(eta):
    return min((fit(lambda p: model_K(p, eta), [0, -2.3, 0.6, np.log(n0 / NU0)])
                for n0 in (0.3, 0.6, 1.0, 1.5, 3.0, 6.0, 12.0)), key=lambda r: r[2])


pK, VK, chiK, dofK = best_K(eta_q[1])
profile = {eta: best_K(eta)[2] for eta in (-5, -4, -3, -2, -1, 0, 1, 2, 3)}
print('K  cooling break, eta_c fixed to the interaction value %+.2f (+%.2f/-%.2f):'
      % (eta_q[1], eta_q[2] - eta_q[1], eta_q[1] - eta_q[0]))
print('   chi2/dof = %.1f/%d (decrease %.1f relative to A): a rising break is not required'
      % (chiK, dofK, chiA - chiK))
print('   profile over eta_c (chi2): ' + ', '.join('%+d: %.1f' % kv for kv in profile.items()))
print('   -> only a FALLING break (eta_c < 0) lowers chi2; the interaction solution needs'
      ' k < 2 - 2/(3m) = %.2f for that, against the inverted k = %.2f'
      % (2 - 2 / (3 * vl['m']), vl['k']))

# ---------------------------------------------------------------- scenario slopes
cov = [[head['eb'] ** 2, head['rho'] * head['eb'] * head['ea']],
       [head['rho'] * head['eb'] * head['ea'], head['ea'] ** 2]]
bs_A, als = rng.multivariate_normal([head['b'], head['alpha']], cov, NMC).T
ps = 2 * np.clip(als, 0.05, None) + 1
bs_C = slope(ps, rng.uniform(0, 1, NMC), ms, field='tangential')
S_draw = rng.multivariate_normal(pS, VS, NMC)
bs_B_low = bs_A - 0.5 * eta_int               # corrected sign


def b_S(x):
    return S_draw[:, 1] - S_draw[:, 3] * np.log(x / NU0)


print()
print('scenario decline indices (median, 68 per cent):')
for lab, arr in [('A  continued decline, all bands', bs_A),
                 ('C  shell model after %.0f yr' % T_BR, bs_C),
                 ('B  uncooled bands below a rising break', bs_B_low)]:
    lo, md, hi = q16_50_84(arr)
    print('   %-42s b = %+.2f (+%.2f/-%.2f)' % (lab, md, hi - md, md - lo))
print('   cooling reading with the sign of eq. (5): b_uncooled = b_cooled - eta_c/2 = %+.2f'
      % (head['b'] - 0.5 * eta_q[1]))
print('   with alpha = %.2f read as cooled, p = 2 alpha = %.2f < 2: outside the p > 2'
      ' normalization of the bound' % (head['alpha'], 2 * head['alpha']))

# 3 GHz anchor, interpolated between the 1.5 and 6.1 GHz anchors
a15, a61 = [a for a in ANCHORS if a[0] == 1.5][0], [a for a in ANCHORS if a[0] == 6.1][0]
al_hi = np.log(a15[1] / a61[1]) / np.log(a61[0] / a15[0])
F3 = a15[1] * (3.0 / a15[0]) ** (-al_hi)
eF3 = F3 * np.hypot(a15[2] / a15[1], a61[2] / a61[1]) / np.sqrt(2)
t3 = 0.5 * (a15[3] + a61[3])
BANDS = ANCHORS[:4] + [(3.0, F3, eF3, t3)] + ANCHORS[4:]
print()
print('3 GHz anchor (interpolated, alpha(1.5-6.1 GHz) = %.2f): %.3f +/- %.3f mJy at %.2f yr'
      % (al_hi, F3, eF3, t3))


def tracks(x, F0, eF0, t0, T):
    """Monte-Carlo fluxes at age T for one band under A, S, C, B."""
    F0s = rng.normal(F0, eF0, NMC)
    lr = np.log(T / t0)
    FA = F0s * np.exp(bs_A * lr)
    FS = F0s * np.exp(b_S(x) * lr)
    lr1, lr2 = np.log(min(T_BR, T) / t0), np.log(T / max(T_BR, t0))
    FC = F0s * np.exp(bs_A * max(lr1, 0)) * np.exp(bs_C * max(lr2, 0))
    # B: break at 1.5 GHz at the e-MERLIN anchor epoch, rising as t^eta_int;
    # the band is cooled (slope b_A) until the break passes it at t_x.
    t_x = np.clip(a15[3] * (x / a15[0]) ** (1 / np.clip(eta_int, 0.2, None)), t0, None)
    t_x = np.where(x <= a15[0], t0, t_x)
    FB = F0s * np.exp(bs_A * np.log(np.minimum(t_x, T) / t0)) \
             * np.exp(bs_B_low * np.log(np.maximum(T / t_x, 1.0)))
    return FA, FS, FC, FB


print()
print('predicted fluxes at %.1f yr (mJy; median):' % T_OBS)
print('   %-10s %-18s %7s %7s %7s %7s' % ('band', 'anchor', 'A', 'S', 'C', 'B'))
fluxes = []
for x, F0, eF0, t0 in BANDS:
    FA, FS, FC, FB = tracks(x, F0, eF0, t0, T_OBS)
    q = {k: q16_50_84(v).tolist() for k, v in zip('ASCB', (FA, FS, FC, FB))}
    print('   %-10s %5.3f at %5.2f yr %7.3f %7.3f %7.3f %7.3f'
          % ('%.3g GHz' % x, F0, t0, q['A'][1], q['S'][1], q['C'][1], q['B'][1]))
    fluxes.append(dict(nu_GHz=x, anchor=[F0, eF0, t0], **q))

# ---------------------------------------------------------------- discrimination
# A flux measured with fractional error fr, equal to the median of scenario X,
# differs from the prediction of A by
#     N = |F_X - F_A| / sqrt(sigma_A^2 + (fr F_X)^2),
# sigma_A = half-width of the 68 per cent interval of the A prediction (anchor
# error and the uncertainty of b_A). This is the separation of the MEDIANS; the
# S and C predictions have their own widths, so it is an upper estimate of the
# achievable discrimination.
new_epoch = {'anchor_3GHz': [F3, eF3, t3, al_hi], 'epochs': {}}
for T, lab in EPOCHS:
    print()
    print('new epoch at %.2f yr [%s]: separation from A and N_sigma for a 3%% / 5%% flux measurement'
          % (T, lab))
    print('   %-10s %7s  %-24s %-24s %-24s' % ('band', 'A', 'S: sep, N(3%), N(5%)',
                                              'C: sep, N(3%), N(5%)', 'B: sep, N(3%), N(5%)'))
    out = []
    for x, F0, eF0, t0 in BANDS:
        FA, FS, FC, FB = tracks(x, F0, eF0, t0, T)
        qa = q16_50_84(FA); sA = 0.5 * (qa[2] - qa[0])
        res = {}
        for key, arr in (('S', FS), ('C', FC), ('B', FB)):
            mx = np.median(arr)
            res[key] = [(mx - qa[1]) / qa[1]] + [abs(mx - qa[1]) / np.hypot(sA, fr * mx)
                                                 for fr in (0.03, 0.05)]
        print('   %-10s %7.3f  ' % ('%.3g GHz' % x, qa[1]) + '  '.join(
            '%+5.0f%%  %4.1f %4.1f        ' % (100 * res[k][0], res[k][1], res[k][2]) for k in 'SCB'))
        out.append({'nu_GHz': x, 'A': qa[1], 'sigma_A': sA,
                    'S_vs_A': res['S'], 'C_vs_A': res['C'], 'B_vs_A': res['B']})
    new_epoch['epochs'][lab] = {'t_yr': T, 'bands': out}

# chromatic test: difference of the decline indices of two bands measured between
# the anchors and a new epoch (band-to-band, so b_A cancels)
print()
print('chromatic test at %.1f yr: b(0.65 GHz) - b(6.1 GHz), each band against its own anchor' % T_OBS)
a065 = [a for a in ANCHORS if a[0] == 0.65][0]
dS = q16_50_84(b_S(0.65) - b_S(6.1))
chrom = {}
for fr in (0.03, 0.05):
    sig = np.hypot(np.hypot(a065[2] / a065[1], fr) / np.log(T_OBS / a065[3]),
                   np.hypot(a61[2] / a61[1], fr) / np.log(T_OBS / a61[3]))
    chrom['%g' % fr] = [sig, dS[1] / sig]
    print('   new fluxes to %.0f%%: sigma(delta b) = %.2f; A predicts 0, S predicts %+.2f (+%.2f/-%.2f)'
          ' -> %.1f sigma' % (100 * fr, sig, dS[1], dS[2] - dS[1], dS[1] - dS[0], dS[1] / sig))
two_epoch = {}
for fr in (0.03, 0.05):
    sb = np.hypot(a61[2] / a61[1], fr) / np.log(T_OBS / a61[3])
    two_epoch['%g' % fr] = [sb, abs(np.median(bs_C) - head['b']) / sb]
    print('   6.1 GHz two-epoch index (new flux to %.0f%%): sigma_b = %.2f -> A vs C median: %.1f sigma'
          % (100 * fr, sb, abs(np.median(bs_C) - head['b']) / sb))

output = {
    'description': ('A: headline late fit. S: continued spectral steepening. C: tangential '
                    'frozen field, uniform shell s in [0,1], truncated Gaussian m prior, '
                    'after T_BR. B: corrected rising-cooling-break reading.'),
    'n_late': len(late),
    'fit_A': dict(b=pA[1], eb=np.sqrt(VA[1, 1]), alpha=pA[2], ea=np.sqrt(VA[2, 2]),
                  chi2=chiA, dof=dofA),
    'fit_S': dict(b0=pS[1], eb0=np.sqrt(VS[1, 1]), alpha0=pS[2], ea0=np.sqrt(VS[2, 2]),
                  a1=pS[3], ea1=np.sqrt(VS[3, 3]), chi2=chiS, dof=dofS, T0=T0, NU0=NU0),
    'fit_K': dict(eta_interaction=eta_q.tolist(), chi2=chiK, dof=dofK,
                  profile={str(k): v for k, v in profile.items()},
                  k_max_falling=2 - 2 / (3 * vl['m'])),
    'b_A': q16_50_84(bs_A).tolist(), 'b_C': q16_50_84(bs_C).tolist(),
    'b_B_low': q16_50_84(bs_B_low).tolist(),
    'b_S': {'%g' % x: q16_50_84(b_S(x)).tolist() for x in (0.146, 0.65, 1.26, 1.5, 3.0, 6.1)},
    'T_BR': T_BR, 'T_OBS': T_OBS, 'fluxes': fluxes, 'new_epoch': new_epoch,
    'chromatic': chrom, 'two_epoch_6GHz': two_epoch,
}
(ROOT / 'data/proposal_results.json').write_text(json.dumps(output, indent=2, default=float) + '\n')
