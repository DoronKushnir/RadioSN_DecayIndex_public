"""Fast checks of the closed-form results (no data needed)."""
import numpy as np
import pytest

import fossil_model
from vlbi_test import b_model, k_of, n_of


def floor(alpha):
    return -1.5 * (1 + alpha)


def test_floor_is_infimum_of_driven_and_blast_waves():
    """b(m, k, p) >= floor for every m between snowplow-free Sedov and 1, k < 3."""
    rng = np.random.default_rng(0)
    k = rng.uniform(-1, 3, 200_000)
    p = rng.uniform(2, 4, k.size)
    m_st = 2 / (5 - k)                      # Sedov-Taylor
    m = rng.uniform(m_st, 1)
    margin = b_model(m, k, p) - floor((p - 1) / 2)
    assert margin.min() > 0
    # equality only as k -> 3 (where m_ST -> 1)
    assert b_model(1.0, 3.0, 2.5) == pytest.approx(floor(0.75))


def test_sedov_taylor_line():
    for k in (0, 1, 2):
        for alpha in (0.5, 0.75, 1.0):
            p = 2 * alpha + 1
            assert b_model(2 / (5 - k), k, p) == pytest.approx(-3 * (1 + alpha) / (5 - k))


def test_inversion_roundtrip():
    m, k, p = 0.86, 1.84, 2.74
    assert k_of(b_model(m, k, p), m, p) == pytest.approx(k)
    # self-similar driven wave: m = (n-3)/(n-k)
    n = n_of(m, k)
    assert (n - 3) / (n - k) == pytest.approx(m)


def test_m_informed_floor():
    """At fixed m the steepest decline of a driven wave is the n = 5 limit."""
    for m in (0.6, 0.8, 1.0):
        k = (5 * m - 2) / m                 # n_of(m, k) = 5: momentum-conserving limit
        if m < 1:
            assert n_of(m, k) == pytest.approx(5)
        for alpha in (0.5, 1.0):
            assert b_model(m, k, 2 * alpha + 1) == pytest.approx(-1.5 * m * (1 + alpha))


def test_fossil_band():
    for alpha in (0.4, 0.75, 1.1):
        p = 2 * alpha + 1
        lo, hi = fossil_model.band(alpha)
        assert lo == pytest.approx(-2 * p)                   # homologous limit
        assert hi == pytest.approx(-(7 * p - 1) / 6)
        assert fossil_model.radial_upper(alpha) == pytest.approx(-(5 * p + 1) / 3)
        # top of the band minus the floor is (11 - 5p)/12
        assert hi - floor(alpha) == pytest.approx((11 - 5 * p) / 12)
        assert lo <= fossil_model.slope(p, 0.5) <= hi
