"""
Fit windows of the objects added in the census extension (2026 December).

Eligibility rule (literature/census_extension_2026-12-11/BRIEF.md): published,
tabulated fluxes with quoted errors at two or more frequencies, with detections
at two or more epochs after the light-curve maximum in at least two of them.
Each band enters a window only after its own maximum (`bands`: nu_lo, nu_hi,
t_lo, t_hi, ages in yr). The reasons for every window are the per-object
sections of literature/census_extension_2026-12-11/REPORT_[A-F].md; the short
form is the comment above each entry. The first entry of each object is the
headline fit.

Candidates examined and not fitted (data kept in the staging directory there):
  SN 2014C      the declining phase is tabulated at one frequency only (AMI 15.7 GHz)
  SN 1950B, SN 1923A   no significant decline within one consistent series;
                H II confusion, re-reductions differ by up to 45 per cent
  SN 2009bb, SN 2017iuk, SN 2020bvc   relativistic / engine-driven (as SN 1998bw)
  AT 2018cow    not a classified supernova (see extensions.py for the FBOT class)
  SN 2016bas    passes the letter of the rule in the Bietenholz et al. (2021)
                table, but neither band declines consistently (5.5 GHz: 3.40,
                2.86, 4.26, 3.10, 4.00 mJy after 2016 June)
The decision for every candidate of the parent compilations is recorded in
data/candidate_ledger.csv (tools/build_candidate_ledger.py).

Added in the second referee round, after the eligibility rule was applied by
code to the Bietenholz et al. (2021) machine-readable table: SN 2008bo (from
that table) and SN 2020ywx (Baer-Way et al. 2025; outside the compilations).
Added in the third referee round: SN 2023fyq (Baer-Way et al. 2025b).
"""
B = lambda lo, hi, a, z: (lo, hi, a, z)

EXTENSION = {
    # ---- historical VLA monitoring ------------------------------------
    # Optically thin from the first detection (Van Dyk et al. 1992); no
    # observed maximum. All detections at 20 and 6 cm.
    'sn1981k': [
        ('all detections, 0.46-8.8 yr, 1.5+4.9 GHz', dict(t_min=0.4, t_max=9.0)),
        ('VLA dual-band epochs only, 1.76-8.8 yr', dict(t_min=1.7, t_max=9.0)),
    ],
    # Weiler et al. (1986) series only (the other papers re-list the same
    # observations). 6 cm from day 44 (the day-29 point is still absorbed);
    # 20 cm from its first detection, day 170.
    'sn1983n': [
        ('Weiler86 series: 6 cm 0.12-0.9 yr, 20 cm 0.46-0.9 yr',
         dict(t_min=0.1, t_max=0.9, sources=('1986ApJ...301..790W',),
              exclude_refs=('1984ApJ', '1985ApJ', '1994ApJ', '2006AJ'),
              bands=[B(4, 6, 0.10, 0.9), B(1.3, 1.6, 0.45, 0.9)])),
    ],
    # Five detections in all (Panagia et al. 1986): no freedom in the window.
    'sn1984l': [
        ('all five detections, 0.14-0.54 yr', dict(t_min=0.1, t_max=0.6)),
    ],
    # 6 and 3.6 cm from 1990 Feb 26; 20 cm only after its maximum (1990 Mar).
    'sn1990b': [
        ('6+3.6 cm 0.16-0.54 yr, 20 cm 0.36-0.54 yr',
         dict(t_min=0.16, t_max=0.56,
              bands=[B(4, 9, 0.16, 0.56), B(1.3, 1.6, 0.35, 0.56)])),
        ('6+3.6 cm only', dict(t_min=0.16, t_max=0.56, nu_min=4.0)),
    ],
    # Mrk 297A (Yin 1994): 1986-1992 decline at 20, 6 and 3.6 cm. The 1987
    # 20 cm flare points and the discrepant 1987 Nov 6 cm point (a different
    # array and paper) are excluded in the headline fit and restored in the
    # variant. t0 is a fitted parameter of the source model (+/- 35 d).
    'sn1982aa': [
        ('1986-1992, 1.5-8.4 GHz, 1987 flare points excluded',
         dict(t_min=6.9, t_max=12.5, nu_max=9.0,
              exclude_ids=('sn1982aa-009', 'sn1982aa-011', 'sn1982aa-014'))),
        ('same, flare points included', dict(t_min=6.9, t_max=12.5, nu_max=9.0)),
    ],
    # ---- stripped-envelope SNe ----------------------------------------
    # Berger et al. (2002): days 4-40; each band after its maximum; S/N>=3.
    # Two separate VLA runs on 2002 Feb 1 are declared independent.
    'sn2002ap': [
        ('8.5 GHz 4-15 d, 4.9 GHz 7-15 d, 1.4 GHz 15-40 d',
         dict(daily=True, independent=(('sn2002ap-003', 'sn2002ap-004'),), t_min=0.01, t_max=0.12, min_snr=3.0,
              bands=[B(8, 9, 0.011, 0.05), B(4.5, 5, 0.019, 0.05),
                     B(1.3, 1.5, 0.040, 0.12)])),
    ],
    # Chandra et al. (2020) fluxes; decline of the first (shell-interaction)
    # component, 2005 Aug - 2008 Oct, before the second component (2016 on).
    'sn2001em': [
        ('3.9-7.1 yr, 4.9-22 GHz; 1.4 GHz from 4.96 yr',
         dict(t_min=3.9, t_max=7.1,
              exclude_refs=('2005ApJ', '2007ApJ', '2009ApJ...691'),
              bands=[B(4.5, 23, 3.9, 7.1), B(1.3, 1.5, 4.95, 7.1)])),
    ],
    # Wellons et al. (2012). SN 2004dk: first decline only (days 14-80);
    # the 2009+ re-brightening is a separate component.
    'sn2004dk': [
        ('first decline: 8.5-22 GHz 0.038-0.22 yr, 4.9 GHz 0.093-0.22 yr',
         dict(t_min=0.03, t_max=0.23,
              bands=[B(8, 23, 0.037, 0.23), B(4.5, 5, 0.09, 0.23)])),
    ],
    # SN 2004gq: 1.4 GHz is not past maximum; the late 8.5 GHz plateau and
    # the cut-off after ~400 d are outside the window.
    'sn2004gq': [
        ('4.9+8.5 GHz 0.105-0.83 yr, 15 GHz 0.085-0.35 yr',
         dict(t_min=0.08, t_max=0.83, min_snr=3.0,
              bands=[B(4.5, 9, 0.10, 0.83), B(14, 16, 0.08, 0.36)])),
    ],
    # SN 2004cc: the only decline is the abrupt one of 2004 Jun-Aug, which
    # Wellons et al. attribute to the edge of a dense shell. The spectrum
    # peaks inside the observed range, so each band enters only after its own
    # maximum; the headline keeps the three bands on the thin side.
    'sn2004cc': [
        ('first decline, 15-43 GHz, 0.061-0.13 yr',
         dict(t_min=0.045, t_max=0.17, min_snr=3.0,
              bands=[B(40, 45, 0.060, 0.1), B(21, 23, 0.070, 0.1),
                     B(14, 16, 0.076, 0.14)])),
        ('same, 22.5+43 GHz only',
         dict(t_min=0.045, t_max=0.17, min_snr=3.0,
              bands=[B(40, 45, 0.060, 0.1), B(21, 23, 0.070, 0.1)])),
        ('same, with 8.5 GHz 0.088-0.17 yr',
         dict(t_min=0.045, t_max=0.17, min_snr=3.0,
              bands=[B(40, 45, 0.060, 0.1), B(21, 23, 0.070, 0.1),
                     B(14, 16, 0.076, 0.14), B(8, 9, 0.087, 0.17)])),
    ],
    # Salas et al. (2013): three-phase light curve. Only the third phase has
    # two bands past maximum (8.5 and 22.5 GHz from day 567).
    'sn2007bg': [
        ('third phase, 8.5+22.5 GHz, 1.55-2.37 yr',
         dict(t_min=1.54, t_max=2.4, bands=[B(8, 9, 1.54, 2.4), B(22, 23, 1.54, 2.4)])),
    ],
    # Soderberg et al. (2010) VLA table only (the WSRT and VLBI values of
    # Paragi et al. are discrepant with the VLA ones).
    'sn2007gr': [
        ('VLA: 8.5 GHz 4-18 d, 4.9 GHz 8-97 d, 1.4 GHz 30-146 d',
         dict(daily=True, t_min=0.01, t_max=0.41, exclude_refs=('2010Natur',),
              exclude_notes=('same obs', 'WSRT', 'EVN', 'VLBI'),
              bands=[B(8, 9, 0.011, 0.05), B(4.5, 5, 0.022, 0.27),
                     B(1.3, 1.5, 0.08, 0.41)])),
    ],
    # van der Horst et al. (2011) WSRT + Roy et al. (2013) VLA; S/N>=3.
    'sn2007uy': [
        ('8.4 GHz 0.117-0.234 yr, 4.8 GHz 0.19-0.89 yr, 2.3 GHz 0.37-0.89 yr',
         dict(t_min=0.11, t_max=0.9, min_snr=3.0,
              bands=[B(8, 9, 0.117, 0.24), B(4.5, 5, 0.187, 0.9),
                     B(2.2, 2.4, 0.36, 0.9)])),
    ],
    # Soderberg et al. (2008) VLA + van der Horst et al. (2011) WSRT; S/N>=3.
    # Declared independent: two VLA runs on 2008 Jan 27 (17.59 and 17.91 d),
    # and same-day measurements with different instruments (WSRT/VLA, VLBA/VLA).
    # 15 GHz after Feb 1 and <=1.4 GHz are unreliable (source papers).
    'sn2008d': [
        ('22.5 GHz 0.027-0.125 yr, 8.5 GHz 0.049-0.37 yr, 4.9 GHz 0.068-0.85 yr, '
         '2.3 GHz 0.33-1.7 yr',
         dict(daily=True, independent=(('sn2008d-057', 'sn2008d-058'), ('sn2008d-068', 'sn2008d-069'), ('sn2008d-082', 'sn2008d-083')), t_min=0.025, t_max=1.7, min_snr=3.0,
              bands=[B(22, 23, 0.027, 0.13), B(8, 9, 0.049, 0.37),
                     B(4.5, 5, 0.068, 0.86), B(2.2, 2.4, 0.33, 1.7)])),
    ],
    # VLA monitoring as tabulated by Bietenholz et al. (2021).
    'sn2008ax': [
        ('4.9+8.5 GHz 0.049-0.224 yr, 22.5 GHz 0.037-0.17 yr',
         dict(daily=True, t_min=0.036, t_max=0.23, exclude_refs=('2009A&A',),
              bands=[B(4.5, 9, 0.048, 0.23), B(22, 23, 0.036, 0.17)])),
        ('same, without the 2008 Apr 27 - May 1 bump',
         dict(daily=True, t_min=0.036, t_max=0.23, exclude_refs=('2009A&A',),
              exclude_ids=('sn2008ax-042', 'sn2008ax-043', 'sn2008ax-044',
                           'sn2008ax-045', 'sn2008ax-046'),
              bands=[B(4.5, 9, 0.048, 0.23), B(22, 23, 0.036, 0.17)])),
    ],
    # Milisavljevic et al. (2013): after the secondary maximum near day 80.
    'sn2011ei': [
        ('after the second maximum, 5-8.4 GHz, 0.21-0.63 yr',
         dict(t_min=0.2, t_max=0.64, nu_min=4.5, nu_max=9.0)),
    ],
    # Bufano et al. (2014): 9 GHz after its 2011 Dec 14 maximum, 5.5 GHz
    # after 2012 Jan 3. The 18 GHz band (variant) falls much faster than a
    # power law before it is lost.
    'sn2011hs': [
        ('9 GHz 0.157-0.49 yr, 5.5 GHz 0.24-0.49 yr',
         dict(t_min=0.15, t_max=0.5,
              bands=[B(8.5, 9.5, 0.15, 0.5), B(5, 6, 0.24, 0.5)])),
        ('same, with 18 GHz 0.10-0.18 yr',
         dict(t_min=0.1, t_max=0.5,
              bands=[B(8.5, 9.5, 0.15, 0.5), B(5, 6, 0.24, 0.5),
                     B(17, 19, 0.10, 0.18)])),
    ],
    # Kamble et al. (2014): 13.3 and 16 GHz at four epochs, plus the optically
    # thin 29 and 37 GHz points of the first epoch. The 7-13 yr data belong
    # to a re-brightened component.
    'sn2012au': [
        ('13-37 GHz, 0.057-0.305 yr', dict(t_min=0.05, t_max=0.31, nu_min=13.0)),
    ],
    # Terreran et al. (2019): the points on the thin side of the published
    # spectral peak.
    'sn2016coi': [
        ('thin side of the peak, 3-22 GHz, 0.125-0.76 yr',
         dict(t_min=0.12, t_max=0.77,
              bands=[B(21, 23, 0.12, 0.3), B(9.5, 10.5, 0.29, 0.3),
                     B(5, 9.5, 0.73, 0.77), B(2.9, 3.1, 0.75, 0.77)])),
    ],
    # Nayana et al. (2022). The VLA epoch whose printed date and age disagree
    # in the source table is excluded.
    'sn2016gkg': [
        ('>=7 GHz 0.235-1.35 yr; 2.5-5 GHz 0.90-1.35 yr; 1.4 GHz 0.97-1.35 yr',
         dict(t_min=0.23, t_max=1.36, exclude_notes=('WARNING',),
              bands=[B(6.9, 26, 0.23, 1.36), B(2.4, 5.1, 0.9, 1.36),
                     B(1.3, 1.8, 0.96, 1.36)])),
    ],
    # Palliyaguru et al. (2019): decline of the second radio peak. The first
    # peak needs the full Corsi et al. (2014) table, which was not obtained.
    'ptf11qcj': [
        ('second peak, 7.4-16 GHz, 3.19-5.17 yr',
         dict(t_min=3.18, t_max=5.2,
              bands=[B(12.5, 16.5, 3.18, 5.2), B(7, 7.6, 3.29, 5.2)])),
    ],
    # Horesh et al. (2020): VLA 15-33 GHz after day 35 (adiabatic regime in
    # both source papers; AMI and the lower bands are host-contaminated).
    'sn2020oi': [
        ('VLA 15-33 GHz, 0.096-0.257 yr',
         dict(daily=True, t_min=0.09, t_max=0.26, exclude_notes=('AMI',),
              bands=[B(14.5, 15.4, 0.09, 0.26), B(21, 23, 0.09, 0.26),
                     B(32, 34, 0.09, 0.26)])),
    ],
    # Maeda et al. (2023b) ALMA table (the 2023a rows duplicate it), before
    # the re-brightening at ~300+ d.
    'sn2018ivc': [
        ('ALMA 92-103 GHz 0.047-0.84 yr, 250 GHz 0.047-0.55 yr',
         dict(t_min=0.045, t_max=0.85,
              exclude_refs=('2023ApJ...942', '2022ATel'), nu_min=90.0)),
    ],
    # Sfaradi et al. (2024). The explosion date is unknown: ages count from
    # the first optical detection, so b is biased shallow.
    'sn2019oys': [
        ('VLA 19-36 GHz 1.07-1.53 yr; AMI 15.5 GHz 1.57-3.9 yr',
         dict(daily=True, t_min=1.0, t_max=4.0, exclude_refs=('2020A&A',),
              bands=[B(18.5, 37, 1.0, 1.6), B(15.4, 15.6, 1.56, 4.0)])),
    ],
    # ---- Type II-P ----------------------------------------------------
    # Nayana et al. (2018): after day 150, past the cooling-steepened phase.
    # VLA and MERLIN on 2004 Nov 23 are independent measurements.
    'sn2004dj': [
        ('4.9+8.5 GHz 0.41-0.97 yr, 1.4 GHz 0.45-4.4 yr',
         dict(daily=True, independent=(('sn2004dj-065', 'sn2004dj-066'),), t_min=0.4, t_max=4.4,
              bands=[B(4.5, 9, 0.40, 0.97), B(1.35, 1.5, 0.44, 4.4)])),
    ],
    # Yadav et al. (2014): after the plateau-phase cooling episode.
    'sn2012aw': [
        ('3-21 GHz, 0.175-0.37 yr', dict(t_min=0.17, t_max=0.37, nu_min=2.9,
                                         nu_max=22.0)),
    ],
    # Ruiz-Carmona et al. (2022): three epochs from day 27.6.
    'sn2016x': [
        ('8.4-22 GHz 0.075-0.21 yr, 7.4 GHz 0.119-0.21 yr',
         dict(t_min=0.07, t_max=0.21,
              bands=[B(8, 23, 0.07, 0.21), B(7, 7.9, 0.11, 0.21)])),
    ],
    # ---- interacting SNe ----------------------------------------------
    # Chandra et al. (2009): all bands optically thin after day ~2500.
    'sn1995n': [
        ('1.3-15 GHz, 6.85-12.2 yr', dict(t_min=6.8, t_max=12.3, nu_min=1.25)),
        ('same, with 0.61 GHz', dict(t_min=6.7, t_max=12.3, nu_min=0.5)),
    ],
    # Dwarkadas et al. (2016): five detections past maximum.
    'sn2005kd': [
        ('4.5-8.5 GHz, 2.9-6.8 yr', dict(t_min=2.8, t_max=6.8, nu_min=4.0)),
    ],
    # Kilpatrick et al. (2026) reduction (Smith et al. 2017 measured the
    # first of these epochs).
    'sn2005ip': [
        ('5-11 GHz, 10.2-12.0 yr',
         dict(t_min=10.2, t_max=12.1, nu_min=4.5, exclude_refs=('2017MNRAS',))),
    ],
    # Alberdi et al. (2006) MERLIN 5 GHz; 8.4 GHz VLA with the
    # background-subtracted values of Perez-Torres et al. (2009) where both
    # exist. The discovery epoch (near maximum) is excluded.
    'sn2000ft': [
        ('5 GHz 0.79-1.49 yr, 8.4 GHz 0.76-4.5 yr',
         dict(t_min=0.75, t_max=4.6, min_snr=2.0, nu_min=4.5,
              exclude_ids=('sn2000ft-016', 'sn2000ft-019'))),
        ('same, signal-to-noise ratio >= 3',
         dict(t_min=0.75, t_max=4.6, min_snr=3.0, nu_min=4.5,
              exclude_ids=('sn2000ft-016', 'sn2000ft-019'))),
    ],
    'sn2008fq': [
        ('6+10 GHz, 7.7-9.3 yr', dict(t_min=7.6, t_max=9.3, nu_min=4.5)),
    ],
    'ptf11iqb': [
        ('5-10 GHz, 4.5-6.4 yr', dict(t_min=4.5, t_max=6.4, nu_min=4.5)),
    ],
    # ---- others ---------------------------------------------------------
    # Chandra et al. (2019): Type Ib; each band after its maximum.
    'at2014ge': [
        ('2.5-24.5 GHz 0.29-0.84 yr; 1.4 GHz 0.57-2.6 yr; 0.61 GHz 0.79-2.6 yr',
         dict(t_min=0.28, t_max=2.6,
              bands=[B(2.4, 25, 0.28, 0.9), B(1.3, 1.6, 0.56, 2.6),
                     B(0.55, 0.7, 0.78, 2.6)])),
    ],
    # Romero-Canizales et al. (2014): the authors' host-corrected values for
    # the low-resolution epochs, VLBI values otherwise.
    'sn2010p': [
        ('5+8.5 GHz, 1.43-2.96 yr (host-corrected)',
         dict(t_min=1.4, t_max=3.0, nu_min=4.5, nu_max=9.0, min_snr=2.0,
              exclude_ids=('sn2010p-005', 'sn2010p-007', 'sn2010p-009',
                           'sn2010p-013', 'sn2010p-016', 'sn2010p-018',
                           'sn2010p-020'))),
        ('same, signal-to-noise ratio >= 3',
         dict(t_min=1.4, t_max=3.0, nu_min=4.5, nu_max=9.0, min_snr=3.0,
              exclude_ids=('sn2010p-005', 'sn2010p-007', 'sn2010p-009',
                           'sn2010p-013', 'sn2010p-016', 'sn2010p-018',
                           'sn2010p-020'))),
    ],
    # Bietenholz et al. (2021) machine-readable table (values from the Weiler
    # website): 8.46 GHz after its maximum of 2008 Apr 18, 4.86 GHz from its
    # first detection on Apr 25 (already declining).
    'sn2008bo': [
        ('4.9 GHz 0.079-0.16 yr, 8.5 GHz 0.060-0.10 yr',
         dict(t_min=0.059, t_max=0.17,
              bands=[B(4.5, 5.0, 0.078, 0.17), B(8.0, 9.0, 0.059, 0.17)])),
    ],
    # Baer-Way et al. (2025): the 10 and 15 GHz light curves are optically
    # thin at all VLA epochs (their section 4); the 5 GHz band turns over.
    'sn2020ywx': [
        ('nu >= 8 GHz, 1.05-3.3 yr', dict(t_min=1.0, t_max=3.4, nu_min=8.0)),
        ('nu >= 8 GHz, last two epochs, 2.5-3.3 yr', dict(t_min=2.4, t_max=3.4, nu_min=8.0)),
        ('nu >= 10 GHz, 1.05-3.3 yr', dict(t_min=1.0, t_max=3.4, nu_min=10.0)),
    ],
    # Baer-Way et al. (2025b): Type Ibn. Optically thick at 58 d, thin at the
    # four multi-frequency epochs (125-186 d). Each band enters after its own
    # maximum: 6-15 GHz after 125 d, 20 GHz after 139 d, 24-35 GHz after 165 d.
    # The decline steepens after 165 d and the source is undetected at 526 d
    # (window_ledger.py). Added in the third referee round.
    'sn2023fyq': [
        ('6-35 GHz, 0.38-0.51 yr, each band after its maximum',
         dict(t_min=0.36, t_max=0.52,
              bands=[B(5, 16, 0.36, 0.52), B(19, 21, 0.40, 0.52), B(23, 36, 0.47, 0.52)])),
        ('nu >= 15 GHz',
         dict(t_min=0.36, t_max=0.52, nu_min=15.0,
              bands=[B(5, 16, 0.36, 0.52), B(19, 21, 0.40, 0.52), B(23, 36, 0.47, 0.52)])),
        ('all bands at the four epochs 0.34-0.51 yr', dict(t_min=0.33, t_max=0.52)),
        ('last two epochs, 0.45-0.51 yr', dict(t_min=0.44, t_max=0.52)),
    ],
    # Srinivasaragavan et al. (2022): Type II-P.
    'sn2020qmp': [
        ('5-15 GHz, 0.14-0.37 yr', dict(t_min=0.13, t_max=0.38, nu_min=4.5,
                                        nu_max=16.0)),
    ],
}

# Display names, in table order (by explosion year).
EXT_NAMES = {
    'sn1981k': 'SN 1981K', 'sn1982aa': 'SN 1982aa', 'sn1983n': 'SN 1983N',
    'sn1984l': 'SN 1984L', 'sn1990b': 'SN 1990B', 'sn1995n': 'SN 1995N',
    'sn2000ft': 'SN 2000ft', 'sn2001em': 'SN 2001em', 'sn2002ap': 'SN 2002ap',
    'sn2004cc': 'SN 2004cc', 'sn2004dj': 'SN 2004dj', 'sn2004dk': 'SN 2004dk',
    'sn2004gq': 'SN 2004gq', 'sn2005ip': 'SN 2005ip', 'sn2005kd': 'SN 2005kd',
    'sn2007bg': 'SN 2007bg', 'sn2007gr': 'SN 2007gr', 'sn2007uy': 'SN 2007uy',
    'sn2008d': 'SN 2008D', 'sn2008ax': 'SN 2008ax', 'sn2008bo': 'SN 2008bo',
    'sn2008fq': 'SN 2008fq',
    'sn2010p': 'SN 2010P', 'sn2011ei': 'SN 2011ei', 'sn2011hs': 'SN 2011hs',
    'ptf11iqb': 'PTF11iqb', 'ptf11qcj': 'PTF11qcj', 'sn2012au': 'SN 2012au',
    'sn2012aw': 'SN 2012aw', 'at2014ge': 'AT 2014ge', 'sn2016x': 'SN 2016X',
    'sn2016coi': 'SN 2016coi', 'sn2016gkg': 'SN 2016gkg', 'sn2018ivc': 'SN 2018ivc',
    'sn2019oys': 'SN 2019oys', 'sn2020oi': 'SN 2020oi', 'sn2020qmp': 'SN 2020qmp', 'sn2020ywx': 'SN 2020ywx',
    'sn2023fyq': 'SN 2023fyq',
}
assert set(EXT_NAMES) == set(EXTENSION)
EXT_HEADLINE = {k: v[0][0] for k, v in EXTENSION.items()}

# One-sentence caption notes for the light-curve appendix (fig_lightcurves.py).
EXT_NOTES = {
    'sn1981k': 'The emission is optically thin from the first detection, and no maximum was observed.',
    'sn1982aa': 'The 1987 flare points at 20 cm and one discrepant 6-cm point are excluded. The explosion date is a model parameter of the source paper.',
    'sn1983n': 'Only the original monitoring series is used, since later papers re-list the same observations.',
    'sn1984l': 'All five published detections are fitted.',
    'sn1990b': 'The 20-cm band enters only after its maximum is reached.',
    'sn1995n': 'The fit starts where the source paper finds all bands optically thin.',
    'sn2000ft': 'The 5-GHz MERLIN and 8.4-GHz VLA series are not simultaneous. The discovery epoch near maximum is excluded.',
    'sn2001em': 'The decline of the delayed shell-interaction component is fitted, and the later second component is excluded.',
    'sn2002ap': 'Each band enters after its maximum, and fluxes below $3\\sigma$ are excluded.',
    'sn2004cc': 'The abrupt first decline is fitted. Each band enters after its own maximum, and the spectrum is not a single power law.',
    'sn2004dj': 'The fit starts after the cooling-steepened phase.',
    'sn2004dk': 'Only the first decline is fitted. The re-brightening after 2009 is a separate component.',
    'sn2004gq': 'The 1.4-GHz band is not past maximum and is excluded.',
    'sn2005ip': 'The radio maximum was not observed, and one reduction per epoch is used.',
    'sn2005kd': 'Five detections past maximum are fitted, each at 3--5$\\sigma$.',
    'sn2007bg': 'This is the third phase of a three-phase light curve, and the 8.5-GHz band is close to its maximum.',
    'sn2007gr': 'Only VLA measurements are used, and each band enters after its maximum.',
    'sn2007uy': 'Each band enters after its maximum, and fluxes below $3\\sigma$ are excluded.',
    'sn2008d': 'Each band enters after its maximum, and fluxes below $3\\sigma$ are excluded.',
    'sn2008ax': 'The bump near 0.15 yr is retained in the headline fit.',
    'sn2008fq': 'The radio maximum was not observed, and the emission is partly blended with the host.',
    'sn2010p': 'Host-corrected fluxes are used for the low-resolution epochs, and the arrays are mixed.',
    'sn2011ei': 'The fit follows the secondary maximum.',
    'sn2011hs': 'The 18-GHz band, which drops faster than a power law, is excluded.',
    'ptf11iqb': 'Three epochs are fitted, with a change of array configuration and of band centre between the first and the later two.',
    'ptf11qcj': 'The decline of the second radio peak is fitted.',
    'sn2012au': 'The early decline is fitted, and the re-brightened emission after 7 yr is excluded.',
    'sn2012aw': 'The fit starts after the plateau-phase cooling episode.',
    'at2014ge': 'Each band enters after its maximum.',
    'sn2016x': 'Three epochs are fitted, and the lowest band enters after its maximum.',
    'sn2016coi': 'Only points on the optically thin side of the published spectral peak are fitted.',
    'sn2016gkg': 'Each band enters after its maximum, and one epoch with inconsistent date and age in the source table is excluded.',
    'sn2018ivc': 'The millimetre bands before the re-brightening are fitted.',
    'sn2019oys': 'Ages are counted from the first optical detection because the explosion date is unknown.',
    'sn2020oi': 'The VLA bands are fitted in the regime that the source papers identify as free of cooling and host contamination.',
    'sn2020qmp': 'Four epochs are fitted.',
    'sn2023fyq': 'Each band enters after its maximum. The decline steepens after 0.45 yr, and the source is undetected at 1.44 yr.',
    'sn2020ywx': 'Three VLA epochs are fitted, and the bands below 8 GHz are still turning over.',
    'sn2008bo': 'The 4.9-GHz band is declining from its first detection.',
}
assert set(EXT_NOTES) == set(EXTENSION)
