"""Verify the cooling, absorption, and varying-microphysics statements of Section 2.3.

The numerical example comes from the existing census fit, not rounded values
copied from the manuscript. This does not refit or change the census.
"""
import json
from pathlib import Path

import numpy as np
import sympy as sp

root = Path(__file__).resolve().parents[1]
m, k, p, f = sp.symbols('m k p f', real=True)
pressure_index = (2-k)*m-2
dc = sp.expand(-3*pressure_index/2-2)
assert sp.simplify(dc-(1-sp.Rational(3, 2)*(2-k)*m)) == 0
assert sp.solve(dc, k) == [2-2/(3*m)]
assert sp.simplify((2-2/(3*m)).subs(m, 1)) == sp.Rational(4, 3)

# A fixed-shape cooling transition: f=-2 d ln H(x)/d ln x, x=nu/nu_c.
# Its local temporal and spectral slopes must change together.
b = 3*m+pressure_index*(p+5)/4
alpha = (p-1)/2
delta_unc = b+sp.Rational(3, 2)*(1+alpha)
delta_cool = b+dc/2+sp.Rational(3, 2)*(1+alpha+sp.Rational(1, 2))
delta_transition = b+f*dc/2+sp.Rational(3, 2)*(1+alpha+f/2)
assert sp.simplify(delta_transition-((1-f)*delta_unc+f*delta_cool)) == 0

# Transmission relative to the optically thin flux. Both decrease with tau;
# hence a decreasing tau makes the observed temporal slope less negative.
tau = sp.symbols('tau', positive=True)
ssa = (1-sp.exp(-tau))/tau
dlog_ssa = sp.simplify(tau*sp.diff(ssa, tau)/ssa)
assert sp.simplify(dlog_ssa-(tau/(sp.exp(tau)-1)-1)) == 0
assert sp.simplify(tau*sp.diff(sp.exp(-tau), tau)/sp.exp(-tau)+tau) == 0
grid = np.logspace(-6, 2, 1000)
assert np.all(grid/np.expm1(grid)-1 < 0)

# A positive extra flux alone does not ensure flattening: its slope matters.
t = sp.symbols('t', positive=True)
mixed = t**-2+t**-4
mixed_slope = sp.simplify(t*sp.diff(mixed, t)/mixed)
assert mixed_slope.subs(t, 1) == -3  # steeper than the first component

census = json.loads((root/'data/census_results.json').read_text())
fit, = [x for x in census if x['name'] == 'sn1986j'
        and x['label'] == 'same, BB17 fit window 14-29.1 yr']
electron_index = 2*fit['alpha']+1
weight = (electron_index+1)/4
deficit = -fit['delta']
assert electron_index > 2 and deficit > 0
assert np.isclose(fit['delta'], fit['b']+1.5*(1+fit['alpha']))
result = dict(name='SN 1986J shell', source=fit['label'],
              b=fit['b'], alpha=fit['alpha'], p=electron_index,
              magnetic_weight=weight, minimum_combined_decay=deficit,
              aB_min_if_ae_zero=deficit/weight,
              ae_min_if_aB_zero=deficit,
              magnetic_drop_over_window=(29.1/14)**(deficit/weight),
              combined_drop_over_window=(29.1/14)**deficit)
(root/'data/escape_route_checks.json').write_text(json.dumps(result, indent=2)+'\n')
print('Cooling-break condition and transition-margin identity verified.')
print('Declining-opacity flattening verified for screen FFA and uniform-slab SSA.')
print('Positive extra flux is not a general flattening theorem.')
print(json.dumps(result, indent=2))
