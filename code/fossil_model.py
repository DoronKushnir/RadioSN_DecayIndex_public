"""Adiabatic, flux-frozen shell scalings used by the MNRAS fossil figures.

Assume conserved isotropized relativistic electrons, R ~ t^m, shell thickness
ell ~ R^s, and 0 <= s <= 1. The m=1 lower edge is the late homologous limit;
it is not a universal finite-time limit for arbitrary expansion histories.
"""

def slope(p, s, m=1.0, field='tangential'):
    beta = 1 + s if field == 'tangential' else 2
    if field not in ('tangential', 'radial'):
        raise ValueError(field)
    return -m*((p-1)*(2+s)/3 + beta*(p+1)/2)

def band(alpha, m=1.0):
    """Return (lower, upper), spanning shell thicknesses and field orientations."""
    p = 2*alpha + 1
    return -2*m*p, -m*(7*p-1)/6

def radial_upper(alpha, m=1.0):
    return -m*(5*(2*alpha+1)+1)/3
