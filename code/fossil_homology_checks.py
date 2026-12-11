"""Verify the local-deformation argument in the 2026-09-19 manuscript review.

Assumptions: ideal-MHD flux freezing, isotropized ultrarelativistic electrons
with adiabatic losses, a fixed number of electrons, and optically thin emission
within a power-law spectral segment. This checks the derivation; it does not
establish which deformation an observed fossil actually undergoes.
"""
import sympy as sp
import json
from pathlib import Path
from fossil_model import band, slope, radial_upper

a, a1, a2, a3, p, t = sp.symbols('a a1 a2 a3 p t', positive=True)
bx, by, bz = sp.symbols('B_x0 B_y0 B_z0')
deformation = sp.diag(a1, a2, a3)
volume_ratio = deformation.det()
# Cauchy's flux-freezing solution B = F B0 / det(F).
field = deformation * sp.Matrix([bx, by, bz]) / volume_ratio
homology = {a1: a, a2: a, a3: a}
assert volume_ratio.subs(homology) == a**3
assert sp.simplify(field.subs(homology) - sp.Matrix([bx, by, bz])/a**2) == sp.zeros(3, 1)
print('Homology: V/V0 = a^3; every field component scales as a^-2.')

# N(gamma) = g^-1 N_initial(gamma/g): its power-law normalization
# scales as g^(p-1), where g = (V/V0)^(-1/3).
electron_exponent = -sp.Rational(1, 3)*3
field_exponent = -2
luminosity_exponent = sp.expand((p-1)*electron_exponent + (p+1)*field_exponent/2)
assert luminosity_exponent == -2*p
print('Isotropized adiabatic electrons: gamma ~ a^-1; L_nu ~ a^(-2p).')

# A spherical shell with constant radial speed and thickness stretches only
# tangentially. This is a kinematic counterexample to automatic 3-D homology.
fixed_thickness = {a1: 1, a2: a, a3: a}
assert volume_ratio.subs(fixed_thickness) == a**2
assert field.subs(fixed_thickness) == sp.Matrix([bx/a**2, by/a, bz/a])
b_tangential = sp.expand(-(p-1)*sp.Rational(2, 3) - (p+1)/2)
assert sp.simplify(b_tangential + (7*p-1)/6) == 0
print('Fixed thickness: V/V0 = a^2; B_radial ~ a^-2; B_tangential ~ a^-1.')
print('With a ~ t and a tangential field: b =', b_tangential)

# Late ballistic expansion with nonzero gradients along all three axes.
h1, h2, h3 = sp.symbols('h1 h2 h3', positive=True)
ballistic_volume = (1+h1*t)*(1+h2*t)*(1+h3*t)
assert sp.limit(ballistic_volume/t**3, t, sp.oo) == h1*h2*h3
assert sp.limit(ballistic_volume.subs(h1, 0)/t**2, t, sp.oo) == h2*h3
print('Ballistic volume approaches t^3 for three expanding directions;')
print('with zero stretching in one direction it instead approaches t^2.')

# Pressure and energy per electron obey different volume exponents.
pressure_exponent = -sp.Rational(4, 3)
energy_exponent = pressure_exponent + 1
assert energy_exponent == -sp.Rational(1, 3)
print('P_rel ~ V^(-4/3); E_rel = 3 P_rel V ~ V^(-1/3);')
print('with fixed electron count, mean gamma ~ V^(-1/3).')

s = sp.symbols('s', nonnegative=True)
tangential = slope(p, s, m=sp.Integer(1))
radial = slope(p, s, m=sp.Integer(1), field='radial')
assert sp.simplify(tangential.subs(s, 1) + 2*p) == 0
assert sp.simplify(radial.subs(s, 1) + 2*p) == 0
assert sp.simplify(radial.subs(s, 0) + (5*p+1)/3) == 0
assert sp.simplify(tangential.subs(s, 0) + (7*p-1)/6) == 0
assert sp.simplify(sp.diff(tangential, s) + (5*p+1)/6) == 0
assert sp.simplify(sp.diff(radial, s) + (p-1)/3) == 0
gap = sp.factor(tangential.subs(s, 0) + 3*(p+1)/4)
assert sp.simplify(gap - (11-5*p)/12) == 0
print('For p>1, 0<=s<=1, m=1: -2p <= b <= -(7p-1)/6.')
print('Radial-field fixed-thickness upper edge: -(5p+1)/3.')
print('Band top minus interaction floor:', gap, '; negative only for alpha>0.6.')

root = Path(__file__).resolve().parents[1]
census = json.loads((root/'data/census_results.json').read_text())
windows = [('sn1986j','BB17 fit window'), ('sn1957d','1990-2011 (CRB94'),
           ('sn1993j','post-break, 8.6'), ('sn1996cr','post-turnover'),
           ('sn1970g','cliff only')]
report=[]
for name, window in windows:
    r=next(x for x in census if x['name']==name and window in x['label'])
    low, high = band(r['alpha'])
    report.append({'name':name,'alpha':r['alpha'],'b':r['b'],
                   'lower':low,'upper':high,'margin_lower':r['b']-low,
                   'inside':low <= r['b'] <= high})
    print('%s alpha=%.3f b=%.3f band=[%.3f,%.3f] margin_lower=%+.3f' %
          (name,r['alpha'],r['b'],low,high,r['b']-low))
for name, alpha in [('sn1957d', .55),
                    ('sn1970g', float(sp.log(sp.Rational(349,275))/sp.log(sp.Rational(675,500))))]:
    r=next(x for x in report if x['name']==name)
    low,high=band(alpha)
    print('%s alternative alpha=%.3f: band=[%.3f,%.3f], inside=%s' %
          (name,alpha,low,high,low<=r['b']<=high))
(root/'data/fossil_geometry_results.json').write_text(json.dumps(report,indent=2)+'\n')
print('All local-deformation checks passed.')
