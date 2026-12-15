# REPORT_A — group A (historical radio supernovae)

Method note for all objects in this group: most source papers are 1980s–1990s
ApJ/AJ articles available only as ADS page scans
(`https://articles.adsabs.harvard.edu/pdf/<bibcode>`); no machine-readable
tables exist for them. Each such table was rendered from the ADS PDF at
200–220 dpi and read by eye from the image; at that resolution the digits are
unambiguous unless stated otherwise below.

---

## SN 1981K (NGC 4258)

**Verdict: ELIGIBLE.** (a) detections at 20 cm and 6 cm; (b) both bands are
already declining/optically thin at first detection, with 20 cm detections at
21 epochs and 6 cm detections at 26 epochs, all post-maximum (the maximum
itself was not observed); (c) errors quoted for every detection.

- Type: not classified optically; assigned Type II (IIL-like) from its radio
  properties by Van Dyk et al. 1992. Host NGC 4258 (M106). Distance 6.8 Mpc
  (Tully 1988, as quoted in Van Dyk et al. 1992 Table 5).
- Adopted t0 = 1981-07-31 (15 d before the assumed optical maximum of
  1981 Aug 15; Weiler et al. 1986 Table 7 footnote; kept by Van Dyk et al.
  1992). Van Dyk et al. state the fit is insensitive to it; their allowed
  range for t0 is 1975 Jul 27 – 1982 Jan 13.

### Sources
1. `1992ApJ...396..195V` — Van Dyk, Weiler, Sramek & Panagia 1992, ApJ 396,
   195, doi:10.1086/171709. **Table 3** (new 20/6 cm fluxes 1985 Mar – 1990
   May, incl. footnote b 2 cm limits). Read from
   https://articles.adsabs.harvard.edu/pdf/1992ApJ...396..195V
2. `1986ApJ...301..790W` — Weiler, Sramek, Panagia, van der Hulst & Salvati
   1986, ApJ 301, 790, doi:10.1086/163944. **Table 7** (1981 May – 1984 Nov,
   including the WSRT/VLA points of van der Hulst et al. 1983 and Hummel et
   al. 1983). Read from https://articles.adsabs.harvard.edu/pdf/1986ApJ...301..790W

### Data
55 rows (47 detections, 8 upper limits). Frequencies: 1.465/1.490 GHz
(20 cm; Weiler 1986 / Van Dyk 1992 respectively), 4.885/4.860 GHz (6 cm),
14.94 GHz (two 2 cm limits). Ages −0.21 yr (pre-explosion WSRT limit) to
8.83 yr; detections 0.46–8.83 yr.

Errors: Van Dyk et al. 1992 eq. (1): sigma_f^2 = (0.05 S)^2 + sigma_0^2
(5 per cent plus map rms) — already included in the tabulated errors.
Weiler et al. 1986 errors likewise include calibration terms ("incorporated
into the measurement error estimates listed in the tables"). Van Dyk et al.
had to inflate errors to a minimum of 15 per cent to reach chi2_red ~ 1; that
inflation is NOT in the table and not in the CSV.

### Optical-depth / light-curve statements in the sources
- No turn-on observed. Spectral index 20–6 cm scatters about −0.8 at all
  epochs with no steepening trend; the authors conclude the source "has been
  optically thin since first detection" and set tau ≡ 0 (K2 < 1.5e5 upper
  limit only).
- Decline described as "regular ... albeit with some small, short-term
  fluctuations about the general trend". No break/rebrightening claimed.
  (By eye, the 6 cm points 1986 Sep – 1988 Mar, 0.52–0.69 mJy, sit above the
  1985–86 and 1988–90 levels of 0.3–0.4 mJy; the last three 20–6 cm spectral
  indices flatten to −0.49, −0.44 — the paper does not comment beyond
  "fluctuations".)
- Host contamination: at 20 cm in C and D configurations (and at 6 cm in D at
  late times) the NGC 4258 disc confuses the SN; only 3-sigma limits are given
  at those epochs. Detections come from mixed configurations (A through D);
  the early 20 cm points are WSRT 21 cm (lower resolution, same disc
  confusion risk) — treat 1982 Aug–Oct WSRT points with caution.

### Published fit (Van Dyk et al. 1992 Table 4; S ∝ nu^alpha t^beta, tau = 0)
alpha = −0.74 (range −0.18 to −1.06); beta = −0.50 (−0.46 to −0.56);
K1 = 19 (12–25). Earlier fit on the 1982–84 data only (Weiler et al. 1986):
alpha = −0.91 ± 0.07, beta = −0.73 ± 0.06, K1 = 73 ± 6.

### Suggested fit window
All detections at both bands, ages 0.46–8.83 yr (20 cm and 6 cm
simultaneously available from 1983 May 4, age 1.76 yr). Reason: optically
thin throughout per the authors; no observed maximum. A conservative variant
uses only the VLA dual-band epochs (age ≥ 1.76 yr) to avoid the WSRT
points with approximate dates.

### Caveats / not obtained
- The four 20 cm points of 1982 Jan–Oct and the 1981 May limit carry only a
  month in Weiler et al. 1986 Table 7 ("1982 Jan", "~150 d"); the CSV adopts
  day 15 of the month and flags it in `notes`. The original papers
  (van der Hulst et al. 1983, Nature 306, 566, doi:10.1038/306566a0; Hummel et
  al. 1983 IAUC 3803) were not opened (no ADS scan of the Nature paper).
- A "1974–1979" pre-explosion limit S(20 cm) < 0.25 mJy (Table 7) has no date
  and is NOT in the CSV.
- Source typos handled: Table 7 prints "1982 Sep 17" for the row with day 763
  (between 1983 May 4 and 1983 Nov 4) — entered as 1983-09-17. Table 7 prints
  "1983 Nov 4" with day 821, which would be Nov 14; printed date kept and
  flagged. Van Dyk Table 3 gives 1985 Jun 28 where their Table 2 gives Jun 29.
- 2 cm frequency is not stated in Van Dyk et al. 1992; 14.94 GHz assumed
  (limits only).
- Spot-checked against a 200 dpi re-render of Van Dyk Table 3: rows
  1986 Sep 25 (1.44±0.34, 0.69±0.09), 1988 Dec 29 (0.67±0.11, 0.30±0.06),
  1990 May 29 (0.69±0.10, 0.41±0.05); and against Weiler Table 7 at 220 dpi:
  1984 Feb 12 (1.6±0.1, 0.53±0.07), 1984 Nov 16 (1.4±0.1, 0.47±0.07). All
  agree.

---

## SN 1983N (NGC 5236 = M83)

**Verdict: ELIGIBLE.** (a) detections at 6 cm and 20 cm (2 cm: limits only);
(b) 6 cm: maximum observed 1983 Jul 28 (18.5 mJy), followed by 12 later
detection epochs; 20 cm: 7 detection epochs (1983 Dec 15 – 1984 May 13), all
declining and all after the 6 cm peak (the 20 cm maximum itself was not
observed; first 20 cm point is at day 170); (c) errors quoted, rule stated.

- Type: "peculiar Type I" / "Type I_SL" in the source papers (now known as
  the prototype Type Ib). Not relativistic. Host M83, distance "~7 Mpc"
  (Sramek et al. 1984 Table 1).
- Adopted t0 = 1983-06-29 (Sramek et al. 1984: 18 d before optical maximum of
  1983 Jul 17; "to within an error of approximately ±1 day" from the
  free-free absorbed first two 6 cm points; Weiler et al. 1986 Table 9:
  18 ± 1 d before maximum).

### Sources
1. `1984ApJ...285L..59S` — Sramek, Panagia & Weiler 1984, ApJ 285, L59,
   doi:10.1086/184365. **Table 2**. Read from
   https://articles.adsabs.harvard.edu/pdf/1984ApJ...285L..59S
2. `1986ApJ...301..790W` — Weiler et al. 1986, ApJ 301, 790,
   doi:10.1086/163944. **Table 8** (reprints Sramek Table 2 and adds 1984 May
   13, Aug 12, Nov 16; gives VLA configurations). Same URL as above.
3. `1985ApJ...293..400C` — Cowan & Branch 1985, ApJ 293, 400,
   doi:10.1086/163246. **Table 1**, source epsilon (20 cm on 1983 Dec 15, 6 cm
   on 1984 Mar 13; all fluxes ±0.1 mJy). Read from
   https://articles.adsabs.harvard.edu/pdf/1985ApJ...293..400C

### Data
64 rows (48 detection rows, 16 limit rows; includes the late M83-survey rows
listed in the addendum below). The first 52 rows are heavily duplicated
as the brief requires: every Sramek 1984 row is repeated from Weiler 1986
(identical values), and the two Cowan & Branch points appear three times
(their own paper gives 4.2±0.1 and 0.6±0.1; Sramek/Weiler quote 4.2±0.2 and
0.64±0.10). UNIQUE observations: 6 cm — 14 detections + 2 limits; 20 cm —
7 detections; 2 cm — 3 limits. Frequencies 1.465, 4.885, 15.0 GHz (values
stated in Weiler et al. 1986 §II; Sramek et al. say "6 cm (5 GHz)");
Cowan & Branch rows entered as 1.5 GHz (stated) and 4.9 GHz (6 cm, exact
value not stated). Ages 0.019–1.387 yr (7–505 d) for the monitoring data and
up to 15.34 yr for the late survey limits; age_yr uses the decimal UT
day printed in the tables.

Addendum — later M83 survey papers that re-measure the two Cowan & Branch
observations and give late upper limits (12 extra rows):
4. `1994ApJ...434..128C` — Cowan, Roberts & Branch 1994, ApJ 434, 128,
   doi:10.1086/174710, **Table 2** (source epsilon): re-measured 4.4 ± 0.15
   (20 cm, 1983 Dec 15) and 0.52 ± 0.05 mJy (6 cm, 1984 Mar 13); 3-sigma
   limits < 0.22 mJy (20 cm, 1992 Jan 4) and < 0.09 mJy (6 cm, 1990 Oct 14).
   ADS scan, https://articles.adsabs.harvard.edu/pdf/1994ApJ...434..128C.
   (Table 1 of that paper prints the first-epoch dates as "1983 Mar 15" and
   "1984 Dec 13" — months transposed; Cowan & Branch 1985, Eck et al. 1998
   and Maddox et al. 2006 all give 1983 Dec 15 / 1984 Mar 13–15.)
5. `2006AJ....132..310M` — Maddox, Cowan, Kilgard, Lacey, Prestwich, Stockdale
   & Wolfing 2006, AJ 132, 310, doi:10.1086/505024, **Table 2** (source 5):
   4.58 ± 0.20 (20 cm) and 1.30 ± 0.12 mJy (6 cm) from the original 1983–84
   maps, plus generic 3-sigma map limits for 1990 and 1998. arXiv TeX source
   https://arxiv.org/e-print/astro-ph/0603850. NOTE the 6 cm value 1.30 is
   2–2.5 times the 0.52–0.64 mJy that three other analyses give for the same
   observation; treat it as unreliable (flagged DISCREPANT in the CSV).
6. `2006AJ....131..889S` — Stockdale, Maddox, Cowan, Prestwich, Kilgard &
   Immler 2006, AJ 131, 889, doi:10.1086/499401, **Table 1**: 1998 limits
   ≤ 0.15 mJy (20 cm) and ≤ 0.12 mJy (6 cm). arXiv TeX source
   https://arxiv.org/e-print/astro-ph/0511202.
Russell et al. 2020 (MNRAS 495, 479) report a non-detection in 2011–2017 ATCA
data without a numerical limit (not in the CSV).
For a fit, use ONE row per observation (the Weiler et al. 1986 set is the
natural choice) — the CSV as delivered would otherwise triple-count the 1983
Dec 15 and 1984 Mar 13 points.

Errors: Sramek et al.: sigma = [sigma_rms^2 + (0.05 S)^2]^(1/2), already in
the tabulated values. Upper limits are 3 sigma.

### Optical-depth / light-curve statements in the sources
- 6 cm: rise from 2.0 mJy (Jul 6, day 7) to the observed maximum 18.5 mJy
  (Jul 28, day 29); model peak is between those two points (Fig. 7 of Weiler
  et al. shows the model peak near day ~15). Sramek et al. derive free-free
  optical depths tau = 4.56 ± 0.22 (Jul 6) and 0.16 ± 0.03 (Jul 28), tau ∝
  t^(−2.45±0.13): the Jul 28 point is still mildly absorbed; later 6 cm
  points are optically thin. External thermal (free-free) absorption model.
- 20 cm: first observed at day 170, already declining; spectral index
  20–6 cm ≈ −1.0 to −1.2 at days 177–250 (optically thin), −0.74 ± 0.4 at
  day 319.
- Published fits: Sramek et al. 1984: S6 = 4263 (t−t0)^(−1.595) e^(−tau),
  i.e. beta = −1.595 ± 0.070, alpha = −1.04 ± 0.11 (mean 20–6 cm). Weiler et
  al. 1986 Table 9 (four-parameter Chevalier-model fit, beta = −3+alpha−delta):
  K1 = (4.4 ± 0.6)e3, alpha = −1.03 ± 0.06, beta = −1.59 ± 0.08,
  delta = −2.44 ± 0.05, K2 = (5.3 ± 0.3)e2.
- Late behaviour: no break is claimed in the text read, but the tabulated
  6 cm points at days 250–319 (0.63, 0.64, 0.76, 0.8 mJy) are flat/rising and
  lie above the power-law model in Weiler et al. Fig. 7, while the next two
  epochs are 3-sigma limits < 0.9 (D config, day 410) and < 0.2 mJy (A config,
  day 506); by 1990–92 the source is < 0.09 mJy (6 cm) and < 0.22 mJy (20 cm)
  (Cowan et al. 1994). Sramek et al. note the 20 cm decline exponent "is poorly
  determined". M83 disc emission may contaminate the B/C- and C-configuration
  points (not stated by the authors; inferred from the config pattern — flag
  only).

### Suggested fit window
6 cm: 1983 Aug 11.9 – 1984 Feb 12 (days 44–228; excludes the mildly absorbed
Jul 28 point and, optionally, the flat day 250–319 points); 20 cm: all seven
epochs, days 170–319. A joint two-band window in which both bands have data is
days 170–319 (age 0.47–0.87 yr). Published comparison: beta = −1.59 ± 0.08,
alpha = −1.03 ± 0.06, so −1.5(1+alpha_pos) = −3.05 with alpha_pos = 1.03.

### Caveats / not obtained
- Weiler et al. 1986 Table 8 prints "1983 Sep 19.7" for the day-95 row; this
  is a typo for Oct 19.7 (Sramek Table 2 and the day count agree); entered as
  1983-10-19 in both sets.
- Sramek Table 2 lists no configuration (rows carry instrument `VLA`).
- Spot-checked on 220 dpi re-render of Weiler Table 8 and on the Sramek
  Table 2 page: 1983 Jul 28.0 (18.5±1.0), 1984 Jan 7.5 (3.7±0.3; 1.2±0.2),
  1984 May 13.1 (2.0±0.15; 0.8±0.15) — agree.

---

## SN 1984L (NGC 991)

**Verdict: ELIGIBLE, but only just (the minimum the rule allows).**
(a) detections at 6 cm and 20 cm; (b) 6 cm detected at 3 epochs and 20 cm at
2 epochs, all in the declining phase (no rise was observed; the authors state
"the thermal free-free absorption effects were very small by the time the
first radio observations were made"), i.e. exactly 5 post-maximum detections;
(c) errors quoted. NOTE: this passes only if the first detection at each band
is counted as post-maximum (the maximum was not observed). If the first point
per band is not counted, clause (b) fails (6 cm: 2, 20 cm: 1). The 20 cm
decline rests on two points and the 6 cm decline on one D-configuration point
(disc-confused, 26 per cent error) plus two A-configuration points that are
equal within errors.

- Type: "Type I peculiar, subluminous (I_SL)" = Type Ib. Not relativistic.
  Host NGC 991; distance 12.4 Mpc (H0 = 100) / ~24 Mpc (H0 = 50) (Table 1).
- t0 = 1984-08-12 (assumed by Panagia et al.: 18 d before optical maximum
  ~1984 Aug 30, by analogy with SN 1983N; not measured).

### Source
`1986ApJ...300L..55P` — Panagia, Sramek & Weiler 1986, ApJ 300, L55,
doi:10.1086/184602. **Table 2**. Read from
https://articles.adsabs.harvard.edu/pdf/1986ApJ...300L..55P (ADS scan with
OCR text layer; values confirmed on the page image). Weiler et al. 1986 (ApJ
301, 790, §III g) confirms "only five significant data points were obtained
(three at 6 cm and two at 20 cm)" and gives no additional data.

### Data
5 rows, all detections; 4.885 GHz (3) and 1.465 GHz (2); ages 0.140–0.537 yr
(days 51–196). Errors include a 5 per cent calibration term (20 per cent for
the D-configuration epoch 1984 Oct 2 because of NGC 991 disc confusion).

### Source statements
- No turn-on observed; K2 (free-free) "remains poorly determined".
- Published fits (Table 3): tau = 0 fit: alpha = −1.01 ± 0.17,
  beta = −1.44 ± 0.31, log K1 = 2.36 ± 0.62; Chevalier-model fit:
  alpha = −1.01 ± 0.17, beta = −1.48 ± 0.33, delta = −2.54 ± 0.36.
- Contamination: disc emission of NGC 991 confuses the D-configuration point;
  the SN lies projected on an H II region (Wheeler & Levreault 1985, as cited
  in the paper).

### Suggested fit window
All five points (days 51–196). There is no freedom to choose a window.

### Caveats
- Table 1 of the paper quotes the maximum observed 6 cm flux as 0.7 ± 0.12 mJy
  whereas Table 2 gives 0.7 ± 0.18 for the same point; Table 2 value used.
- Spot-checked all five rows against the page image (Table 2) — agree.

---

## SN 1990B (NGC 4568)

**Verdict: ELIGIBLE.** (a) detections at 20, 6 and 3.6 cm (2 cm: limits
only); (b) 6 cm: observed maximum 1990 Feb 18 (1.04 mJy), then 6 later
detections; 20 cm: observed maximum 1990 Mar 7 (1.48 mJy), then 4 later
detections; 3.6 cm: declining from the first detection (Feb 6), 7 detections;
(c) errors quoted with stated rule.

- Type Ic ("helium-poor Type Ib"). Not relativistic. Host NGC 4568, distance
  16.8 Mpc (Tully 1988, H0 = 75; Table 1; Table 8 rounds to 17 Mpc).
- t0 = 1989-12-15 (adopted by the authors: 35 d before the estimated optical
  maximum 1990 Jan 18 ± 1 week; chosen by scanning trial explosion dates for
  minimum chi2; quoted range 1989 Nov 29 – 1989 Dec 26). Model-dependent.

### Source
`1993ApJ...409..162V` — Van Dyk, Sramek, Weiler & Panagia 1993, ApJ 409, 162,
doi:10.1086/172652. **Table 5**. Read from
https://articles.adsabs.harvard.edu/pdf/1993ApJ...409..162V (scan; table
re-read at 210 dpi).

### Data
32 rows: 23 detections, 9 upper limits. Frequencies 1.490, 4.860, 8.440,
14.940 GHz (stated in §3). Ages 0.131–0.819 yr (days 48–299 after t0);
detections 0.145–0.537 yr. Errors: sigma_f^2 = (0.05 S)^2 + sigma_0^2
(already in the table). The authors state these "almost certainly represent
the complete data set".

### Optical-depth / light-curve statements in the source
- Model: nonthermal emission with external free-free absorption
  (tau ∝ nu^−2.1 t^delta, delta ≡ alpha − beta − 3). Fit (Table 7):
  K1 = 198 (158–240), alpha = −1.12 (−1.04 to −1.19), beta = −1.27 (−1.24 to
  −1.31), K2 = 1.48e4 ((0.98–2.25)e4), delta = −2.85; chi2_red ≈ 1.1.
- Peak times: 6 cm maximum at ~38 ± 14 d after explosion (§6.3; i.e. before
  the first usable 6 cm point at day 60); observed 6 cm maximum Feb 18
  (day 65) is only marginally above Feb 13. 20 cm: rises Feb 13 → Mar 7
  (observed maximum at day 82), then declines. 3.6 cm: optically thin from
  first detection (day 53).
- Spectral indices (Table 6): alpha(20–6) goes +0.17 (Feb 13), −0.20, −0.33,
  −0.59, −0.56, −0.73 (Apr 26), −1.21 (May 29), −0.97 (Jun 29) — the 20 cm
  band is still partially absorbed through at least April; alpha(6–3.6) is
  −1.1 to −1.3 from Feb 18 onward (−1.82 ± 0.34 on Feb 13). The authors say
  all indices "asymptotically approach a common negative value of alpha ~ −1.2
  by ~200 days after explosion".
- Anomaly noted by the authors: the 3.6 cm point of 1990 Feb 13 (0.37 mJy)
  lies > 2 sigma below the model.
- Contamination/resolution: A-array data resolve out the NGC 4568 disc, no
  background subtraction needed. In D array (Feb 1) the SN could not be
  separated from the nucleus (crude limits only); in B, B/C, C arrays
  (Aug–Oct) the 20 cm disc emission gave only 3-sigma limits. No late
  break/rebrightening reported; monitoring ended 1990 Oct.

### Suggested fit window
6 cm and 3.6 cm: 1990 Feb 18/26 – Jun 29 (ages 0.18–0.54 yr; 3.6 cm ends
Apr 26). 20 cm: Mar 14 – Jun 29 (4 points), with the caveat that the 20 cm
band is still partly absorbed until ~May (its decline is shallower than the
optically thin one); a strictly optically thin joint window is 6 + 3.6 cm from
Feb 26 to Apr 26 plus 20 cm from May 29. Published comparison: beta = −1.27,
alpha = −1.12.

### Caveats
- §1 mentions the IAUC 4979 discovery flux of "1.0 mJy" at 20 cm on 1990
  Feb 13; Table 5 lists 0.83 ± 0.11 for that date (re-reduction); only the
  Table 5 value is in the CSV.
- The Feb 1 limits (< 13.5, < 4.9, < 1.65 mJy) are "crude" (footnote b), no
  sigma level stated.
- Spot-checked at 210 dpi: 1990 Feb 18 (1.32±0.12; 1.04±0.08; 0.56±0.06;
  <0.54), 1990 Apr 26 (1.18±0.15; 0.50±0.07; 0.25±0.04), 1990 Jun 29
  (0.85±0.19; 0.27±0.06) — agree.

---

## SN 1986E (NGC 4302)

**Verdict: NOT ELIGIBLE — fails clause (a)** (and therefore (b)): there is a
single detection in total, 0.304 ± 0.034 mJy at 4.860 GHz on 1986 Dec 5 (VLA
C); everything else is a 3-sigma upper limit (6 limits at 4.860 GHz, 3 at
1.425 GHz, 1986 Apr 30 – 1995 Dec 4, the last two from Eck et al. 1996).
Not transcribed.

- Type IIL; host NGC 4302, 16.8 Mpc (Tully 1988); reference date 1986 Apr 13
  (optical discovery), model t0 assumed 30 d earlier.
- Source: `1997ApJ...482L..61M` — Montes, Van Dyk, Weiler, Sramek & Panagia
  1997, ApJ 482, L61, doi:10.1086/310694; Table 1 read from the arXiv TeX
  source (https://arxiv.org/e-print/astro-ph/9703200). The authors' "fit"
  assumes alpha ≡ −0.65 and gives only beta < −1.03.

---

## SN 1982aa (= Mrk 297A, in Mrk 297 = NGC 6052)

**Verdict: ELIGIBLE.** (a) detections at 20, 6, 3.6 and 2 cm; (b) 6 cm:
observed maximum 12.2 mJy (1982 Apr 23) followed by 7 later detections
(8 with Lonsdale et al.); 20 cm: observed maximum 14.0 mJy (1983 Nov 15)
followed by 6 later detections (8 with Lonsdale et al.); (c) rms errors quoted
(one point without error).

- Type: unknown — no optical SN was seen; radio-only supernova. Yin argues
  Type II from luminosity and lifetime; decay rate "intermediate between"
  Ib and II. Most radio-luminous SN known at the time (peak 6 cm luminosity
  950e26 erg/s/Hz per Yin Table 5). Not flagged relativistic by anyone.
  Host Mrk 297 (NGC 6052, Arp 209), distance 64 Mpc (H0 = 75).
- t0 = 1979-08-16 ± 35 d — NOT an observed explosion date: it is a free
  parameter of Yin's Chevalier-model fit (Table 4). The name "1982aa" refers
  to the radio discovery epoch.

### Sources
1. `1994ApJ...420..152Y` — Yin 1994, ApJ 420, 152, doi:10.1086/173548.
   **Table 3** (all 21 VLA measurements 1980 Jan – 1992 Apr; includes one
   20 cm value from Hummel et al. 1987 and one derived from Condon et al.
   1990 visibilities). Read from
   https://articles.adsabs.harvard.edu/pdf/1994ApJ...420..152Y (220 dpi).
2. `1992ApJ...391..629L` — Lonsdale, Lonsdale & Smith 1992, ApJ 391, 629,
   doi:10.1086/171377. **Table 2** (VLA peak flux densities: Stine's 1987
   Aug 9 / Nov 21 data reanalysed, and new 1991 Aug 10 data). Read from
   https://articles.adsabs.harvard.edu/pdf/1992ApJ...391..629L (200 dpi).

### Data
26 rows, all detections (21 Yin + 5 Lonsdale). 20 cm: 11 rows; 6 cm: 11;
3.6 cm: 3; 2 cm: 2 (1980 Sep 17 and 1992 Apr 16). Ages 0.41–12.67 yr from the
fitted t0. IMPORTANT: neither paper states observing frequencies, only
wavelengths (20, 6, 3.6, 2 cm); the CSV carries nominal 1.49, 4.86, 8.44,
14.94 GHz and says so in every row.

Errors: Yin's parentheses are "estimated rms uncertainties" only — no
calibration term is included or stated (some are 1–2 per cent of the flux,
e.g. 11.5(0.1), 2.8(0.05)); a systematic term will be needed. The 1983 Nov 15
20 cm value (14.0, from Hummel et al. 1987) has no error.

### Optical-depth / light-curve statements in the sources
- Yin fits Chevalier's (1982) model with external free-free absorption to all
  21 points simultaneously (Table 4): t0 = 1979 Aug 16 ± 35 d; t20 (time of
  unit free-free optical depth at 20 cm) = 876 ± 83 d; gamma = 2.52 ± 0.02
  (so alpha = (1−gamma)/2 = −0.76); m = 0.83 (n = 8 fixed);
  beta = −(gamma+5−6m)/2 = −1.26 ± 0.07 (Table 6, §4.4).
- Peak times: 6 cm peak at ~440 d after explosion (Table 5; the peak flux is
  from the fit — the observed points are 4.2 mJy at day 149 and 12.2 mJy at
  day 981, so the 6 cm maximum itself is not sampled); "Maximum flux density
  occurs first at the shortest wavelength". 20 cm: 6.8 mJy (day 581), 14.0
  (day 1552), then decline; tau_20 = 1 at day 876.
- Spectral index 20–6 cm: declines from ~+0.8 to negative in < 1000 d, then
  "took more than 10 yr ... to reach −0.75"; Yin's Fig. 5 uses interpolated
  6 cm values for 1981/1983.
- Short-term variations (important for a decline fit): the 20 cm flux jumped
  to 10.9 ± 0.6 mJy on 1987 Jul 24 between 6.4 (1986 Jul) and 5.7 (1987 Nov);
  Lonsdale et al. give 9.0 ± 1.0: on 1987 Aug 9. A second increase (~20–30
  per cent at 20 and 6 cm) occurred in 1991 (5.6 vs 4.7 mJy at 20 cm). Yin
  attributes these to refractive interstellar scintillation (source lies
  behind the North Polar Spur), "although optical-depth effects (intrinsic
  variations) cannot be excluded"; he compares them with the SN 1979C
  modulations. Lonsdale et al.'s 6 cm value of 5.1 ± 0.5 mJy on 1987 Nov 21
  is nearly twice Yin's 2.7–2.8 mJy of 1987 Jul/Oct; Yin states his data "did
  not show this increase" and suggests a ~4 month delay between bands.
- Contamination: Mrk 297A sits on bright extended emission of the galaxy
  (the NE component contributed about half, 3.2 mJy, of the region's flux in
  1987 Jan). Yin used only projected spacings > 25 000 wavelengths at all
  epochs to suppress it; beam sizes range 0.4–6 arcsec across configurations
  (theta columns of Table 3), so C/B-configuration points (e.g. 1987 Jan 7,
  1987 Nov 15, 1990 Nov 2, 1992 Jan 6) may retain host emission. Yin also
  mentions a possible second, much weaker SN to the NE of Mrk 297A (flux
  increase in 1990, back to 1986 level by 1991 Jul). VLBI (Lonsdale et al.
  Table 3) recovers S_corr ≈ 5.0 mJy (VLBI correlated flux; not in the
  CSV).

### Suggested fit window
6 cm: 1986 Jul 27 – 1992 Jan 6 (ages 6.9–12.4 yr; 7 Yin points; 1982 Apr 23
may be added as the observed maximum but the true peak is unsampled).
20 cm: 1986 Jul 27 – 1992 Jan 6 as well (the 1983 Nov point has no error and
is the observed maximum); consider excluding or down-weighting 1987 Jul 24 /
Aug 9 (flare/scintillation) and treating Lonsdale's 1987 Nov 21 6 cm point as
discrepant. 3.6 cm has only 1991–92 points (no decline measurable); 2 cm has
one early (rising/peak) and one late point. Published comparison:
beta = −1.26 ± 0.07, alpha ≈ −0.76 (model) / −0.75 (late observed).

### Caveats
- t0 is model-fitted, ±35 d (and correlated with the other parameters).
- Table 3 config for 1980 Sep 17 is "CnD"; Table 1 of the same paper says
  "DnC".
- Earlier papers with the first measurements (Heeschen, Heidmann & Yin 1983,
  ApJ 267, L73; Yin & Heeschen 1991, Nature 354, 130; Hummel et al. 1987;
  Condon et al. 1990; Stine 1989 thesis) were NOT opened; their Mrk 297A
  values are taken as re-reduced/compiled in Yin's Table 3 and Lonsdale's
  Table 2. No post-1992 photometry was searched for systematically.
- Spot-checked at 220 dpi: 1982 Apr 23 (12.2(0.2)), 1987 Jul 24 (10.9(0.6);
  2.7(0.2)), 1992 Jan 6 (4.7(0.3); 1.9(0.1); 1.2(0.1)) — agree.

---

## SN 1968D (NGC 6946)

**Verdict: NOT ELIGIBLE — fails clause (b).** Published photometry amounts to
a single epoch at each of two frequencies: 0.20 ± 0.03 mJy at 6 cm (4.860 GHz,
VLA-A, 1994 Apr 26) and 0.62 ± 0.04 mJy at 21 cm (1.425 GHz, VLA-A, sum of
1994 Apr 2, 21, 26), alpha = −0.92 ± 0.13, quoted in the text of the paper
(no table). No time dependence can be measured. Not transcribed.

- Type II; host NGC 6946, 5.5 Mpc (Tully 1988, as adopted in the paper);
  age ~26 yr at detection.
- Source: `1995ApJ...443L..77H` — Hyman, Van Dyk, Weiler & Sramek 1995, ApJ
  443, L77, doi:10.1086/187840; read from
  https://articles.adsabs.harvard.edu/pdf/1995ApJ...443L..77H.
  The paper also mentions an earlier "0.65 mJy" 20 cm source in maps summed
  over years of SN 1980K monitoring (degraded by bandwidth smearing; IAUC
  6045) — not a dated epoch.
- A web search for later multi-epoch radio photometry of SN 1968D found
  none (not exhaustive).

---

## SN 1950B (NGC 5236 = M83)

**Verdict: ELIGIBLE BY THE LETTER of the rule, but scientifically doubtful —
flag for a decision.** (a) detections at 20 cm, 6 cm/5.5 GHz (and one at
9 GHz); (b) at an age of 33–67 yr everything is post-maximum; unique
observations: 20 cm at 4 epochs (1983 Dec, 1990 Jun, 1992 Jan, 1998 Jun),
6 cm/5.5 GHz at 6 epochs (1984 Mar, 1990 Oct, 1998 Oct, 2011, 2015, 2017),
9 GHz at 1 epoch (2011), i.e. 11 unique detections; (c) errors quoted.
BUT the "declining phase" wording of clause (b) is only weakly satisfied:
the source is flat or non-monotonic rather than cleanly declining (see
below), the SN lies in an H II region complex that the authors say dominates
or contaminates the flux, different analyses of the same observation differ
by up to 45 per cent, and the SN–radio-source identification rests on a
±10 arcsec optical position.

- Type: unknown; "tentatively"/"likely" Type II on the basis of its radio
  luminosity (Stockdale et al. 2006: "no reliable spectrum or optical light
  curve"). Host M83; distances used: 4.7 Mpc (Cowan et al. 1994), 4.5 Mpc
  (Stockdale et al. 2006), 4.1 Mpc (Eck et al. 1998).
- t0 = 1950-07-01 ADOPTED BY ME (mid-year of the designation). None of the
  papers opened gives the discovery/explosion date; the error (≤ 0.5 yr) is
  ≤ 1.5 per cent of the age. Replace if a proper date is wanted.

### Sources (all tables read from arXiv TeX unless noted)
1. `1985ApJ...293..400C` — Cowan & Branch 1985, ApJ 293, 400,
   doi:10.1086/163246, Table 1 (source gamma). ADS scan (190 dpi).
2. `1994ApJ...434..128C` — Cowan, Roberts & Branch 1994, ApJ 434, 128,
   doi:10.1086/174710, Table 2 (SN 1950B = gamma; 1983–84 re-measured and
   1990–92). ADS scan (200 dpi, rotated table).
3. `2006AJ....131..889S` — Stockdale et al. 2006, AJ 131, 889,
   doi:10.1086/499401, Table 1 (1998 and re-reduced "1990–1992").
   https://arxiv.org/e-print/astro-ph/0511202
4. `2006AJ....132..310M` — Maddox et al. 2006, AJ 132, 310,
   doi:10.1086/505024, Table 2 (source 11; 1983–84, 1990, 1998).
   https://arxiv.org/e-print/astro-ph/0603850
5. `2014ApJS..212...21L` — Long et al. 2014, ApJS 212, 21,
   doi:10.1088/0067-0049/212/2/21, Table 2 (ATCA source A024; 2011 Apr; 5.5
   and 9 GHz). https://arxiv.org/e-print/1404.3218
6. `2020MNRAS.495..479R` — Russell, White, Long, Blair, Soria & Winkler 2020,
   MNRAS 495, 479, doi:10.1093/mnras/staa1177, table "Radio flux densities of
   the M83 historical SNe" (5.5 GHz peak flux 2011, 2015, 2017).
   https://arxiv.org/e-print/2004.13200

### Data
21 rows, all detections, 10 distinct observations (many observations appear
2–3 times from different re-reductions; `notes` say `same obs as ...`).
Frequencies 1.446–1.515 GHz, 4.848–4.9 GHz, 5.5 GHz, 9.0 GHz. Ages
33.46–67.39 yr. Per-observation summary (mJy):
- 20 cm: 1983 Dec 15: 0.8±0.1 / 0.7±0.08 / 0.70±0.17; 1990 Jun 30: 0.54±0.08;
  1992 Jan 4: 0.72±0.04 (Cowan 1994) vs 0.52±0.05 (Stockdale re-reduction);
  1998 Jun: 0.53±0.07 / 0.50±0.05.
- 6 cm: 1984 Mar 13: 0.5±0.1 / 0.36±0.04 / 0.43±0.06; 1990 Oct 14: 0.37±0.03
  (Cowan 1994) vs 0.54±0.05 (Maddox) vs 0.49±0.04 (Stockdale); 1998 Oct:
  0.50±0.04 / 0.47±0.04.
- 5.5 GHz ATCA: 2011: 0.34±0.02 (Long, aperture) / 0.32±0.02 (Russell, peak);
  2015: 0.31±0.01; 2017: 0.33±0.025. 9 GHz: 2011: 0.20±0.03.
Errors are fit/rms errors; no calibration term stated. Russell et al. also
reprint the Maddox 6 cm values (labelled "1984–1985"); those reprints are not
duplicated in the CSV.

### Source statements
- Cowan et al. 1994: fluxes "have not varied significantly" 1983–1992
  (+1 ± 8 per cent at 20 cm); alpha = −0.57 ± 0.08 (nonthermal).
- Stockdale et al. 2006: 1998 spectrum flat, alpha = −0.05 ± 0.13 (same in
  their re-reduction of 1990–92); "no significant changes"; the emission "is
  likely already at or below the level of the thermal emission from an
  intervening H II region"; flux "flattened".
- Maddox et al. 2006: "flux has remained relatively constant across the 1990
  to 1998 epochs ... supernova has faded below the level of the local H II
  regions"; "complex region of emission".
- Russell et al. 2020: "generally faded over time, though source confusion
  (between diffuse emission associated with the H II region and the
  interaction of the SN shock with its surroundings) limits the quantitative
  assessment of its decline"; two epochs brighter than the previous one
  "possibly due to the differing observational setups and varying amounts of
  H II region contamination being sampled". Russell et al. also warn that
  their 5.5–9 GHz spectral indices are unreliable (resolution effects). The
  2011 Long et al. fluxes (0.34 at 5.5, 0.20 at 9 GHz) would give a steep
  index, the opposite of the flat VLA 1998 spectrum — another sign that
  beam/resolution systematics dominate.
- Resolution differs strongly: VLA maps ~3.5 arcsec beams; ATCA 6 km arrays
  ~1.5–3 arcsec, 2017 in a more compact 1.5 km array. No published beta.

### Suggested fit window
If used at all: 6 cm/5.5 GHz from 1984 to 2017 and 20 cm from 1983 to 1998,
one value per observation, with a large systematic floor (the scatter between
re-reductions, ~30–45 per cent). The decline is not significantly detected at
either band within the VLA era; only the VLA→ATCA step (0.5 → 0.32 mJy) shows
fading, and that step coincides with a change of instrument and resolution.
My recommendation: do not use for a b measurement.

### Caveats
- Stockdale et al. Table 1 prints RA 13h36m52.08s for SN 1950B whereas Maddox
  (52.92s) and Long (52.92s) agree with the Cowan 1994 position — probably a
  typo in Stockdale; the fluxes are consistent with the same source.
- Stockdale's "1990–1992" column does not restate dates; I assigned 20 cm →
  1992 Jan 4 and 6 cm → 1990 Oct 14 from Cowan et al. 1994 (it could be the
  1990 Jun 30 20 cm data instead).
- Not opened: Eck et al. 2002 (ApJ 573, 306), Cowan & Branch 1982.
- Spot-checked: Cowan 1994 Table 2 row "SN 1950B (gamma)" on the rotated
  200 dpi image (0.7±0.08; 0.36±0.04; 0.72±0.04; 0.37±0.03); Maddox source 11
  and Russell table rows re-read in the TeX — agree.

---

## SN 1923A (NGC 5236 = M83)

**Verdict: ELIGIBLE BY THE LETTER, but I recommend exclusion — flag for a
decision.** (a) detections at 6 cm/5.5 GHz and (disputed) at 20 cm;
(b) unique observations with a claimed detection: 6 cm/5.5 GHz at 6 epochs
(1984 Mar [Eck only], 1990 Oct, 1998 Oct, 2011, 2015, 2017); 20 cm at
2 epochs (1992 Jan 4 and 1998 Jun) — but EACH of the two 20 cm detections is
contradicted by another analysis of the same data (1992: Cowan et al. 1994
give a 3-sigma limit < 0.2 mJy where Eck et al. 1998 report 0.30 ± 0.05 and
Stockdale et al. 2006 report 0.17 ± 0.05; 1998: Maddox et al. report
0.22 ± 0.06 where Stockdale et al. report ≤ 0.15); 9 GHz: one 2.5-sigma
value (2011). (c) errors quoted. Clause (b) is thus met only if 3–4 sigma,
mutually inconsistent 20 cm values are accepted.

- Type: "tentatively designated as a sub-luminous Type II-P" (Eck et al.
  1998, citing Patat et al. 1994 and Schaefer 1996). Host M83 (4.1–4.7 Mpc
  as above).
- t0 = 1923-05-15, inferred from the ages in Eck et al. 1998 Table 2 (60.6 yr
  at 1983 Dec 15, 68.6 yr at 1992 Jan 4 → outburst ≈ 1923.4, i.e. May 1923);
  no explicit date is printed in the papers opened.

### Sources
1. `1998ApJ...508..664E` — Eck, Roberts, Cowan & Branch 1998, ApJ 508, 664,
   doi:10.1086/306459, Table 2 (western source "SN 1923A?": 20 cm < 0.57
   [1983], 6 cm 0.19 ± 0.05 [1984], 6 cm 0.093 ± 0.03 [1990], 20 cm
   0.30 ± 0.05 [1992]). https://arxiv.org/e-print/astro-ph/9805300
2. `1994ApJ...434..128C` — Cowan et al. 1994, Table 3 / §3.1.7 (3-sigma
   limit < 0.2 mJy at 20 cm). ADS scan.
3. `2006AJ....131..889S` — Stockdale et al. 2006, Table 1.
4. `2006AJ....132..310M` — Maddox et al. 2006, Table 2 (source 53) and the
   generic 3-sigma map limits in the text.
5. `2014ApJS..212...21L` — Long et al. 2014, Table 2 (A096, "SN1923A? (See
   text)": 0.05 ± 0.02 at 5.5 and 0.05 ± 0.02 mJy at 9 GHz).
6. `2020MNRAS.495..479R` — Russell et al. 2020, historical-SNe table
   (5.5 GHz peak: 0.115 ± 0.02, 0.078 ± 0.008, 0.105 ± 0.015 mJy/beam in 2011,
   2015, 2017).
(URLs and DOIs as in the SN 1950B section.)

### Data
20 rows: 14 detection rows, 6 limits; 9 distinct observations. Ages
60.59–94.52 yr.

### Source statements / problems
- Identification is uncertain: the optical position is poorly known; Eck et
  al. find TWO sources 3.5 arcsec apart (western 0.30/0.093 mJy, eastern
  0.29/0.13 mJy at 20/6 cm) and "cannot exclude the possibility that either
  source may be SN 1923A"; Long et al. 2014 and Russell et al. 2020 identify
  it with ATCA source A096, 1.6–2 arcsec east of their reconstructed
  position, "probably seen". An optical H II region (Rumstay & Kaufman
  no. 59) coincides; Maddox et al.: "It is possible that we are detecting
  emission from both objects". Russell: "in a confused H II region".
- Same-observation discrepancies: 6 cm 1990 Oct 14 = 0.093 ± 0.03 (Eck),
  0.21 ± 0.03 (Stockdale), 0.28 ± 0.04 (Maddox) — a factor of 3; 2011
  5.5 GHz = 0.05 ± 0.02 (Long, aperture) vs 0.115 ± 0.02 (Russell, peak).
- Spectral index: −1.0 ± 0.30 (Eck, non-simultaneous 1990/1992);
  +0.18 ± 0.33 (1990–92) and ≥ +0.28 (1998) in Stockdale et al., who
  conclude the spectrum is flat and the SN has "flattened as [it begins] to
  fade below detectable limits".
- Published decay index: Eck et al. beta(6 cm) = −6.9 ± 4.0 (western source,
  from 0.19 → 0.093 mJy between 1984 and 1990; eastern −4.7 ± 3.3) — two
  points, not usable. Russell et al.: "fading steadily over time, from 0.28
  mJy/beam in 1990 to ~0.10 in our 2017 data" (mixes VLA 3.65 arcsec and ATCA
  beams).

### Suggested fit window
None recommended. If forced: 6 cm/5.5 GHz 1990–2017 from one consistent
series (Maddox 1990, 1998 + Russell 2011–2017); there is no usable 20 cm
decline, so alpha and b cannot both be measured reliably.

### Caveats
- Cowan & Branch 1985's source delta ("near SN 1923A", 0.9/0.7 mJy) is a
  different source ~20 arcsec away (Cowan et al. 1994 §3.1.4) and is NOT in
  the CSV.
- Spot-checked in the TeX: Eck Table 2 (0.19 ± 0.05; 0.093 ± 0.03;
  0.30 ± 0.05; < 0.57), Maddox source 53, Russell table column SN1923A.

---

## SN 1961V (NGC 1058)

**Verdict: NOT ELIGIBLE — fails clause (b):** two epochs at each of two
bands gives only 4 post-maximum detections in total (< 5), and the two
low-frequency epochs are at different frequencies (1.5 GHz in 1984, 1.67 GHz
in 1999). Not transcribed. (Its nature is also disputed — LBV super-outburst
vs. genuine SN.)

Published values, for reference (Stockdale et al. 2001 Table 1, peak flux
density in mJy/beam, read from the arXiv TeX): 20 cm (VLA-A, 1984 Nov 15)
0.229 ± 0.020; 6 cm (VLA-B, 1986 Aug 13) 0.135 ± 0.013; 18 cm (1.67 GHz,
VLA-A phased, 1999 Sep 14) 0.147 ± 0.026; 6 cm (4.89 GHz, VLA-B, 2000 Jan 21
and 25) 0.063 ± 0.008. Spectral index −0.44 ± 0.15 (1984/86) and
−0.79 ± 0.23 (1999/2000). Published decay indices: beta(20 cm) =
−0.69 ± 0.23, beta(6 cm) = −1.75 ± 0.16 (two points each). A second
non-thermal source lies within 0.9 arcsec (0.040 ± 0.008 mJy/beam at 6 cm,
0.082 ± 0.026 at 20 cm) and a "western source" SNR 2.6 arcsec away, so the
field is confused. Errors are map rms only. Distance 9.3 Mpc.

- Sources: `2001AJ....122..283S` — Stockdale, Rupen, Cowan, Chu & Jones 2001,
  AJ 122, 283, doi:10.1086/321136, Table 1
  (https://arxiv.org/e-print/astro-ph/0104235); `2004AJ....127.2850C` — Chu,
  Gruendl, Stockdale, Rupen, Cowan & Teare 2004, AJ 127, 2850,
  doi:10.1086/383556 (https://arxiv.org/e-print/astro-ph/0402473): no new
  flux — a VLBA non-detection (map rms 0.030 mJy/beam) simultaneous with the
  1999 VLA 18 cm point, which it re-quotes.
- Not opened: Branch & Cowan 1985 (ApJ 297, L33) and Cowan, Henry & Branch
  1988 (ApJ 329, 116), the original reductions of the 1984/1986 data;
  Stockdale et al. say their re-measurements agree with them within errors.
  These are the same two observations, so they would not change the count.

---

## Eligible objects known to me that are not in the existing 18 and not in my candidate list

None identified from the papers opened in this session. (Seen in passing in
Russell et al. 2020: B12-174a in M83, an unobserved SN < 100 yr old with a
6 cm/5.5 GHz series 0.75 → 0.23 mJy over 1984–2017, but it has no explosion
date, no type and a single frequency series in that table — not eligible as
it stands.)

## Summary table

| object | verdict | deciding clause | rows | distinct obs. |
|---|---|---|---|---|
| SN 1981K | eligible | — | 55 | 55 |
| SN 1983N | eligible | — | 64 | about 32 (heavy duplication) |
| SN 1984L | eligible (bare minimum: 3 + 2 detections) | (b) just met | 5 | 5 |
| SN 1990B | eligible | — | 32 | 32 |
| SN 1986E | not eligible | (a): one detection | 0 | — |
| SN 1982aa | eligible (t0 model-fitted; frequencies nominal) | — | 26 | 26 |
| SN 1968D | not eligible | (b): one epoch per band | 0 | — |
| SN 1950B | eligible by the letter; H II-confused, not cleanly declining | (b) weak | 21 | 10 |
| SN 1923A | eligible by the letter; identification and 20 cm detections disputed | (b) weak | 20 | 9 |
| SN 1961V | not eligible | (b): 4 detections | 0 | — |
