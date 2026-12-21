"""
Symbolic + numeric verification of every claim in paper/theory.tex (phase 1).

Notation: F_nu ~ t^b nu^-alpha, alpha=(p-1)/2, q=(p+5)/4.
Emission prescription (Chevalier 1998, optically thin):
    L_nu ~ R^3 N_0 B^{(p+1)/2},  N_0 ~ eps_rel P,  B ~ (eps_B P)^{1/2},  P = rho_csm V^2.
Dynamics: R ~ t^m into rho_csm ~ r^-k  =>  P ~ t^{(2-k)m-2}
    =>  b(m,k,p) = 3m + [(2-k)m-2] q.
"""
import numpy as np
import sympy as sp

# illustrative objects: the headline census fits (data/census_results.json)
import json as _json
from pathlib import Path as _Path
_C = _json.loads((_Path(__file__).resolve().parents[1] / 'data/census_results.json').read_text())
_H = {disp: next(x for x in _C if x['name'] == nm and sub in x['label'])
      for disp, nm, sub in [('SN 1979C', 'sn1979c', 'late decline, 21.5'),
                            ('SN 1986J shell', 'sn1986j', 'BB17 fit window'),
                            ('SN 1957D', 'sn1957d', '1990-2011 (CRB94'),
                            ('SN 1970G', 'sn1970g', 'cliff only')]}

m, n, k, p, a = sp.symbols('m n k p alpha', positive=True)
q = (p + 5) / sp.Integer(4)
b_mk = 3*m + ((2 - k)*m - 2)*q
m_dw = (n - 3)/(n - k)                      # Chevalier driven wave
b_nk = b_mk.subs(m, m_dw)
floor = -sp.Rational(3, 2)*(1 + (p - 1)/2)  # -3(p+1)/4

print('='*88)
print('1. Equivalence with Fransson, Lundqvist & Chevalier 1996, Eq. (2.4)')
print('='*88)
# FLC96: F ~ nu^-alpha t^-{3+alpha - [6+alpha-(s/2)(3+alpha)](n-3)/(n-s)}, s=k, alpha=(p-1)/2
al = (p - 1)/2
b_flc = -(3 + al - (6 + al - (k/2)*(3 + al))*(n - 3)/(n - k))
print('   b(n,k,p) - b_FLC96 =', sp.simplify(b_nk - b_flc), '  (0 => identical)')

print()
print('='*88)
print('2. Monotonicity and the corner (driven wave, domain n>5, 0<=k<3)')
print('='*88)
db_dm = sp.simplify(sp.diff(b_mk, m))
print('   db/dm|_k =', db_dm, '  > 0 iff k < 2+12/(p+5); at k=3 needs p<7 (alpha<3)')
db_dk_n = sp.simplify(sp.diff(b_nk, k))
print('   db/dk|_n =', sp.factor(db_dk_n))
# claim: db/dk|_n = m/(n-k) * [3 - (p+5)(n-2)/4]
claim = m_dw/(n - k)*(3 - (p + 5)*(n - 2)/4)
print('   equals m/(n-k)*[3-(p+5)(n-2)/4]:', sp.simplify(db_dk_n - claim) == 0,
      ' -> negative for all n>2+12/(p+5) (n>5 suffices for p>=0.4)')
db_dn_k = sp.simplify(sp.diff(b_nk, n))
print('   db/dn|_k has the sign of (3-k):', sp.factor(db_dn_k))
# numerical sensitivities quoted in the paper (Section 2.2)
ref = {n: 8, k: 2, p: sp.Rational(11, 5)}
print('   at n=8, k=2, p=2.2: db/dk = %+.4f, db/dn = %+.4f, ratio %.1f'
      % (db_dk_n.subs(ref), db_dn_k.subs(ref), abs(db_dk_n.subs(ref)/db_dn_k.subs(ref))))
for nn, kk in [(8, 0), (8, sp.Rational(5, 2)), (6, 2), (12, 2), (6, 0)]:
    pt = {n: nn, k: kk, p: sp.Rational(11, 5)}
    print('   |db/dk|/|db/dn| at n=%d, k=%.1f, p=2.2: %.1f'
          % (nn, kk, abs(db_dk_n.subs(pt)/db_dn_k.subs(pt))))
print('   corner: lim_{k->3} m =', sp.limit(m_dw, k, 3), ' (independent of n)')
print('   b(m=1,k=3) - floor =', sp.simplify(b_mk.subs([(m, 1), (k, 3)]) - floor))

print()
print('='*88)
print('3. THE GENERALIZATION: closed-form margins for arbitrary dynamics')
print('='*88)
Delta = sp.simplify(b_mk - floor)
print('   Delta(m,k) = b - floor =', sp.collect(sp.expand(Delta), m))
# (a) driven wave
D_dw = sp.simplify(b_nk - floor)
print('   driven wave:      Delta =', sp.factor(D_dw))
# (b) Sedov-Taylor m = 2/(5-k)
D_sed = sp.simplify(b_mk.subs(m, 2/(5 - k)) - floor)
print('   Sedov (m=2/(5-k)): Delta =', sp.factor(D_sed),
      '  [claim: (3/2)(1+alpha)(3-k)/(5-k)]')
claim_sed = sp.Rational(3, 2)*(1 + al)*(3 - k)/(5 - k)
print('      matches claim:', sp.simplify(D_sed - claim_sed) == 0)
print('      => adiabatic bound  b >= -3(1+alpha)/(5-k):',
      sp.simplify(b_mk.subs(m, 2/(5-k)) - (-3*(1 + al)/(5 - k))) == 0)
# (c) momentum-conserving snowplow m = 1/(4-k)
D_sp = sp.simplify(b_mk.subs(m, 1/(4 - k)) - floor)
claim_sp = al*(3 - k)/(4 - k)
print('   snowplow (m=1/(4-k)): Delta =', sp.factor(D_sp),
      '  [claim: alpha(3-k)/(4-k)]  matches:', sp.simplify(D_sp - claim_sp) == 0)
# (c2) the three-step proof structure: the k-dependent envelope is essential
D_k3 = sp.simplify((b_mk - floor).subs(k, 3))
print('   at fixed m, Delta(m, k->3) = (m-1)(3-q):',
      sp.simplify(D_k3 - (m - 1)*(3 - (p + 5)/sp.Integer(4))) == 0,
      ' -- NEGATIVE for m<1, p<7: without the momentum envelope')
print('      m >= 1/(4-k) (which -> 1 as k -> 3) the floor would fail.')
print('   envelope ordering: m_Sedov - m_min = ', sp.factor(
      sp.simplify(2/(5 - k) - 1/(4 - k))),
      ' >= 0 for k <= 3;  m_dw - m_Sedov =', sp.factor(
      sp.simplify(m_dw - 2/(5 - k))), ' > 0 for n > 5, k < 3')
print('   => the floor survives even a momentum-conserving (maximally radiative)')
print('      blast; violation requires m < 1/(4-k), i.e. the shocked shell LOSES')
print('      momentum -- impossible without external forces.')
# (d) the k-limit inversion
print('   adiabatic inversion:  b <= -3(1+alpha)/(5-k)  =>  k >= 5 + 3(1+alpha)/b')
for name, bb, aa in [(n, _H[n]['b'], _H[n]['alpha']) for n in _H]:
    print('      %-15s b=%+.2f alpha=%.2f  ->  k_min = %.2f%s'
          % (name, bb, aa, 5 + 3*(1 + aa)/bb,
             '  (>3: no power-law CSM works at all)' if 5 + 3*(1+aa)/bb > 3 else ''))

print()
print('='*88)
print('4. gamma_min > 1 branch:  N_0 gains (V^2)^{p-2}  =>  b -> b + 2(p-2)(m-1)')
print('='*88)
b_g = b_mk + 2*(p - 2)*(m - 1)
D_g_sed = sp.simplify(b_g.subs(m, 2/(5 - k)) - floor)
claim_g_sed = (3 - k)/(5 - k)*(19 - 5*p)/4
print('   Sedov margin on this branch:', sp.factor(D_g_sed),
      '  [= (3-k)/(5-k)(19-5p)/4]:', sp.simplify(D_g_sed - claim_g_sed) == 0)
print('   => on adiabatic-or-faster dynamics (m >= 2/(5-k)) the floor holds for')
print('      p <= 19/5 = 3.8 (alpha <= 1.4), i.e. the whole observed range.')
D_g_sp = sp.simplify(b_g.subs(m, 1/(4 - k)) - floor)
print('   snowplow margin: ', sp.factor(D_g_sp), ' -- negative for p > 7/3, but')
print('   a small expansion index does not fix the instantaneous shock speed.')
print('   The moving-cutoff floor therefore needs an explicit dynamical restriction.')
# numeric scan on the driven-wave domain (where gamma_min>1 can actually occur)
ns = np.linspace(5.0001, 2000, 3000)[:, None]
ks = np.linspace(0, 2.99999, 3000)[None, :]
worst = 1e9
for pp in (2.0, 2.5, 3.0, 3.5, 5.0):
    mm = (ns - 3)/(ns - ks)
    d = (3*mm + ((2 - ks)*mm - 2)*(pp + 5)/4 + 2*(pp - 2)*(mm - 1)
         + 3*(pp + 1)/4)
    worst = min(worst, d.min())
print('   numeric min of margin on the DRIVEN-WAVE domain (n>5,k<3, p up to 5): %+0.5f'
      % worst)

print()
print('='*88)
print('5. Cooling: +2 margin for adiabatic dynamics; positive margin for snowplow')
print('='*88)
# nu_c ~ B^-3 t^-2, B ~ P^(1/2) => dln nu_c/dln t = 1 - (3/2)(2-k)m
# above the break: L ~ t^b nu_c^(1/2) nu^-(alpha+1/2)
dlnnuc = 1 - sp.Rational(3, 2)*(2 - k)*m
b_cool = sp.simplify(b_mk + dlnnuc/2)
# measured spectral index above the break:
al_meas = al + sp.Rational(1, 2)
floor_meas = -sp.Rational(3, 2)*(1 + al_meas)
print('   b_cool = b(m,k,p-3) - 1:',
      sp.simplify(b_cool - (b_mk.subs(p, p - 3) - 1)) == 0)
D_cool_sp = sp.simplify(b_cool.subs(m, 1/(4 - k)) - floor_meas)
print('   cooled snowplow margin vs floor(alpha_measured):', sp.factor(D_cool_sp))
D_cool_corner = sp.simplify(b_cool.subs([(m, 1), (k, 3)]) - floor_meas)
print('   cooled corner (m=1,k=3) margin vs floor(alpha_measured):', D_cool_corner)
D_cool_st = sp.factor(b_cool.subs(m, 2/(5-k)) - floor_meas)
assert sp.simplify(D_cool_st - 2 - 3*(p-2)*(3-k)/(4*(5-k))) == 0
assert sp.simplify(D_cool_sp - 2 - (p-4)*(3-k)/(2*(4-k))) == 0
print('   cooled Sedov margin:', D_cool_st)
print('   +2 is valid for adiabatic-or-faster dynamics and p>2;')
print('   the snowplow margin is positive for p>2, but below 2 when p<4.')
print('   nu_c falls only for k < 2-2/(3m); with m<=1 this implies k<4/3,')
print('   shallower than a steady wind. A rising cooling break instead flattens.')

print()
print('='*88)
print('6. Evolving microphysics: eps_B ~ t^-aB, eps_rel ~ t^-ae')
print('='*88)
print('   Delta b = -ae - aB (p+1)/4.  Required (ae, aB) to explain each violator:')
for name, dd, pp in [(n, _H[n]['delta'], 2*_H[n]['alpha'] + 1) for n in _H if n != 'SN 1979C']:
    print('      %-15s margin %+0.2f: eps_B alone ~ t^-%.2f  or  eps_rel alone ~ t^-%.2f'
          % (name, dd, -dd/((pp + 1)/4), -dd))

print()
print('='*88)
print('7. Brute-force check of the master inequality')
print('='*88)
rng = np.random.default_rng(4)
NN = 4_000_000
kk = rng.uniform(0, 3, NN)
mm = rng.uniform(1/(4 - kk), 1.0)
pp = rng.uniform(2.0, 3.5, NN)
d = 3*mm + ((2 - kk)*mm - 2)*(pp + 5)/4 + 3*(pp + 1)/4
print('   min margin over %d random (m,k,p) with m in [1/(4-k),1], k<3: %+0.6f'
      % (NN, d.min()))
print('   (attained near k->3, where the margin -> 0)')

print()
print('='*88)
print('8. PHASE 4: what a measured expansion index m adds')
print('='*88)
# (a) with m measured, the master formula has ONE unknown: k is an exact
#     measurement, no dynamical model at all (only R ~ t^m power-law dynamics).
k_exact = sp.solve(sp.Eq(sp.Symbol('b'), b_mk), k)[0]
bsym = sp.Symbol('b')
print('   (a) exact inversion:  k =', sp.simplify(k_exact))
k_of_code = (3*m - bsym + (2*m - 2)*q)/(m*q)   # decay_index.py k_of
print('       matches code k_of(b,m,p):', sp.simplify(k_exact - k_of_code) == 0)
print('       and n = (3-mk)/(1-m) from m=(n-3)/(n-k):',
      sp.simplify(sp.solve(sp.Eq(m, m_dw), n)[0] - (3 - m*k)/(1 - m)) == 0)
# (b) at fixed m, b is strictly decreasing in k
print('   (b) db/dk|_m = -mq < 0:', sp.simplify(sp.diff(b_mk, k) + m*q) == 0,
      ' -> a floor at measured m needs an upper limit on k')
# (c) driven wave at fixed m: k = n-(n-3)/m is decreasing in n (m<1), so n>5
#     caps k at 5-2/m, which is exactly the Sedov relation m=2/(5-k)
k_of_n = n - (n - 3)/m
print('   (c) driven wave: dk/dn|_m = 1-1/m < 0 (m<1); sup k = k(n->5) =',
      sp.simplify(k_of_n.subs(n, 5)), ' [= Sedov m=2/(5-k) inverted]')
b_floor_dw = sp.simplify(b_mk.subs(k, 5 - 2/m))
claim_dw_m = -sp.Rational(3, 2)*m*(1 + al)
print('       m-informed DRIVEN-WAVE floor: b >= ', sp.factor(b_floor_dw),
      ' = -(3/2) m (1+alpha):', sp.simplify(b_floor_dw - claim_dw_m) == 0)
# (d) momentum conservation at fixed m: m >= 1/(4-k)  <=>  k <= 4-1/m
b_floor_mom = sp.simplify(b_mk.subs(k, 4 - 1/m))
claim_mom = 3*m - (2*m + 1)*q
print('   (d) m-informed MOMENTUM floor:    b >= ', sp.factor(b_floor_mom),
      ' = 3m-(2m+1)q:', sp.simplify(b_floor_mom - claim_mom) == 0)
# (e) both reduce to the universal floor at m=1; ordering and gap
print('   (e) at m=1 both equal -3(1+alpha)/2:',
      sp.simplify(b_floor_dw.subs(m, 1) - floor) == 0,
      sp.simplify(b_floor_mom.subs(m, 1) - floor) == 0)
gap = sp.simplify(b_floor_dw - b_floor_mom)
print('       driven-wave floor - momentum floor = q(1-m):',
      sp.simplify(gap - q*(1 - m)) == 0, ' (>0: driven-wave floor is TIGHTER)')
# (f) since m <= 1, is the m-informed floor above the universal one?
d_dw = sp.simplify(claim_dw_m - floor)     # (3/2)(1+alpha)(1-m) > 0
d_mom = sp.simplify(claim_mom - floor)     # (3-2q)(m-1) = (1-m)(2q-3) > 0 for p>1
print('   (f) dw floor - universal floor = (3/2)(1+alpha)(1-m):',
      sp.simplify(d_dw - sp.Rational(3, 2)*(1 + al)*(1 - m)) == 0)
print('       mom floor - universal floor = (1-m)(2q-3) = (1-m)(p-1)/2:',
      sp.simplify(d_mom - (1 - m)*(p - 1)/2) == 0,
      ' -> ANY measured deceleration m<1 RAISES both floors')
# (g) numeric sanity: brute-force min over the driven-wave family at fixed m
print('   (g) numeric check of (c): for m=0.8, p=2.4, min b over n>5 with')
nn = np.linspace(5.0001, 5000, 400000)
mfix, pfix = 0.8, 2.4
kk8 = nn - (nn - 3)/mfix
ok = kk8 < 3
bb8 = 3*mfix + ((2 - kk8)*mfix - 2)*(pfix + 5)/4
print('       k=n-(n-3)/m: numeric inf = %+0.5f ; -(3/2)m(1+alpha) = %+0.5f'
      % (bb8[ok].min(), -1.5*mfix*(1 + (pfix - 1)/2)))

print()
print('='*88)
print('9. PHASE 7: the regime map on the (alpha, b) plane')
print('='*88)
# each dynamical family is b(k,p) with its own m(k); sweeping k in [0,3)
# gives a closed-form band at every alpha.
b_sed = b_mk.subs(m, 2/(5 - k))
b_sp8 = b_mk.subs(m, 1/(4 - k))
b_free = b_mk.subs(m, 1)
# (a) the Sedov LINE is exact and one-parameter: b = -3(1+alpha)/(5-k)
print('   (a) Sedov exactly: b = -3(1+alpha)/(5-k):',
      sp.simplify(b_sed + 3*(1 + al)/(5 - k)) == 0)
print('       => under Sedov dynamics, (b,alpha) MEASURES k: k = 5+3(1+alpha)/b')
# (b) band edges at k=0 (all bands close at the common floor as k->3)
print('   (b) k=0 ceilings (bands run from the ceiling down to the floor at k->3):')
print('       Sedov ceiling    b = -(3/5)(1+alpha):',
      sp.simplify(b_sed.subs(k, 0) + sp.Rational(3, 5)*(1 + al)) == 0)
print('       snowplow ceiling b = -3/2 - (3/4)alpha:',
      sp.simplify(b_sp8.subs(k, 0) + sp.Rational(3, 2) + sp.Rational(3, 4)*al) == 0)
print('       coasting (m=1):  b = 3 - k(p+5)/4, ceiling b = 3 at k=0:',
      sp.simplify(b_free - (3 - k*q)) == 0)
print('       floors: all three -> -3(1+alpha)/2 as k->3:',
      [sp.simplify(x.subs(k, 3) - floor) == 0 for x in (b_sed, b_sp8, b_free)])
# (c) ordering at fixed (k, p): snowplow < Sedov < driven wave < coasting
d1 = sp.simplify(b_sed - b_sp8)     # >0 on k<3
d2 = sp.simplify(b_nk - b_sed)      # >0 on n>5, k<3
d3 = sp.simplify(b_free - b_nk)     # >0 on n>5, k<3
print('   (c) ordering b_sp < b_Sedov < b_dw < b_coast:')
print('       b_S - b_sp   =', sp.factor(d1), ' > 0 for k<3, p>1')
print('       b_dw - b_S   =', sp.factor(d2), ' > 0 for n>5, k<3')
print('       b_coast-b_dw =', sp.factor(d3), ' > 0 for n>5 (any k), p>1/... :')
kkv = np.linspace(0, 2.999, 400)
nnv = np.linspace(5.001, 500, 400)[:, None]
for pv in (2.0, 2.5, 3.0):
    mmv = (nnv - 3)/(nnv - kkv)
    f = lambda mv: 3*mv + ((2 - kkv)*mv - 2)*(pv + 5)/4
    print('       p=%.1f: numeric min of (b_S-b_sp, b_dw-b_S, b_coast-b_dw) ='
          ' (%+.4f, %+.4f, %+.4f)'
          % (pv,
             (f(2/(5 - kkv)) - f(1/(4 - kkv))).min(),
             (f(mmv) - f(2/(5 - kkv))).min(),
             (f(1.0) - f(mmv)).min()))
# (d) the three exclusion regions given measured (b, alpha), k in [0,3):
print('   (d) exclusion regions at measured (b, alpha):')
print('       b > -(3/5)(1+alpha)        : super-Sedov dynamics REQUIRED')
print('         (driven wave or coasting -- fresh energy input);')
print('       -(3/2)(1+a) <= b <= -(3/5)(1+a): any regime, k pinned per regime;')
print('       b < -(3/2)(1+alpha)        : NO shock in a k<3 power law at all.')
# (e) per-regime inversions
print('   (e) per-regime k(b, alpha):')
print('       Sedov:    k = 5 + 3(1+alpha)/b:',
      sp.simplify(sp.solve(sp.Eq(sp.Symbol('b'), b_sed), k)[0]
                  - (5 + 3*(1 + al)/sp.Symbol('b'))) == 0)
k_sp_sol = sp.solve(sp.Eq(sp.Symbol('b'), b_sp8), k)[0]
print('       snowplow: k =', sp.simplify(k_sp_sol))
print('       coasting: k = 4(3-b)/(p+5):',
      sp.simplify(sp.solve(sp.Eq(sp.Symbol('b'), b_free), k)[0]
                  - 4*(3 - sp.Symbol('b'))/(p + 5)) == 0)
# (e2) the last stripe (snowplow ceiling -> floor): ordered k-inversions,
#      all reaching 3 at the floor; k_sp = 0 at the snowplow ceiling
bb = sp.Symbol('b')
k_sp_inv = 2*(8*bb + 3*p + 9)/(4*bb + p + 5)
k_S_inv = 5 + 3*(1 + al)/bb
k_co_inv = 4*(3 - bb)/(p + 5)
b_floor_sym = -3*(p + 1)/sp.Integer(4)
b_spceil = -sp.Rational(3, 2) - sp.Rational(3, 4)*al
print('   (e2) the last stripe: at b = floor, all inversions give k = 3:',
      [sp.simplify(kk.subs(bb, b_floor_sym) - 3) == 0
       for kk in (k_sp_inv, k_S_inv, k_co_inv)])
print('        at b = snowplow ceiling, k_sp = 0:',
      sp.simplify(k_sp_inv.subs(bb, b_spceil)) == 0)
worst_ord = 1e9
for pv in (2.0, 2.5, 3.0):
    av = (pv - 1)/2
    bs9 = np.linspace(-1.5*(1 + av) + 1e-4, -1.5 - 0.75*av - 1e-4, 2000)
    ksp = 2*(8*bs9 + 3*pv + 9)/(4*bs9 + pv + 5)
    kS = 5 + 3*(1 + av)/bs9
    kco = 4*(3 - bs9)/(pv + 5)
    worst_ord = min(worst_ord, (kS - ksp).min(), (kco - kS).min(),
                    (3 - kco).min())
    print('        p=%.1f: strip k ranges  sp [%.2f, %.2f]  Sedov [%.2f, %.2f]'
          '  coast [%.2f, %.2f]'
          % (pv, ksp.min(), ksp.max(), kS.min(), kS.max(),
             kco.min(), kco.max()))
print('        numeric min of (k_S-k_sp, k_co-k_S, 3-k_co) over the strip:'
      ' %+0.5f  (>0: ordering k_sp <= k_Sedov <= k_coast <= 3 holds)'
      % worst_ord)
# (e3) GRB radio calorimetry = the Sedov k=0 corner of the master formula:
#      gamma_min = 1 branch  -> deep-Newtonian slope (Sironi & Giannios 2013)
#      gamma_min > 1 branch  -> Sedov-phase slope (Frail, Waxman & Kulkarni 2000)
b_DN0 = sp.simplify(b_mk.subs([(m, sp.Rational(2, 5)), (k, 0)]))
b_ST0 = sp.simplify(b_DN0 + 2*(p - 2)*(sp.Rational(2, 5) - 1))
print('   (e3) Sedov k=0, gamma_min=1:  b =', b_DN0, ' = -3(p+1)/10 (SG13):',
      sp.simplify(b_DN0 + 3*(p + 1)/10) == 0)
print('        Sedov k=0, gamma_min>1:  b =', b_ST0, ' = (21-15p)/10 (FWK00):',
      sp.simplify(b_ST0 - (21 - 15*p)/10) == 0)
print('        -> the deep-Newtonian transition of GRB afterglows is the')
print('           crossing between the two branches of the master formula;')
print('           at p=2.2: b = %+.2f -> %+.2f, floor -1.5(1+alpha) = %+.2f'
      % (float(b_ST0.subs(p, 2.2)), float(b_DN0.subs(p, 2.2)), -1.5*1.6))
# kilonova afterglow forecast: k=0 exactly, slow shock (gamma_min=1), so the
# post-injection decline must sit ON b = -3(1+alpha)/5, approached from above
print('        kilonova afterglow (k=0, deep-Newtonian): b = -3(1+alpha)/5 =')
print('           -3(p+1)/10 exactly; energy injection only flattens.')
# (f) Consistent shell geometry: ell ~ R^s, gamma ~ R^(-(2+s)/3).
shell_s = sp.Symbol('s', nonnegative=True)
b_tangent = -m*((p-1)*(2+shell_s)/3 + (1+shell_s)*(p+1)/2)
b_radial = -m*((p-1)*(2+shell_s)/3 + (p+1))
print('   (f) homologous lower edge -2mp:',
      sp.simplify(b_tangent.subs(shell_s, 1) + 2*m*p) == 0,
      sp.simplify(b_radial.subs(shell_s, 1) + 2*m*p) == 0)
print('       fixed-thickness tangential upper edge -m(7p-1)/6:',
      sp.simplify(b_tangent.subs(shell_s, 0) + m*(7*p-1)/6) == 0)
print('       fixed-thickness radial upper edge -m(5p+1)/3:',
      sp.simplify(b_radial.subs(shell_s, 0) + m*(5*p+1)/3) == 0)
print('       band top at m=1 minus interaction floor:',
      sp.factor(b_tangent.subs({shell_s: 0, m: 1}) + 3*(p+1)/4),
      '; the full band lies below the floor only for p>11/5 (alpha>0.6).')


# ---------------------------------------------------------------------------
# Third referee round: domain of the regime ordering (Appendix A4).
# b = 3m + [(2-k)m - 2](p+5)/4, so db/dm = 3 + (2-k)(p+5)/4. The ordering
# b_sp < b_ST < b_dw < b_cvl follows the ordering of m and holds only where
# db/dm > 0, i.e. (k-2)(p+5) < 12; for k < 3 this is guaranteed by p < 7.
# ---------------------------------------------------------------------------
_m, _k, _p, _n = sp.symbols('m k p n', real=True)
_b = 3*_m + ((2 - _k)*_m - 2)*(_p + 5)/4
_dbdm = sp.simplify(sp.diff(_b, _m))
assert sp.simplify(_dbdm - (3 + (2 - _k)*(_p + 5)/4)) == 0
assert sp.simplify((_dbdm.subs(_k, 3)) - (7 - _p)/4) == 0       # sign changes at p = 7 as k -> 3
_ms = dict(sp=1/(4 - _k), ST=2/(5 - _k), dw=(_n - 3)/(_n - _k), cvl=sp.Integer(1))
_ex = {_p: 9, _k: sp.Rational(29, 10), _n: 8}
_vals = [float(_b.subs(_m, _ms[key]).subs(_ex)) for key in ('sp', 'ST', 'dw', 'cvl')]
assert _vals == sorted(_vals, reverse=True)                      # ordering reversed
_ex2 = {_p: sp.Rational(5, 2), _k: sp.Rational(29, 10), _n: 8}
_vals2 = [float(_b.subs(_m, _ms[key]).subs(_ex2)) for key in ('sp', 'ST', 'dw', 'cvl')]
assert _vals2 == sorted(_vals2)
print()
print('Regime ordering: db/dm =', _dbdm, '; > 0 iff (k-2)(p+5) < 12 (for k < 3: p < 7 suffices)')
print('   p=9, k=2.9, n=8: db/dm = %.2f; b_sp, b_ST, b_dw, b_cvl = %s (ordering reversed)' % (
    float(_dbdm.subs(_ex)), ', '.join('%.5f' % v for v in _vals)))
