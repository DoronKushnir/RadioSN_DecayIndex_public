"""Checks of the cooling and electron-injection statements of Section 2.3.

Uses the manuscript's u_rel = eps_rel rho_up v_sh^2 convention, rather than
an internal-energy fraction. The cooling scalings assume a synchrotron-dominated
continuous-injection spectrum with an emitting-electron age proportional to t.
"""
import json
from pathlib import Path
import sympy as sp

m,k,p=sp.symbols('m k p', real=True)
b=3*m+((2-k)*m-2)*(p+5)/4
floor=-3*(p+1)/4
dc=1-sp.Rational(3,2)*(2-k)*m
bc=b+dc/2
fc=-sp.Rational(3,2)*(1+p/2)
assert sp.simplify(bc-(b.subs(p,p-3)-1))==0
st=sp.factor((bc-fc).subs(m,2/(5-k)))
snow=sp.factor((bc-fc).subs(m,1/(4-k)))
assert sp.simplify(st-2-3*(p-2)*(3-k)/(4*(5-k)))==0
assert sp.simplify(snow-2-(p-4)*(3-k)/(2*(4-k)))==0
cool_counter=sp.simplify((bc-fc).subs({p:sp.Rational(5,2),k:0,m:sp.Rational(1,4)}))
assert cool_counter==sp.Rational(23,16) and cool_counter<2
print('Cooled ST margin:',st,'= 2+3(p-2)(3-k)/[4(5-k)]')
print('Cooled snowplow margin:',snow,'= 2+(p-4)(3-k)/[2(4-k)]')
print('Counterexample to universal +2: p=5/2,k=0,m=1/4, margin=',cool_counter)

bg=b+2*(p-2)*(m-1)
gst=sp.factor((bg-floor).subs(m,2/(5-k)))
gsp=sp.factor((bg-floor).subs(m,1/(4-k)))
assert sp.simplify(gst-(3-k)*(19-5*p)/(4*(5-k)))==0
assert sp.simplify(gsp-(3-k)*(7-3*p)/(2*(4-k)))==0
g_counter=sp.simplify((bg-floor).subs({p:sp.Rational(5,2),k:0,m:sp.Rational(1,4)}))
assert g_counter==-sp.Rational(3,16)
print('Moving cutoff ST margin:',gst)
print('Moving cutoff snowplow margin:',gsp)
print('Counterexample to universal moving-cutoff bound:',g_counter)

rho,v,mp,me,c,eps,zeta=sp.symbols('rho v m_p m_e c eps zeta',positive=True)
urel=eps*rho*v**2
nacc=4*zeta*rho/mp
mean_gamma=urel/(nacc*me*c**2)
gmin=sp.factor((p-2)/(p-1)*mean_gamma)
chi=sp.simplify(gmin/(v/c)**2)
assert sp.simplify(chi-(p-2)/(p-1)*eps/(4*zeta)*mp/me)==0
print('Relativistic-cutoff coefficient with ram-pressure convention:',chi)
print('With internal-energy fraction eps_e: replace eps_rel by (9/8) eps_e.')
# Cooling break: gamma_c ~ B^-2 t^-1, nu_c ~ B gamma_c^2.
assert 1+2*(-2)==-3
assert 2*(-1)==-2
print('Cooling break: nu_c ~ B^-3 t^-2.')

# Check the luminosity bridge from the actual electron distributions, rather
# than assuming the photon-spectrum correction: L_nu ~ R^3 B gamma n(gamma).
gamma,gamma_c,B,nu=sp.symbols('gamma gamma_c B nu',positive=True)
n_unc=gamma**(-p)
n_cool=gamma_c*gamma**(-p-1)
ratio=sp.simplify((B*gamma*n_cool)/(B*gamma*n_unc))
ratio_at_nu=sp.simplify(ratio.subs(gamma,sp.sqrt(nu/B)))
assert sp.simplify(ratio_at_nu-sp.sqrt(B*gamma_c**2/nu))==0
assert sp.simplify(ratio_at_nu.subs(nu,B*gamma_c**2)-1)==0
print('Electron distributions imply L_cool/L_unc = (nu_c/nu)^(1/2),')
print('with matched normalization at nu=nu_c.')
out={'cooled_snowplow_counterexample_margin':float(cool_counter),
     'moving_cutoff_counterexample_margin':float(g_counter),
     'SN1979C_p_if_alpha_063_is_cooled':2*.63,
     'max_k_for_downward_break_when_m_le_1':4/3}
(Path(__file__).resolve().parents[1]/'data/cooling_injection_checks.json').write_text(json.dumps(out,indent=2)+'\n')
print('All cooling/injection checks passed.')
