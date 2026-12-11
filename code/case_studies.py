"""
Phase 5: quantitative case studies of the three violators.

Fossil fading uses the shell-geometry prescription in fossil_model.py:
P_rel ~ V^(-4/3), gamma ~ V^(-1/3), ell ~ R^s, 0<=s<=1.
The m=1 band spans [-2p, -(7p-1)/6], with the upper edge corresponding
to a fixed-thickness shell with a tangential frozen field.

Over-determined driven-wave inversion (theory.tex / note.tex Sec. 4):
    k = [3m - b + (2m-2) q] / (m q),   n = (3 - m k)/(1 - m),   q = (p+5)/4.
"""
import json
from pathlib import Path

import numpy as np

from fossil_model import band

# headline fits (bound_test.py); nothing below is typed in by hand
_C = json.loads((Path(__file__).resolve().parents[1] / 'data/census_results.json').read_text())


def census(name, sub):
    (r,) = [x for x in _C if x['name'] == name and sub in x['label']]
    return r


J86, D57, G70 = (census('sn1986j', 'BB17 fit window'), census('sn1957d', '1990-2011 (CRB94'),
                 census('sn1970g', 'cliff only'))

def fossil_band(alpha, m=1.0):
    lower, upper = band(alpha, m)
    return upper, lower

def k_of(b, m, p):  return (3*m - b + (2*m - 2)*(p + 5)/4.)/(m*(p + 5)/4.)
def n_of(m, k):     return (3 - m*k)/(1 - m)
def kmin(b, alpha): return 5 + 3*(1 + alpha)/b
def floor(alpha):   return -1.5*(1 + alpha)

print('='*88)
print('SN 1986J shell  --  refit b = %.2f +/- %.2f, alpha = %.2f +/- %.2f (14-29 yr)'
      % (J86['b'], J86['eb'], J86['alpha'], J86['ea']))
print('='*88)
b, al = J86['b'], J86['alpha']
m_vlbi, dm = 0.69, 0.03            # Bietenholz+2010, 1988-2008
p = 2*al + 1
print('  floor = %+0.2f -> violated by %.2f;  k_min (adiabatic) = %.2f'
      % (floor(al), floor(al) - b, kmin(b, al)))
print('  over-determined inversion with VLBI m = %.2f +/- %.2f:' % (m_vlbi, dm))
for mm in (m_vlbi - dm, m_vlbi, m_vlbi + dm):
    kk = k_of(b, mm, p)
    print('     m = %.2f -> k = %.2f, n = %+.2f  %s'
          % (mm, kk, n_of(mm, kk),
             '<- k>3 with strong deceleration: internally inconsistent'
             if kk > 3 else ''))
print('  fossil band (alpha=%.2f -> p=%.2f):' % (al, p))
for mm, lab in [(1.0, 'coasting m=1'), (m_vlbi, 'VLBI m=0.69')]:
    b1, b2 = fossil_band(al, mm)
    inside = b2 <= b <= b1
    print('     %-14s b in [%+0.2f, %+0.2f]  measured %+0.2f -> %s'
          % (lab, b1, b2, b, 'INSIDE' if inside else 'outside'))
# Radial-thickness exponent needed at the measured m for a tangential field.
lower_m = band(al, m_vlbi)[0]
# uncertainty of (b - lower edge at the measured m): b, alpha (correlated) and m
_db = np.array([1.0, 4*m_vlbi])          # d(b + 2 m (2 alpha + 1)) / d(b, alpha)
_cov = np.array([[J86['eb']**2, J86['rho']*J86['eb']*J86['ea']],
                 [J86['rho']*J86['eb']*J86['ea'], J86['ea']**2]])
_sig = np.sqrt(_db @ _cov @ _db + (2*p*dm)**2)
print('  steepest shell decline at the measured m: -2 p m = %.2f; measured b is %.2f +/- %.2f'
      ' below it (%.1f sigma)' % (lower_m, lower_m - b, _sig, (lower_m - b)/_sig))
s_needed = (-6*b/m_vlbi - (7*p-1))/(5*p+1)
# Component model of Bietenholz & Bartel (2017, Paper IV, ApJ 851, 7): shell
# b = -3.92 +/- 0.07, alpha = 0.63 +/- 0.03 (data after 14 yr); see
# literature/referee_checks_2026-12-10.md
b4, eb4, al4, ea4 = -3.92, 0.07, 0.63, 0.03
d4 = b4 + 1.5*(1 + al4)
print('  BB17 Paper IV shell component: Delta = %+.2f +/- %.2f (errors uncorrelated)'
      % (d4, np.hypot(eb4, 1.5*ea4)))
low4 = band(al4, m_vlbi)[0]
print('     steepest shell decline at m=0.69: %.2f; component b is %.2f +/- %.2f below it'
      % (low4, low4 - b4, np.sqrt(eb4**2 + (4*m_vlbi*ea4)**2 + (2*(2*al4+1)*dm)**2)))
print('  tangential-field shell s needed at m=0.69: %.2f (band assumes 0<=s<=1)' % s_needed)
# NE shell hotspot, VLBI 5 GHz (BB17 Paper III Table 3): steepest sub-component
t_h = np.array([15.95, 19.66, 22.62, 25.62])
f_h = np.array([1.30, 0.380, 0.290, 0.120])
A = np.column_stack([np.ones_like(t_h), np.log(t_h)])
c = np.linalg.lstsq(A, np.log(f_h), rcond=None)[0]
print('  NE hotspot (VLBI): b = %+0.2f over 16-26 yr -- steeper than the shell mean,'
      % c[1])
print('     as expected if different shell sectors exit the CSM at different times.')

print()
print('='*88)
print('SN 1957D  --  refit b = %.2f +/- %.2f, alpha = %.2f +/- %.2f (33-53 yr)'
      % (D57['b'], D57['eb'], D57['alpha'], D57['ea']))
print('='*88)
b, al_m = D57['b'], D57['alpha']
print('  floor = %+0.2f -> violated by %.2f;  k_min = %.2f'
      % (floor(al_m), floor(al_m) - b, kmin(b, al_m)))
print('  fossil band vs alpha (measured alpha is HII-flattened; intrinsic is steeper):')
for al in (al_m, 0.5, 0.6):
    b1, b2 = fossil_band(al)
    print('     alpha = %.2f: b in [%+0.2f, %+0.2f]  measured %+0.2f -> %s'
          % (al, b1, b2, b, 'INSIDE' if b2 <= b <= b1 else
             ('just below (within 1 sigma)' if b2 - D57['eb'] <= b else 'outside')))
print('  cutoff-epoch consistency: Long+12 break at t < 33 yr coincides with the')
print('  1988-89 [O III] flux drop -- an independent optical signature of the shock')
print('  leaving the dense CSM at ~30 yr; the radio has faded as a fossil since.')

print()
print('='*88)
print('SN 1970G  --  the verdict hinges on how the 2000/01 epoch is read')
print('='*88)
# Reading A (cliff): 2000/01 on-track, then falls to 2011
b_A, al_A = G70['b'], G70['alpha']
print('  Reading A (2000/01 on the underlying curve): b = %.2f, alpha = %.2f' % (b_A, al_A))
print('     floor = %+0.2f -> violated by %.2f; k_min = %.2f'
      % (floor(al_A), floor(al_A) - b_A, kmin(b_A, al_A)))
al_11 = np.log(34.9/27.5)/np.log(6.75/5.0)   # Dittmann's own 2011 pair
print('     2011-only alpha from the 5/6.75 GHz pair: %.2f' % al_11)
for al in (al_A, al_11):
    b1, b2 = fossil_band(al)
    print('     fossil band at alpha=%.2f: [%+0.2f, %+0.2f] vs %.2f -> %s'
          % (al, b1, b2, b_A, 'INSIDE' if b2 <= b_A <= b1 else 'outside'))
# Reading B (bump): 2000/01 is a transient rebrightening; baseline 1990 -> 2011
f90_20, f90_84 = 0.18, 0.08                  # 1990: 1.425 GHz, 8.4 GHz
al90 = np.log(f90_20/f90_84)/np.log(8.4/1.425)
f90_5 = f90_20*(5.0/1.425)**(-al90)          # interpolate 1990 to 5 GHz
b_B = np.log(0.0349/f90_5)/np.log(41.07/19.75)
print('  Reading B (2000/01 = transient bump; baseline 1990->2011 at 5 GHz):')
print('     1990 alpha = %.2f -> interpolated 5 GHz flux %.3f mJy' % (al90, f90_5))
print('     underlying b = %+0.2f  -> floor at alpha=%.2f is %+0.2f: NO violation'
      % (b_B, al90, floor(al90)))
print('  => SN 1970G is a conditional violator. Decisive test: one modern epoch')
print('     (MeerKAT/VLA) -- reading A predicts <~ 8 uJy at 5 GHz in 2026,')
print('     reading B predicts ~ %.0f uJy.' % (1e3*f90_5*(56.2/19.75)**b_B))
f_A_2026 = 0.0349*(56.2/41.07)**b_A
print('     (reading A extrapolation: %.1f uJy)' % (1e3*f_A_2026))

print()
print('='*88)
print('Quick looks: the two marginal objects')
print('='*88)
for name, bb, aa in [('SN 1996cr (b=-2.9+/-0.3, alpha~0.7)', -2.9, 0.7),
                     ('SN 1980K step (eff b~-2.35, alpha=0.42)', -2.35, 0.42)]:
    print('  %-42s floor %+0.2f, k_min = %.2f' % (name, floor(aa), kmin(bb, aa)))

print()
print('='*88)
print('Epsilon-decay alternative (from theory.tex Sec. 3.3), for reference:')
print('='*88)
for name, dd, pp in [('SN 1986J', J86['delta'], 2*J86['alpha'] + 1),
                     ('SN 1957D', D57['delta'], 2*D57['alpha'] + 1),
                     ('SN 1970G (reading A)', G70['delta'], 2*G70['alpha'] + 1)]:
    yrs = {'SN 1986J': (14, 29), 'SN 1957D': (33, 53), 'SN 1970G (reading A)': (30, 41)}[name]
    drop = (yrs[1]/yrs[0])**(-(-dd/((pp+1)/4)))
    print('  %-22s eps_B ~ t^-%.2f  => eps_B falls by x%.0f over the fit window alone'
          % (name, -dd/((pp+1)/4), 1/drop))
