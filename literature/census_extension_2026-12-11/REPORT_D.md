# REPORT group D (Type II-P / II-L and related)

## SN 2004dj

- **Verdict: ELIGIBLE.** (a) detections at 0.61, 1.06, 1.39/1.425, 4.86/4.99, 8.46, 14.94, 22.46 GHz; (b) 4.86/4.99 GHz and 8.46 GHz both decline from the first observations (~day 38 onward; ~35 and ~15 post-maximum detections), and 1.4 GHz declines after ~day 93 (>= 9 detections); (c) every detection has a quoted error.
- Type II-P, host NGC 2403, D = 3.47 Mpc adopted by Nayana et al. (Vinko et al. 2006); 3.1 Mpc (Freedman et al. 2001) also quoted.
- **t0 = 2004-06-28.0 UT** (adopted by Nayana et al. from Chugai et al. 2007; uncertain by ~ +-20 d: other estimates June 10 +-21, June 13, June 30 +-20; SN discovered ~1 month after explosion on 2004 Jul 31).
- **Source:** 2018ApJ...863..163N; Nayana A. J., Chandra P., Ray A. K., 2018, ApJ, 863, 163 (DOI 10.3847/1538-4357/aad17a; volume/page/DOI confirmed via Crossref). Table 1 (four parts), read from the arXiv LaTeX source https://arxiv.org/e-print/1808.00283 (v1, file ms-new.tex). The journal version was not compared with the arXiv source.
  - Beswick et al. 2005 (2005ApJ...623L..21B, ApJ 623, L21, DOI 10.1086/430049; arXiv astro-ph/0503180) was opened: it has NO flux table (light curve only as a figure; text gives 1.8 mJy first detection and ~0.9+-0.4 mJy plateau). The 20 MERLIN 4.99 GHz rows in the CSV are the values tabulated in Nayana et al. Table 1 ("Beswick et al. (2005) and personal communication with Megan Argo"), with reference set to the Nayana bibcode. Argo et al. 2005 (arXiv astro-ph/0505487, MERLIN monitoring proceedings) also has no table.
- **Rows: 113** (80 detections, 33 upper limits). Frequencies 0.244, 0.325, 0.61, 1.06, 1.39, 1.425, 1.46, 4.86-4.99, 8.44/8.46, 14.94, 22.46, 43.32 GHz. Age 0.095-12.36 yr (days 35-4513).
- Table peculiarities recorded in notes: the published "Age" column is consistently 0.76 d smaller than (date - June 28.00); CSV ages are recomputed from the dates. A few rows have a published age inconsistent with their date by ~1 d (flagged in notes; e.g. 2005 Jan 01.00 at 1.06 GHz listed with age 187.24 d next to 186.24 d for 1.39 GHz the same date). Two rows commented out in the LaTeX source (2005 Mar 15 1.06 GHz; 2007 May 15 0.614 GHz; a 15 GHz Cambridge point) were NOT transcribed. Limits are as published; the figure caption calls them 3 sigma (they are ~2.5-3 x the listed rms). Errors on VLA/GMRT detections are larger than the map rms, i.e. they apparently already include a calibration term (the paper does not state the rule). MERLIN errors are a uniform 0.3 mJy (0.2-0.4 late).
- **Optically thin phase (paper):** "All the light curves except the 1.4 and 1.06 GHz light curves are in the optically thin phase" from the start of the data. 5 GHz peak assumed 1.8 mJy at ~day 38 (first MERLIN detection, Beswick et al.); 1.4 GHz peaks ~day 93 at 1.78 mJy. FFA and SSA fits are both acceptable (chi2_red 1.78 and 1.51); FFA favoured from velocity arguments. **Spectral index between 4.86 and 8.46 GHz steepens to <= -1 from ~day 50 to ~150** (dip around day 75), attributed to inverse-Compton cooling with a cooling break near 5 GHz; so alpha is time dependent in the early thin phase. No late rebrightening reported; source fades below detection at 5 and 8 GHz after ~day 350 and at 1.4 GHz after day 1579.
- **Published fit:** FFA model alpha = -0.92+-0.05, beta = -1.13+-0.06 (F ∝ nu^alpha t^beta); SSA model p = 2.87+-0.10, m = 0.97+-0.01.
- **Suggested fit window:** 4.86/4.99 and 8.46 GHz at ages >= ~0.16 yr (day >= 58, after the flat 5 GHz maximum around days 38-55) to ~0.96 yr (last detections day 350); add 1.4 GHz (1.39 + 1.425) only at ages >= 0.45 yr (day >= 163; peak ~day 93, plateau through day 148) out to 4.32 yr. Caveat: the cooling-steepened 5-8 GHz index during days 50-150 means a single alpha is a poor description there; a conservative window is day >= 150.
- **Spot-checked** against the LaTeX table: 2004-11-30 4.86 GHz 0.435+-0.059; 2008-10-24 1.425 GHz 0.228+-0.077; 2004-08-12 1.39 GHz 0.39+-0.17 (all agree).
- Not obtained: the original MERLIN flux table of Beswick et al. (never published as a table); journal-version table not cross-checked.

## SN 2004et

- **Verdict: NOT ELIGIBLE - clause (b) fails** (and effectively (a)/(c) for the monitoring data): the multi-frequency VLA/MERLIN light curves exist only as figures. No CSV written.
- Type II-P, host NGC 6946, D = 5.5 Mpc (Marti-Vidal et al.); t0 = 2004-09-22.0 (Marti-Vidal et al., following Yamaoka et al.).
- Papers opened this session and what they contain:
  - Marti-Vidal et al. 2007, A&A 470, 1071, DOI 10.1051/0004-6361:20077522 (2007A&A...470.1071M; arXiv 0705.3853 LaTeX source): single epoch 2005 Feb 20 (day 151), VLA 8.4 GHz total flux 1.23+-0.07 mJy (VLBI recovers 0.87 mJy). Quotes a 5 GHz peak of 2.45+-0.08 mJy on day 66+-6 (from the Kelley/Stockdale model fit) and Argo et al.'s ~2.5 mJy in early Nov 2004. No light-curve table.
  - Misra et al. 2007, MNRAS 381, 280, DOI 10.1111/j.1365-2966.2007.12258.x (arXiv 0707.3485 source): single GMRT epoch 2005 Jan 02, 1.39 GHz, 1.24+-0.24 mJy.
  - Argo et al. 2005 (MERLIN proceedings, arXiv astro-ph/0505487): 5 GHz MERLIN+VLA light curve only as a figure; text values: MERLIN 1.658 GHz 1.8+-0.2 mJy (Feb 2005), VLA 1.425 GHz 1.5+-0.1 mJy (Apr 2005).
  - Kelley et al. 2007 (arXiv 0708.1180) and Stockdale et al. 2007 (arXiv 0708.1182), AIP conf. proc.: the full VLA multi-frequency light curve of SN 2004et is shown only as a figure; Stockdale et al. Table 1 gives the fitted Weiler-model parameters alpha = -1.05, beta = -0.60, K1 = 43, K2 = 0 (no errors).
  - IAUC 8415 (Stockdale et al. 2004; seen only through a search-result summary, not opened): 2004 Oct 5 VLA 22.46 GHz ~1.33 mJy and 8.46 GHz ~0.34 mJy (rising phase).
- Tabulated/explicit post-maximum detections therefore amount to one point each at 8.4, 1.39, 1.658 and 1.425 GHz: no frequency has two post-maximum epochs. The VLA monitoring data (Stockdale/Weiler group) appear never to have been published as a table.

## SN 2012aw

- **Verdict: ELIGIBLE.** (a) detections at ~3, 5-5.5, 8.5-9, 21, 32 and 1.3 GHz; (b) post-maximum detections: 21 GHz (peak 0.31 mJy on Mar 30) 5 epochs; 9 GHz (peak 0.51 mJy Apr 8) 6 epochs; 5.5 GHz (peak 0.57 mJy Apr 16) 5 epochs; 3 GHz (peak 0.71 mJy May 8) 3 epochs; (c) an r.m.s. is quoted for every row.
- Type II-P, host M95 (NGC 3351), D = 10 Mpc (paper).
- **t0 = 2012-03-16.1 UT** (Yadav et al. Table 1 caption; constrained to +-1.6 d between non-detection Mar 15.27 and first detection Mar 16.9; their best radio fit prefers Mar 15.3).
- **Source:** 2014ApJ...782...30Y; Yadav N., Ray A., Chakraborti S., Stockdale C., Chandra P., Smith R., Roy R., Bose S., Dwarkadas V., Sutaria F., Pooley D., 2014, ApJ, 782, 30, DOI 10.1088/0004-637X/782/1/30. Table 1, read from the arXiv LaTeX source https://arxiv.org/e-print/1311.3568 (v2, SN2012aw.tex).
- **Rows: 35** (33 detections, 2 upper limits). Frequencies 1.3 (GMRT), 1.5, 2.9-3.2, 5.0-5.5, 8.5-9.0, 20.8-21.2, 32.0 GHz. Age 0.022-0.501 yr (days 8-183).
- Fluxes are published in microJy and were converted to mJy (exact division by 1000). **Errors are image r.m.s. only** ("The errors reported on the flux are obtained by using the image statistics from the region surrounding the source"): no flux-scale calibration term is included; the paper states none. The 1.5 GHz limit (<150 microJy, rms 50) is 3 x rms; the 32 GHz limit is labelled 4 sigma. VLA configuration is not given in the table (instrument = JVLA). One published age (Apr 01.31, 16.00 d) is inconsistent with its date by 0.2 d; CSV ages are from dates.
- **Optically thin phase (paper):** SSA(+FFA) models; 5 GHz peak 0.52-0.61 mJy at t_p = 24-29 d; t_ff(5 GHz) ~ 16 d; 3 GHz peak 0.58 mJy at 50.9 d (SSA fit, m = 0.97, gamma fixed 3.1). **X/C and K/X band spectral indices are steeper than -1 between ~20 and 60 d**, interpreted as inverse-Compton cooling during the optical plateau; the C/S index "slowly approaches the optically thin value". chi2_red of all models is poor (6.5-10). No rebrightening or host contamination discussed. Simple no-cooling fits give m = 1.1 (unphysical), the reason the cooling model was introduced.
- **Published values:** no (alpha, beta) pair of the Weiler form is quoted; electron index gamma = 3.1-3.2 (alpha = -1.05 to -1.1), m = 0.97-0.99.
- **Suggested fit window:** age >= 0.175 yr (day >= 64) to 0.367 yr (day 134) at 3.2, 5.5 and 9 GHz (3 epochs each: May 19, Jun 27, Jul 28; every band past maximum; after the plateau-phase cooling episode of days 20-60), optionally adding 21 GHz at day 64. A wider window for 5.5/9/21 GHz alone is day >= 37 (Apr 22), but those epochs are affected by the cooling-steepened spectrum and the 5.5 GHz curve is flat between days 24 and 53.
- **Spot-checked** against the LaTeX table: Jun 27 5.5 GHz 245+-15.9 microJy; Jul 28 8.9 GHz 126+-14.2; Apr 14 21.2 GHz 157+-12.2 (all agree).
- Not obtained: nothing missing; journal table not compared with arXiv v2 (v2 is the post-acceptance version by date, Jan 2014).

## SN 2016X

- **Verdict: ELIGIBLE** (marginal in time sampling: only 4 epochs). (a) detections in sub-bands from 4.8 to 25.2 GHz; (b) post-maximum detections at two or more epochs at 7.4 GHz (days 43.6, 75.9), at 8.4, 9.1, 9.9, 10.9 GHz (days 27.6, 43.6, 75.9 each), at ~15.4 GHz (15.3/15.4/15.4: three epochs) and at 22.0 GHz (days 21.6, 27.6, 43.6): > 15 post-maximum detections; (c) errors quoted with a stated rule.
- Type II-P, host UGC 08041, D = 15.2 Mpc (Tully-Fisher; adopted in the paper).
- **t0 = MJD 57405.92 +- 0.57 = 2016-01-18.92 UT** (Huang et al. 2018, as adopted by Ruiz-Carmona et al.).
- **Source:** 2022A&A...666A..82R; Ruiz-Carmona R., Sfaradi I., Horesh A., 2022, A&A, 666, A82, DOI 10.1051/0004-6361/202142024. Table 1, read from the arXiv LaTeX source https://arxiv.org/e-print/2205.11032 (v1).
- **Rows: 36** (35 detections, 1 upper limit). VLA C configuration, sub-band central frequencies 4.8, 7.4, 8.4, 9.1, 9.9, 10.9, 13.3-17.4, 18.8, 22.0, 23.6, 25.2 GHz (sub-band widths in notes; the sub-band layout differs between epochs at Ku and K band). Age 0.059-0.208 yr.
- Dates: Table 1 gives only days since explosion; the text gives the UT dates (Feb 9.50, Feb 15.47, Mar 2.56, Apr 3.84 2016), which were used for date_iso and age. **Internal inconsistency in the paper:** the text equates these to 21.58, 27.55, 43.54 and 75.42 d, but with t0 = MJD 57405.92 the last two dates give 43.64 and 75.92 d (flagged in notes; CSV ages follow the calendar dates, i.e. 0.1 and 0.5 d larger than the table labels +43.5 and +75.4). S-band (2-4 GHz) was observed at the last three epochs but no S-band flux is tabulated.
- Fluxes published in microJy, converted to mJy. **Error rule (table note):** fit error, image RMS and 10 per cent of the peak flux (calibration) added in quadrature - the calibration term is already included. The single limit is printed as "<90 +- 30" microJy (22 GHz, last epoch).
- **Optically thin phase (paper):** SSA spectral peak moves from 10.7 GHz (0.86 mJy) at 21.6 d to 7.8 GHz at 27.6 d, 5.0 GHz at 43.5 d and 2.9 GHz at 75.4 d (multi-epoch fit; R ∝ t^0.76, B ∝ t^-1.00). Optically thin spectral index (their beta) per epoch: -1.08+-0.15, -1.42+-0.15, -1.15+-0.10, -1.02+-0.13 (multi-epoch fit); single-epoch fits -1.26, -1.35, -1.25, -1.05. The steepening at the first three epochs is attributed to inverse-Compton cooling (nu_IC = 2.8-14.7 GHz); the index returns to ~ -1 at 75 d. FFA judged not dominant (their Section on free-free absorption). No temporal decline index is quoted; no late-time data, host contamination or resolved-out flux discussed.
- **Suggested fit window:** age 0.075-0.208 yr (the three epochs from day 27.6) at 8.4, 9.1, 9.9, 10.9, ~15.4 and 22.0 GHz (22 GHz is a limit at the last epoch), plus 7.4 GHz at the last two epochs only. 4.8 GHz has a single post-maximum point (peak at the day-43.6 epoch). With 2-3 epochs per frequency and a spectral index that changes between epochs because of cooling, b and alpha are only weakly constrained.
- **Spot-checked** against the LaTeX table: +43.5 d 4.8 GHz 537+-65 microJy; +75.4 d 9.9 GHz 165+-31; +27.6 d 22.0 GHz 233+-46 (all agree).
- Not obtained: journal table not compared with arXiv v1.

## SN 2017eaw

- **Verdict: NOT ELIGIBLE - clause (b) fails** (no post-maximum detection is published at any frequency). No CSV written.
- Type II-P, host NGC 6946, D ~ 5.5-5.86 Mpc; discovered 2017 May 14.24.
- No refereed paper with a radio flux table was found (web search; Szalai et al. 2019, arXiv 1903.09048, is optical/IR). Only Astronomer's Telegrams exist, all opened at https://www.astronomerstelegram.org/?read=N:
  - ATel 10394, 10413 (Bright/Mooley et al.): AMI-LA 15 GHz 5-sigma limits 0.45 mJy (May 15.02), 1.0 mJy (May 17.21), 0.6 mJy (May 20.18).
  - ATel 10421 (Argo et al.): e-MERLIN 5.1 GHz non-detection May 19/20, 3-sigma 65 microJy/beam.
  - ATel 10472 (Argo et al.): e-MERLIN 5.1 GHz detections 280 microJy (rms 25; May 29.55-30.33), 350 (rms 51; May 30.81-31.35), 427 (rms 23; Jun 1.71-2.33) - "the 5.1 GHz emission ... is increasing".
  - ATel 10534 (Nayana & Chandra): GMRT 1.39 GHz 230+-68 microJy on 2017 Jun 24.88 (earlier GMRT limit 114 microJy quoted from ATel 10388, not opened).
- All published detections are on the rise (5.1 GHz) or single-epoch (1.39 GHz); later e-MERLIN/GMRT/VLA monitoring has not been published in tabular form as far as could be found.

## SN 1999em

- **Verdict: NOT ELIGIBLE - clauses (b) and (c) fail on published tables.** No CSV written.
- Type II-P, host NGC 1637, D = 11.7 +- 1.0 Mpc (as listed in Nayana et al. 2018 Table 3); assumed explosion 1999 Oct 28 (Pooley et al.).
- Source opened: Pooley D. et al., 2002, ApJ, 572, 932, DOI 10.1086/340346 (2002ApJ...572..932P), arXiv astro-ph/0103196 LaTeX source. It contains **no radio flux table**: the text gives one value (0.190 mJy at 8.435 GHz on day 34, the first detection after 15 non-detections at days 4-19), says the SN "remained detectable at a similar flux density, near the sensitivity limit of the VLA, at 8.435, 4.885, and 1.465 GHz" on days 46, 60 and 70 and was not detected after day 70; the data are shown only in their Fig. 2. The promised detailed radio paper ("Lacey et al. 2002") does not appear to have been published.
- The authors themselves state "the radio light curves are not well defined because of the very low radio flux density ... the time of light curve peak and the early absorption process are also not well defined", so no declining phase is established even in the figure.

## SN 2002hh

- **Verdict: NOT ELIGIBLE - clause (b) fails.** No CSV written.
- Type II-P (heavily reddened), host NGC 6946, D ~ 5.5-5.9 Mpc; discovered 2002 Oct 31.1 (age ~2 d at discovery per Chevalier et al. 2006).
- No refereed flux table was found. Chevalier, Fransson & Nymark 2006 (ApJ 641, 1029; arXiv astro-ph/0509468, opened) cite only Stockdale et al. (2004, unpublished/circular) and Chandra et al. for the radio data. The VLA light curve appears only as a figure in Kelley et al. 2007 (arXiv 0708.1180, opened); fitted Weiler parameters without errors in Stockdale et al. 2007 (arXiv 0708.1182, opened): alpha = -1.10, beta = -0.58, K2 = 0.
- Explicit published fluxes located: IAUC 8041 (opened; Chandra, Ray & Bhatnagar): GMRT 1396.75 MHz 1.35+-0.17 mJy on 2002 Dec 27 and 3-sigma limit 0.42 mJy on Nov 30. IAUC 8572 (opened; Beswick et al.): VLA-B 0.35+-0.1 mJy at 4.860 GHz on 2003 Nov 14 and 1.6+-0.2 mJy at 1.425 GHz on 2005 Apr 16. A VLA detection on 2002 Nov 15.25 (0.60+-0.10 mJy at 22.485 GHz; 0.81+-0.08 mJy at 8.435 GHz; Stockdale et al., IAUC) is known to me only from a search-result summary - the circular itself was not opened.
- These give at most one post-maximum detection per frequency (and the two 1.4 GHz points, 1.35 mJy at day ~59 and 1.6 mJy at day ~899, do not even show a decline). No Bietenholz et al. flux table for SN 2002hh was found.

## SN 2013ej

- **Verdict: NOT ELIGIBLE - clause (a) fails (no published radio detection).** No CSV written.
- Type II-P/II-L, host M74 (NGC 628), D ~ 9.6-10 Mpc.
- Bose et al. 2015 (ApJ 806, 160; arXiv 1504.06207, LaTeX source opened and searched) contains no radio data at all. Nayana et al. 2018 (opened, Table 3) list SN 2013ej as "Not detected in radio". The only radio report found is ATel 5264 (Sokolovsky et al.; seen only via search summary): Medicina-Noto VLBI 6.7 GHz 5-sigma limit ~35 mJy on 2013 Jul 31.3.

## SN 1987A

- **Verdict: NOT TRANSCRIBED - eligibility could not be established from sources I could open.** A post-maximum declining phase exists (the 1987 prompt burst), and it was observed at four frequencies, but only the 843 MHz data are available to me as a table.
- Type II-pec, LMC, D ~ 50 kpc; t0 = 1987-02-23.32 UT (neutrino arrival; Ball et al. 2001 quote JD 2446849.82).
- What exists:
  - **Prompt burst, multi-frequency:** Turtle A. J. et al., 1987, Nature, 327, 38, DOI 10.1038/327038a0 (1987Natur.327...38T). Abstract (read from nature.com metadata): data at 0.843, 1.415, 2.29 and 8.41 GHz; "At frequencies around 1 GHz the peak flux density was about 150 mJy and occurred within four days of the supernova". **Full text is paywalled (redirect to login); I could not open it**, so I cannot say whether the 1.415/2.29/8.41 GHz points are tabulated with errors or only plotted (a secondary description says its figure plots the four frequencies; Ball et al. 1995 say Turtle et al. cover "843 MHz and other frequencies up to day 11"). The higher-frequency data span only about Feb 25/26 - Mar 5 1987.
  - **Prompt burst, 843 MHz, tabulated with errors:** Ball L., Campbell-Wilson D., Crawford D. F., Turtle A. J., 1995, ApJ, 453, 864, DOI 10.1086/176446 (1995ApJ...453..864B), Table 1 (237 MOST measurements 1987 Feb 25 - 1994 Sep 3), opened as the ADS page scan https://adsabs.harvard.edu/pdf/1995ApJ...453..864B. The scan is cleanly legible (rendered at 150 dpi). The prompt phase rises 67.88+-2.23 mJy (day 2.1) to a maximum 129.39+-3.98 mJy on 1987 Feb 27 (day 4.0) and then declines monotonically to ~1 mJy by day ~260 (roughly 40 post-maximum detections up to day ~200; consistent with zero from day ~300 to ~1140). Error rule (their eqs 1-2): sigma^2 = 0.58^2 + (0.02 S)^2 mJy for standard 23' fields, sigma^2 = 0.9^2 + (0.03 S)^2 for others; flux scale good to 5 per cent (not included); zero level uncertain by -0.2/+0.3 mJy. **Published decline index: -1.17 +- 0.01 between days 4 and 300 at 843 MHz.**
  - **Second phase (rising since mid-1990):** ruled out by the brief - flux increasing at all frequencies (843 MHz: 4 mJy in 1990 Jul to 73 mJy in 1994 Sep in the same table).
- Against the rule: with only the opened tables, clause (a)/(b) is met at one frequency (843 MHz) only. If the Turtle et al. Nature table/figure data at 1.415, 2.29 and 8.41 GHz can be obtained (journal access needed), the object would very probably pass (a)-(b) (decline at 843 MHz from day 4; the higher frequencies peaked earlier), subject to (c) for those bands. Caveats for use even then: the multi-frequency overlap lasts only ~10 days, and the prompt emission is from the shock in the blue-supergiant wind at very high velocity (>19000 km/s per Staveley-Smith et al. review), with SSA/FFA and possible Compton-cooling effects discussed in the literature (Storey & Manchester 1987; Chevalier & Fransson 1987; Kirk & Wassmann 1992).
- Not obtained: Turtle et al. 1987 full text; Storey & Manchester 1987 (Nature 329, 421), also paywalled, not attempted further. I did not transcribe the Ball et al. 843 MHz table because eligibility is not established; it can be transcribed from the legible scan (Table 1, journal pages 870-871) if wanted.

## SN 2023ixf

- **Verdict: NOT ELIGIBLE (as of the published tables found, Dec 2026) - clause (b) fails.** No CSV written.
- Type II (II-P/L with early dense CSM), host M101, D = 6.9 Mpc; first light MJD 60082.743-60082.83 (2023 May 18.74-18.83).
- Tables opened (arXiv LaTeX sources):
  - Nayana A. J. et al., 2025, ApJ, 985, 51, DOI 10.3847/1538-4357/adc2fb ("Dinosaur in a Haystack"; arXiv 2411.02647): VLA (2.5-25.5 GHz sub-bands; days 4, 29, 33, 57, 89, 166), GMRT (0.75, 1.25 GHz; days 3-165), NOEMA (84, 144 GHz; days 21-62). **Every VLA sub-band from 4.5 to 17.5 GHz is still rising at the last epoch** (e.g. 8.5 GHz: 51 -> 345 -> 1182 -> 1923 microJy at days 33/57/89/166; 17.5 GHz: 304 -> 549 -> 1110 -> 1279), and 18.5-25.5 GHz rises through day 89 (not observed at day 166). GMRT gives a single detection (1.25 GHz, 148+-31 microJy, day 165). NOEMA 84 GHz: 212+-55, 359+-62, 206+-64 microJy at days 23, 38, 62 (one point after the apparent 84 GHz maximum, at 2 sigma significance of decline).
  - Iwata Y. et al., 2025, ApJ, 978, 138, DOI 10.3847/1538-4357/ad9a62 (arXiv 2411.07542): JVN 6.9/8.4 GHz detections at days 152, 206, 270: 3.8+-1.0 / 3.6+-0.5, 5.9+-0.5 / 6.3+-1.2, 4.4+-0.4 / 2.8+-0.8 mJy (epoch averages); VERA/KVN 22 and 43 GHz upper limits only. They place the peak near day 206, so there is **one post-maximum epoch (day 270) at each of 6.9 and 8.4 GHz**. (Note the JVN day-152 fluxes are ~2x the VLA day-166 values at the same frequency; not reconciled in either paper as far as I read.)
  - Timmerman et al. 2024 (RNAAS 8, 311; arXiv 2412.14275): LOFAR non-detections only (not opened beyond the listing). arXiv 2508.11747 (late-time panchromatic paper; source searched) has no radio flux table.
- Post-maximum detections therefore total three (6.9 GHz, 8.4 GHz, 84 GHz), one epoch per frequency: no frequency has two post-maximum epochs. An arXiv listing search (abs:2023ixf with radio/VLA/VLBI/GMRT terms, sorted by date, through Aug 2026) and a web search found no later paper with tabulated radio fluxes. The object should become eligible once the >1 yr VLA/GMRT monitoring is published.

## Other eligible candidates not in my list (not transcribed; from memory, not verified this session)

- SN 2011ja (II-P, NGC 4945): Chakraborti et al. 2013, ApJ 774, 30 - ATCA multi-frequency epochs; may or may not reach 5 post-maximum detections.
- SN 2018ivc (II-L, NGC 1068): Maeda et al. 2023 (ApJ 942, 17 and ApJL 945, L3) - ALMA/VLA tables; note late rebrightening.

(SN 1981K and SN 2011ei, which I would otherwise have named, already have CSVs in this directory from other groups.)
