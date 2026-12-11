"""
Per-object fit windows for bound_test.py -- every selection choice, and why, in one place.

Bound tested: b >= -1.5(1+alpha), F ~ t^b nu^-alpha, optically thin epochs only.

SN 1957D (t0 = 1957-12-28)
  20 cm is HII-contaminated from ~1992 on (CRB94) -- excluded everywhere.
  Three reductions of the same VLA epochs exist (CB85 / CRB94 / Maddox06) plus
  Stockdale06; we use CRB94 for 1984/1990 and Stockdale06 for 1998 (integrated-style
  fits with backgrounds), Long12 aperture fluxes for 2011, and treat Russell20 PEAK
  fluxes as a method-inconsistent extension (variant only). Stacked rows never used.

SN 1970G (t0 = 1970-07-30)
  Pre-1990 data are HII-entangled (NGC 5455) and noisy -- excluded.
  1990 20 cm: Stockdale01 re-reduction (0.18) preferred over CGS91 (0.21);
  the CGS91 20 cm row is excluded by its unique note tag.
  The light curve is flat 1990-2001 then falls off a cliff to 2011, so a single
  power law over 1990-2011 is a poor model (the fit will show it); the cliff-only
  window 2001-2011 is the physically meaningful one.

SN 1986J (t0 = 1983-03-14 = 1983.2)
  The shell is isolated by frequency, not by component tag: below the inversion
  frequency the central component is free-free absorbed, and nu_inv falls from
  ~15 GHz at 15 yr to ~2 GHz at 29.6 yr (BB17), so nu <= 2 GHz is shell-dominated
  over the whole 12-30 yr window (1.4 GHz is optically thin from ~10 yr).
  Central contamination at 1.4 GHz grows after ~30 yr -- windows stop at 29.1 yr
  (any residual contamination makes the measured decline SHALLOWER, i.e. the
  violation verdict is conservative).
"""

CASES = {
    'sn1957d': [
        # sn1957d-014 is the Stockdale06 re-reduction of the SAME 1990 Oct 14 VLA
        # observation as sn1957d-010 (CRB94). Until the referee round both entered
        # the fit; the CRB94 value is kept, as the text above always intended.
        ('6cm+9GHz, 1990-2011 (CRB94/Stockdale06/Long12)',
         dict(t_min=32.0, t_max=54.0, nu_min=4.0, exclude_ids=('sn1957d-014',),
              exclude_notes=('reduction=Maddox06', 'reduction=Russell20',
                             'stacked', 'reduction=CB85'),
              sources=('1994ApJ...434..128C', '2006AJ....131..889S',
                       '2012ApJ...756...18L'))),
        ('same, with the Stockdale06 reduction of the 1990 observation',
         dict(t_min=32.0, t_max=54.0, nu_min=4.0, exclude_ids=('sn1957d-010',),
              exclude_notes=('reduction=Maddox06', 'reduction=Russell20',
                             'stacked', 'reduction=CB85'))),
        ('6cm+9GHz, 1984-2011 (adds the 1984 CRB94 point)',
         dict(t_min=26.0, t_max=54.0, nu_min=4.0, exclude_ids=('sn1957d-014',),
              exclude_notes=('reduction=Maddox06', 'reduction=Russell20',
                             'stacked', 'reduction=CB85'))),
        ('extended to 2017 with Russell20 peaks (methods mixed - variant)',
         dict(t_min=32.0, t_max=60.0, nu_min=4.0, exclude_ids=('sn1957d-014',),
              exclude_notes=('reduction=Maddox06', 'stacked', 'reduction=CB85',
                             'differs from Long12'))),
    ],
    'sn1970g': [
        ('cliff only, 2001-2011 (Stockdale01 -> Dittmann14)',
         dict(t_min=30.0, t_max=42.0)),
        ('full 1990-2011 (single power law is a poor model here)',
         dict(t_min=19.0, t_max=42.0,
              exclude_notes=('rms 0.02; reduction=CGS91',))),
    ],
    # sn1986j-118 (Bietenholz+2010 Table 2, listed at 1.7 GHz) is the same
    # 1998 Jun 5 flux as sn1986j-100 (Bietenholz+2002 Table 3, 1.67 GHz): one
    # observation, so only the 2002 entry is kept.
    'sn1986j': [
        ('shell-dominated nu<=2 GHz, 12-29.1 yr',
         dict(t_min=12.0, t_max=29.5, nu_max=2.0, component='total',
              exclude_ids=('sn1986j-118',))),
        ('same, BB17 fit window 14-29.1 yr',
         dict(t_min=14.0, t_max=29.5, nu_max=2.0, component='total',
              exclude_ids=('sn1986j-118',))),
        ('late only, 17-29.1 yr (past any residual curvature)',
         dict(t_min=17.0, t_max=29.5, nu_max=2.0, component='total',
              exclude_ids=('sn1986j-118',))),
    ],
    # ---- census additions (tier-1 sample) -------------------------------
    # SN 1993J: thin everywhere by ~2.5 yr at >=1.2 GHz; achromatic break at
    # day ~3100 (8.5 yr); post-break decline steepens (Weiler07 prefer an
    # exponential). Cooling-break dispute at ~4 GHz (Chandra04) noted.
    'sn1993j': [
        ('interacting phase, 3-8.4 yr, 1.2-23 GHz',
         dict(t_min=3.0, t_max=8.4, nu_min=1.2, nu_max=23.0)),
        ('post-break, 8.6-13.6 yr, 1.2-23 GHz',
         dict(t_min=8.6, t_max=13.6, nu_min=1.2, nu_max=23.0)),
        ('post-break late half, 10.5-13.6 yr (steepening tail)',
         dict(t_min=10.5, t_max=13.6, nu_min=1.2, nu_max=23.0)),
    ],
    # SN 2003L: 4.9 GHz peaks last (~day 170-200); fit past that.
    'sn2003l': [
        ('decline, 0.55-1.6 yr, >=4.5 GHz',
         dict(t_min=0.55, t_max=1.6, nu_min=4.5)),
    ],
    # SN 2003bg: achromatic bumps at ~120/300/600 d -- only the final segment
    # after the last bump is fit; 1.43 GHz still thick/flat -> excluded.
    'sn2003bg': [
        ('final decline, 1.55-2.7 yr, >=4.8 GHz',
         dict(t_min=1.55, t_max=2.7, nu_min=4.5)),
    ],
    # SN 2004C: all four bands thin after ~day 300; steep-CSM (k=2.3) phase.
    'sn2004c': [
        ('decline, 2.0-7.7 yr, >=4.8 GHz',
         dict(t_min=2.0, t_max=7.7, nu_min=4.5)),
    ],
    # SN 2006jd: still rising/near peak at last epoch -- no thin decline
    # exists; token late window at high freq only, expect no violation info.
    'sn2006jd': [
        ('late epochs 2.8-5.5 yr, >=4.5 GHz (near peak - weak test)',
         dict(t_min=2.8, t_max=5.5, nu_min=4.4)),
    ],
    # SN 2008iz: flares at ~2.7 and ~3.9 yr onward; clean decline window
    # 1.1-3.9 yr; low freq (1.4/1.6 GHz) confused in M82 -> >=4.5 GHz.
    'sn2008iz': [
        ('clean decline, 1.1-4.0 yr, >=4.5 GHz',
         dict(t_min=1.1, t_max=4.0, nu_min=4.5)),
    ],
    # SN 1998bw: relativistic engine-driven -- excluded from valid tests;
    # no per-point errors tabulated anyway (reader drops the rows).
    #
    # SN 1996cr: FFA-dominated first ~3000 d; plateau ~3000-5000 d; turnover
    # at ~day 5000 (13.7 yr), steep decay after. Thin above 1.4 GHz past
    # day 3000. Spectrum steepens above ~34 GHz (possible cooling) -> nu<=40.
    # RACS survey points are unpublished-as-photometry -> variant only.
    'sn1996cr': [
        # The RACS catalogue rows are excluded BY SOURCE. (Until the referee
        # round they were meant to be excluded by an 'UNPUBLISHED' note tag that
        # these two rows do not carry, so they entered the headline fit.)
        # sn1996cr-101/-103: two 2.1 GHz entries of 2011 May 9, both listed in
        # Meunier+13 Table 1 -- see RACS/Meunier notes in
        # literature/referee_checks_2026-12-10.md.
        ('post-turnover, 15.5-26.5 yr, 1.2-40 GHz (ATCA/MeerKAT)',
         dict(t_min=15.5, t_max=26.5, nu_min=1.2, nu_max=40.0,
              exclude_refs=('RACS',), sources=('Meunier2013', 'Bietenholz2022'),
              independent=(('sn1996cr-101', 'sn1996cr-103'),))),
        ('from the turnover, 14.0-26.5 yr',
         dict(t_min=14.0, t_max=26.5, nu_min=1.2, nu_max=40.0,
              exclude_refs=('RACS',),
              independent=(('sn1996cr-101', 'sn1996cr-103'),))),
        ('with RACS survey points (systematics caveat)',
         dict(t_min=15.5, t_max=26.5, nu_min=1.2, nu_max=40.0,
              independent=(('sn1996cr-101', 'sn1996cr-103'),))),
    ],
    # SN 1979C: 20 cm thin after ~4 yr; flattening/rebrightening 12-19.5 yr
    # (CSM enhancement); renewed steep decline 22-42 yr. The claimed cooling
    # break at ~1.5 GHz late keeps the 0.146 GHz LOFAR point out of the
    # headline window (nu>=1.2 does that automatically).
    'sn1979c': [
        ('interacting decline, 4.5-11.7 yr, >=1.2 GHz',
         dict(t_min=4.5, t_max=11.7, nu_min=1.2)),
        ('flattening phase, 12-19.6 yr (CSM bump - expect b~0)',
         dict(t_min=12.0, t_max=19.6, nu_min=1.2)),
        ('late decline, 21.5-42 yr, >=1.2 GHz',
         dict(t_min=21.5, t_max=42.0, nu_min=1.2)),
        ('late decline incl. 0.146 GHz (below claimed cooling break)',
         dict(t_min=21.5, t_max=42.0, nu_min=0.1)),
    ],
    # SN 1980K: smooth decline to day ~3200 (8.7 yr), then a factor-2 drop by
    # day ~4900, then flat-ish to 1996. Weiler 1990 values superseded by the
    # Montes remeasurements (tagged in notes). No data after 1996.
    'sn1980k': [
        ('pre-drop decline, 0.5-8.8 yr, >=1.2 GHz',
         dict(t_min=0.5, t_max=8.8, nu_min=1.2,
              exclude_notes=('superseded by Montes',))),
        ('across the drop, 8.7-16.0 yr (step, not power law - effective b)',
         dict(t_min=8.7, t_max=16.0, nu_min=1.2,
              exclude_notes=('superseded by Montes',))),
    ],
    # SN 1994I: thin at >=4.9 GHz after ~day 40; late 1.4 GHz has clumpy-CSM
    # bumps sitting above the model decline -> nu>=4.5 for the clean fit.
    'sn1994i': [
        # sn1994i-135 (Ryle, 15.2 GHz, 1994 May 27) and sn1994i-139 (VLA,
        # 14.9 GHz, May 28): different telescopes on different days.
        ('decline, 0.15-2.6 yr, >=4.5 GHz',
         dict(t_min=0.15, t_max=2.6, nu_min=4.5, nu_max=40.0,
              independent=(('sn1994i-135', 'sn1994i-139'),))),
    ],
    # SN 2001gd: thin at >=4.9 GHz from first epoch; achromatic break at
    # day ~550 (1.5 yr), exponential-like decline after (1993J twin).
    'sn2001gd': [
        ('pre-break decline, 0.43-1.5 yr, >=4.5 GHz',
         dict(t_min=0.43, t_max=1.5, nu_min=4.5)),
        ('post-break, 1.55-3.1 yr, all bands (violator candidate)',
         dict(t_min=1.55, t_max=3.1, nu_min=1.2)),
    ],
    # SN 2001ig: quasi-periodic bumps to ~day 450; fit the smooth decline
    # after; re-brightening at 11-22 yr (new CSM shell) is separate physics.
    'sn2001ig': [
        ('decline, 0.75-2.0 yr, all bands',
         dict(t_min=0.75, t_max=2.0, nu_min=1.2)),
    ],
    # SN 2011dh: thin at >=4.9 GHz after ~day 45; survey rows with uncertain
    # epochs excluded.
    'sn2011dh': [
        # sn2011dh-134 (de Witt+16, 8.5 GHz, 2012 Aug 1) and sn2011dh-148
        # (de Witt+16, 7.1 GHz, 2014 Jan 31) are band-averaged fluxes of VLA
        # observations whose sub-band fluxes (Kundu+19; Venkattu+23) are also in
        # the table. One observation each: the sub-band rows are kept.
        ('decline, 0.15-3.5 yr, >=4.4 GHz',
         dict(t_min=0.15, t_max=3.5, nu_min=4.4, nu_max=40.0,
              exclude_ids=('sn2011dh-134', 'sn2011dh-148'),
              exclude_notes=('epoch UNCERTAIN', 'epoch approx', 'day approx'))),
    ],
    # SN 1988Z: 20 cm FFA-suppressed until ~day 2000; all bands thin after
    # ~5.5 yr. Williams+02 late fit: beta=-2.73 over days 1615-4438.
    'sn1988z': [
        ('late decline, 5.4-12.2 yr, all bands',
         dict(t_min=5.4, t_max=12.2, nu_min=1.2)),
        ('later half, 6.5-12.2 yr',
         dict(t_min=6.5, t_max=12.2, nu_min=1.2)),
    ],
    # SN 1978K: thin >=1.4 GHz after ~1992 (day ~5000); constant foreground
    # FFA screen matters only below ~1 GHz -> nu>=1.2; spectrum steepens
    # 34->94 GHz (cooling candidate) -> nu<=40. Duplicate 1992 Jul reductions:
    # keep Schlegel, drop the Ryder rows for that run. SUMSS epoch uncertain
    # and RACS unpublished -> excluded from the headline window.
    'sn1978k': [
        ('thin decline, 14-40 yr, 1.2-40 GHz',
         dict(t_min=14.0, t_max=40.0, nu_min=1.2, nu_max=40.0,
              exclude_notes=('obs 1992 Jul', 'UNPUBLISHED', 'epoch UNCERTAIN'))),
        ('late half, 25-40 yr',
         dict(t_min=25.0, t_max=40.0, nu_min=1.2, nu_max=40.0,
              exclude_notes=('UNPUBLISHED', 'epoch UNCERTAIN'))),
    ],
}

# Objects added in the census extension (windows and reasons in cases_extension.py).
from cases_extension import EXTENSION  # noqa: E402
assert not set(EXTENSION) & set(CASES)
CASES.update(EXTENSION)
