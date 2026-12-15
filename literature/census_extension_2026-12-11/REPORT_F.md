# REPORT_F: candidate list from the compilations, and transcription of the remaining eligible objects

Group F. All numbers in the CSV files were parsed by script from the arXiv LaTeX source of the primary papers (downloaded in this session), not typed by hand and not taken from memory or figures. Bibcodes were constructed from the journal reference / DOI returned by arXiv and were NOT checked against ADS (ADS was not reachable); volume and page of a few are from memory and flagged below.

## 1. Compilations used

| Key | Compilation | How read | Detected objects taken |
|---|---|---|---|
| B21 | Bietenholz, Bartel, Argo et al. 2021, ApJ 908, 75 (arXiv:2011.11737), Table 1 | arXiv LaTeX source | 294 SNe listed; 91 flagged detected (90 with Y, plus SN 1994I whose Y is missing in the source table although it has 39 measurements) |
| W00 | Weiler et al. 2002 ARA&A 40, 387 | **could not access** (annualreviews.org returned HTTP 403). Used instead the same group's table in Weiler et al. 2000 (arXiv:astro-ph/0002501, Table 1, read via ar5iv), which stops at SN 1998bw | 25 objects flagged DT or LC |
| CF06 | Chevalier & Fransson 2006, ApJ 651, 381 (arXiv:astro-ph/0607196), Table 1 | arXiv LaTeX source | 8 SNe Ib/c (1983N, 1984L, 1990B, 1994I, 2001ig, 2002ap, 2003L, 2003bg) |
| M25 | Matsuoka et al. 2025 (arXiv:2505.06609), Table 1 | arXiv LaTeX source | 32 SNe |
| S21 | Stroh et al. 2021 (arXiv:2106.09737), Table 1 | arXiv LaTeX source | 19 SNe detected in VLASS epoch 1 |
| Sf25 | Sfaradi et al. 2025, ApJ 979, 189 (arXiv:2501.14028; the AMI-LA sample), Tables 1 and 3 | machine-readable tables from content.cld.iop.org | 325 SNe listed; 70 flagged detected |

Union of detected objects: **111**. Already in the census: 19. Handled by other groups: 46. **Remaining: 46.**

Notes: (i) the census list in the task has 19 names (it includes SN 1998bw) while the brief lists 18; (ii) Sfaradi Table 3 has a row 'SN1996BC' that has no counterpart in their Table 1 (probably SN 1996cb); (iii) handled-list objects 1961V, 2018ivc, 2018ijp, 2023ixf, 2017hcc, 2006gy are not flagged as detected in any of the compilations I could read (2006gy is a non-detection in B21), so they do not appear in the table.

## 2. Full list of detected objects

Columns: type as given by the first compilation listing the object; 'compilations' = keys above; references = those the compilations cite for the fluxes (B21 citation keys, with the number of C/X-band points B21 used); n_freq and eligibility are my step-1 guesses for the remaining objects only (covered and handled objects were not assessed).

| SN | Type | Compilations | Status | Flux-table references | n_freq | Eligibility guess (step 1) | Outcome |
|---|---|---|---|---|---|---|---|
| 1923A | IIP | W00 | other group | see compilation | - | - | - |
| 1950B | II? | W00 | other group | see compilation | - | - | - |
| 1957D | II? | W00 | census | see compilation | - | - | - |
| 1965G | ? | S21 | REMAINING | Stroh+2021 Table 1 (VLASS 3 GHz; 2 epochs 7.7 and 7.8 mJy) | 1 | no | not examined further; single frequency (fails a) |
| 1968D | II | W00 | other group | see compilation | - | - | - |
| 1970G | IIL | W00 | census | see compilation | - | - | - |
| 1978K | II | W00 | census | see compilation | - | - | - |
| 1979C | IIL | B21,W00,Sf25 | census | Weiler+1986; Weiler+1991, Montes+2000 [B21 used 67 C/X-band points] | - | - | - |
| 1980K | IIb-L | B21,W00,Sf25 | census | Weiler+1992b; Montes+1998 [B21 used 69 C/X-band points] | - | - | - |
| 1981K | II | B21,W00,Sf25 | other group | Weiler+1986 [B21 used 30 C/X-band points] | - | - | - |
| 1982aa | ? | B21 | other group | Yin1994 [B21 used 11 C/X-band points] | - | - | - |
| 1983N | Ib | B21,W00,CF06,M25,Sf25 | other group | SramekPW1984 [B21 used 15 C/X-band points] | - | - | - |
| 1984L | Ib | B21,W00,CF06,Sf25 | other group | PanagiaSW1986 [B21 used 3 C/X-band points] | - | - | - |
| 1985L | IIL | B21,W00,Sf25 | REMAINING | Van Dyk et al. 1998 AJ 115 1103 (6 and 20 cm VLA) | 2? | unclear | could not access the primary paper (ADS page returned empty; not on arXiv); undecided |
| 1986E | IIL | B21,W00,Sf25 | other group | Montes+1997 [B21 used 7 C/X-band points] | - | - | - |
| 1986J | IIn | B21,W00,S21,Sf25 | census | WeilerPS1990; SN86J-1, SN86J-3 [B21 used 39 C/X-band points] | - | - | - |
| 1987A | IIf | B21,W00,M25 | other group | Turtle+1987 [B21 used 8 C/X-band points] | - | - | - |
| 1988Z | IIn | B21,W00,Sf25 | census | re-reduced archival data; vDyk+1993b, Williams+2002 [B21 used 26 C/X-band points] | - | - | - |
| 1990B | Ic | B21,W00,CF06,M25,Sf25 | other group | vDyk+1993a [B21 used 8 C/X-band points] | - | - | - |
| 1992ad | II | B21,W00,Sf25 | REMAINING | Van Dyk et al. IAUC 6378; B21 re-reduced archival data (B21 machine-readable table; one band) | 1-2? | unclear | no refereed flux table known; only circular plus B21 single-band re-reductions; not examined |
| 1993J | IIb | B21,W00,M25,Sf25 | census | SN93J-2 [B21 used 29 C/X-band points] | - | - | - |
| 1994I | Ic | B21,W00,CF06,M25,Sf25 | census | re-reduced archival data; Soderberg+2006b; Weiler+2011 [B21 used 39 C/X-band points] | - | - | - |
| 1995N | IIn | B21,W00,Sf25 | other group | Chandra+2009a [B21 used 18 C/X-band points] | - | - | - |
| 1996N | Ib | B21,W00 | REMAINING | Van Dyk et al. IAUC 6375; Soderberg+2006 (Ib/c sample); B21 re-reduced (3 points) | 1-2 | no | too few points (3 in B21) |
| 1996cb | IIb | B21,W00,Sf25 | REMAINING | Van Dyk et al. IAUC 6528; B21 re-reduced (3 points) | 1-2 | no | too few points |
| 1996cr | IIn: | B21,Sf25 | census | Bauer+2008 [B21 used 11 C/X-band points] | - | - | - |
| 1997X | Ib/c | B21,W00 | REMAINING | Soderberg+2006 (Ib/c sample); B21 re-reduced (3 points) | 1-2 | no | too few points |
| 1997eg | IIn | B21,Sf25 | other group | Lacey+1998 [B21 used 3 C/X-band points] | - | - | - |
| 1998S | IIn | B21,Sf25 | other group | re-reduced archival data; measurements retrieved from the website of the late Kurt W. Weiler; vDyk+IAUC7322 [B21 used 8 C/X-band points] | - | - | - |
| 1998bw | IcBL | B21,W00,Sf25 | census | Kulkarni+1998, WieringaKF1999 [B21 used 31 C/X-band points] | - | - | - |
| 1999em | IIP | B21,Sf25 | other group | re-reduced archival data; measurements retrieved from the website of the late Kurt W. Weiler; Lacey+IAUC7336 [B21 used 5 C/X-band points] | - | - | - |
| 1999gq | IIP | B21 | REMAINING | B21 re-reduced archival data (1 point) | 1 | no | single measurement |
| 2000ft | II | B21,Sf25 | other group | Alberdi+2006, Perez-Torres+2009b [B21 used 7 C/X-band points] | - | - | - |
| 2001B | Ib | B21 | REMAINING | Berger+2003; Soderberg+2006 (3 points) | 1 | no | too few points |
| 2001ci | Ic | B21 | REMAINING | Berger+2003; Soderberg+2006; B21 re-reduced (3 points) | 1 | no | too few points |
| 2001em | IIn | B21,Sf25 | other group | Schinzel+2009, interpolated between the measured 22~GHz and 5~GHz values; Stockdale+2004; SN2001em-1, SN2001em-2 [B21 used 8 C/X-band points] | - | - | - |
| 2001gd | IIb | B21,M25,Sf25 | census | Stockdale+2007, ChandraRB_IAUC7982 [B21 used 11 C/X-band points] | - | - | - |
| 2001ig | IIb | B21,CF06,M25,Sf25 | census | Ryder+2004 [B21 used 23 C/X-band points] | - | - | - |
| 2002ap | IcBL | B21,CF06,M25,Sf25 | other group | Soderberg+2006b; BergerKC2002 [B21 used 9 C/X-band points] | - | - | - |
| 2002cj | Ic | B21,Sf25 | REMAINING | Berger+2003 (1 point in B21; Sfaradi peak fit at 1.43 GHz) | 1-2 | no | too few points |
| 2002hh | II | B21 | other group | measurements retrieved from the website of the late Kurt W. Weiler; Beswick+IAUC8572 [B21 used 8 C/X-band points] | - | - | - |
| 2002hi | IIn | S21 | REMAINING | Stroh+2021 Table 1 (VLASS 3 GHz; 1 epoch) | 1 | no | single frequency and epoch |
| 2003L | Ic | B21,CF06,M25,Sf25 | census | Soderberg+2005 [B21 used 40 C/X-band points] | - | - | - |
| 2003bg | IcPecBL | B21,CF06,M25,S21,Sf25 | census | Soderberg+2006e [B21 used 41 C/X-band points] | - | - | - |
| 2003ed | II | B21,Sf25 | REMAINING | Stockdale et al. IAUC 8153; B21 re-reduced (4 points) | 1-2 | no | circular-level data only; too few points |
| 2004C | Ic | B21,S21,Sf25 | census | re-reduced archival data; SoderbergPhD2007 [B21 used 3 C/X-band points] | - | - | - |
| 2004cc | Ic | B21,M25,Sf25 | other group | WellonsSC2012 [B21 used 8 C/X-band points] | - | - | - |
| 2004dj | IIP | B21,M25,Sf25 | other group | NayanaCR2018 [B21 used 40 C/X-band points] | - | - | - |
| 2004dk | Ib | B21,M25,S21 | other group | WellonsSC2012 [B21 used 10 C/X-band points] | - | - | - |
| 2004et | IIP | B21,Sf25 | other group | measurements retrieved from the website of the late Kurt W. Weiler; Marti-Vidal+2007 [B21 used 19 C/X-band points] | - | - | - |
| 2004gq | Ib | B21,M25,Sf25 | other group | WellonsSC2012 [B21 used 21 C/X-band points] | - | - | - |
| 2005ha | ? | S21 | REMAINING | Stroh+2021 Table 1 (VLASS 3 GHz; 2 epochs) | 1 | no | single frequency |
| 2005ip | IIn | B21,Sf25 | other group | Smith+2017, and Charles Kilpatrick, private communication [B21 used 3 C/X-band points] | - | - | - |
| 2005kd | IIn | B21,Sf25 | other group | re-reduced archival data; measurements retrieved from the website of the late Kurt W. Weiler; ChandraS_ATel1182; Dwarkadas+2016 [B21 used 4 C/X-band points] | - | - | - |
| 2006aj | IcBL | B21 | REMAINING | Soderberg et al. 2006 Nature 442 1014 Table 1 (VLA 1.43/4.86/8.46/22.5 GHz; Ryle 15 GHz) | 4 (2 with >1 detection) | unclear | examined: NOT eligible (clause b); relativistic |
| 2006jd | IIn | B21,Sf25 | census | Chandra+2012a [B21 used 11 C/X-band points] | - | - | - |
| 2007C | Ib | B21,Sf25 | REMAINING | B21 re-reduced archival data (2 points) | 1 | no | too few points |
| 2007bg | IcBL | B21,M25 | other group | Salas+2013 [B21 used 18 C/X-band points] | - | - | - |
| 2007gr | Ib/c | B21,M25,Sf25 | other group | SN2007gr-Soderberg [B21 used 9 C/X-band points] | - | - | - |
| 2007uy | Ib | B21,M25,Sf25 | other group | vdHorst+2011, Roy+2013 [B21 used 16 C/X-band points] | - | - | - |
| 2008D | Ib | B21,M25,Sf25 | other group | SN2008D-Nature,SN2008D-VLBI [B21 used 21 C/X-band points] | - | - | - |
| 2008ax | IIb | B21,Sf25 | other group | measurements retrieved from the website of the late Kurt W. Weiler; Argo+ATel1469, Stockdale+ATel1439, Roming+2009 [B21 used 24 C/X-band points] | - | - | - |
| 2008bo | IIb | B21,Sf25 | REMAINING | Stockdale et al. ATel 1477 and 1484; Weiler website data used by B21 (7 points at one band) | 1-2 | unclear | no refereed flux table; ATel/website only; not examined |
| 2008iz | II | B21,Sf25 | census | Marchili+2010, Brunthaler+2010b, Kimani+2016 [B21 used 25 C/X-band points] | - | - | - |
| 2008jb | II | B21 | REMAINING | B21 re-reduced archival data (1 point) | 1 | no | single measurement |
| 2009bb | IcBL | B21,M25,Sf25 | REMAINING | Soderberg et al. 2010 Nature 463 513 Tables 1-2; Bietenholz et al. 2010 ApJ 725 4 (text) | 9 | yes | examined: ELIGIBLE; transcribed (53 rows); relativistic |
| 2009fi | IIb | S21 | REMAINING | Stroh+2021 Table 1 (VLASS 3 GHz; 1 epoch) | 1 | no | single frequency and epoch |
| 2009gj | IIb | B21,Sf25 | REMAINING | Stockdale et al. IAUC 9056 (3 points) | 1-2 | no | circular-level data only |
| 2009ip | IIn | B21 | other group | Margutti+2014a [B21 used 5 C/X-band points] | - | - | - |
| 2010P | IIb | B21,Sf25 | REMAINING | Romero-Canizales et al. 2014 MNRAS 440 1067 Tables 2 and 4 | 5 (2 with repeated detections) | unclear | examined: ELIGIBLE (marginal); transcribed (21 rows) |
| 2010as | IIb | B21 | REMAINING | B21 own ATCA data (machine-readable table; 10 points at one band); Ryder et al. CBET 2242 | 1 in B21 table | unclear | Folatelli+2014 (optical paper; arXiv source checked) has no radio table; B21 table gives one band only; fails a unless the unpublished second band is released |
| 2010bh | IcBL | B21 | REMAINING | Margutti et al. 2013 ApJ 778 18 Table (ATCA 5.4 and 9.0 GHz) | 2 (1 detection at 9 GHz) | unclear | examined: NOT eligible (clause b); relativistic |
| 2010jl | IIn | B21,Sf25 | other group | Chandra+2015 [B21 used 11 C/X-band points] | - | - | - |
| 2011cb | IIb | B21,Sf25 | REMAINING | B21 own data; Ryder et al. ATel 3370 (4 points) | 1-2 | no | too few points |
| 2011dh | IIb | B21,M25,Sf25 | census | Krauss+SN2011dh-II, Horesh+2013b, SN2011dh_Alet [B21 used 16 C/X-band points] | - | - | - |
| 2011ei | II | B21,M25,Sf25 | other group | Milisavljevic+SN2011ei [B21 used 11 C/X-band points] | - | - | - |
| 2011hs | IIb | B21,M25,Sf25 | other group | Bufano+2014 [B21 used 10 C/X-band points] | - | - | - |
| 2011ja | IIP | B21,Sf25 | REMAINING | Chakraborti et al. 2013 ApJ 774 30 Table 2 (ATCA 5.5/9/18 GHz) | 3 | unclear | examined: NOT eligible (clause b; one epoch of detections) |
| PTF11qcj | IcBL | B21,S21 | other group | Palliyaguru+2019 [B21 used 20 C/X-band points] | - | - | - |
| 2012ap | IcBL | B21,M25,S21,Sf25 | REMAINING | Chakraborti et al. 2015 ApJ 805 187 (fluxes in figure only); Sfaradi et al. 2026 arXiv:2605.16495 Table 2 (late time); Stroh+2021 (VLASS) | many | yes | examined: NOT eligible as published (clause b: early declining fluxes not tabulated; late emission is a flat rebrightening); relativistic |
| 2012at | Ic | S21 | REMAINING | Stroh+2021 Table 1 (VLASS 3 GHz; 2 epochs) | 1 | no | single frequency |
| 2012au | Ib | B21,M25,S21,Sf25 | other group | Kamble+2014c [B21 used 3 C/X-band points] | - | - | - |
| 2012aw | IIP | B21,M25,Sf25 | other group | Yadav+2014 [B21 used 9 C/X-band points] | - | - | - |
| 2012cc | II | S21 | REMAINING | Stroh+2021 Table 1 (VLASS 3 GHz; 1 epoch) | 1 | no | single frequency and epoch |
| PTF12gzk | Ic | B21,Sf25 | REMAINING | Horesh et al. 2013 ApJ 778 63 Table 1 | 2 (one epoch) | no | examined: NOT eligible (clause b) |
| 2013df | IIb | B21,M25,Sf25 | other group | Kamble+2016_SN2013df, Perez-Torres+ATel8452 [B21 used 5 C/X-band points] | - | - | - |
| 2013ej | IIP | B21,Sf25 | other group | re-reduced archival data [B21 used 2 C/X-band points] | - | - | - |
| 2014C | IIn | B21,M25,S21,Sf25 | other group | Margutti+2017_SN2014C, SN2014C_VLBI [B21 used 14 C/X-band points] | - | - | - |
| AT2014ge | Ib | B21,M25,Sf25 | REMAINING | Chandra et al. 2019 ApJ 877 79 Tables 1-2 (GMRT and VLA) | 14 | yes | examined: ELIGIBLE; transcribed (59 rows) |
| 2015J | IIn | B21 | REMAINING | B21 own data; Ryder et al. ATel 7762 (5 points at one band) | 1 in B21 table | unclear | no refereed multi-frequency table known; not examined |
| 2016X | II | M25 | other group | see compilation | - | - | - |
| 2016aqf | II | B21 | REMAINING | Ryder et al. ATel 8815 (2 points) | 1-2 | no | ATel only |
| 2016bas | IIb | B21,Sf25 | REMAINING | B21 own ATCA data (8 points at one band); Ryder et al. ATel 8836 | 1 in B21 table | unclear | B21 table gives one band only; fails a as published; not examined further |
| 2016bau | Ib | B21,Sf25 | REMAINING | Kamble et al. ATel 8911; B21 re-reduced (2 points) | 1 | no | too few points |
| 2016coi | IcBL | B21,M25,S21,Sf25 | other group | Argo+ATel9147, Terreran+2019 [B21 used 7 C/X-band points] | - | - | - |
| 2016gkg | IIb | M25 | other group | see compilation | - | - | - |
| 2017eaw | IIP | B21,Sf25 | other group | Argo+ATel10421, Argo+ATel10472 [B21 used 4 C/X-band points] | - | - | - |
| 2017hcb | Ib | S21 | REMAINING | Stroh+2021 Table 1 (VLASS 3 GHz; 1 epoch) | 1 | no | single frequency and epoch |
| 2017iuk | IcBL | S21 | REMAINING | Maity and Chandra 2021 ApJ 907 60 Table 1 (uGMRT); Leung et al. 2021 MNRAS 503 1847 Table 2 (ATCA/ASKAP plus compiled VLA etc.); Urata et al. 2019 (ALMA; not obtained) | many | yes | examined: ELIGIBLE; transcribed (90 rows); relativistic (GRB 171205A) |
| 2018bvw | IcBL | B21 | REMAINING | Ho et al. 2020 ApJ 893 132 Table (VLA 3/6/15 GHz) | 3 | unclear | examined: NOT eligible (clause b; only 6 GHz declines) |
| 2018cow | Icpec | B21 | REMAINING | Ho et al. 2019 ApJ 871 73 Table 1 (SMA/ALMA/ATCA); Margutti et al. 2019 ApJ 872 18 (VLA); Nayana and Chandra 2021 ApJL 912 L9 (uGMRT); Bietenholz et al. 2020 MNRAS 491 4735 (not obtained) | many | yes | examined: ELIGIBLE; transcribed (151 rows) as at2018cow.csv; FBOT not a classified SN |
| 2018gep | IcBL | B21 | REMAINING | Ho et al. 2019 ApJ 887 169 Table (VLA 9-14 GHz; AMI; SMA) | 2 (3 detections) | no | examined: NOT eligible (clause b) |
| 2019oys | Ib | Sf25 | other group | see compilation | - | - | - |
| 2020bvc | IcBL | B21,Sf25 | REMAINING | Ho et al. 2020 ApJ 902 86 Table (VLA 3/6/10/15 GHz; SMA limit) | 4 | unclear | examined: ELIGIBLE (marginal; literal reading); transcribed (8 rows); engine-driven candidate |
| 2020oi | Ic | B21,M25,Sf25 | other group | Horesh+2020 [B21 used 9 C/X-band points] | - | - | - |
| 2020qmp | IIP | Sf25 | REMAINING | Srinivasaragavan et al. 2022 A&A 660 A138 Table 2 (VLA 2.3-22 GHz) | about 10 sub-bands | yes | examined: ELIGIBLE; transcribed (22 rows) |
| ASASSN-15oz | IIL | B21,Sf25 | REMAINING | Bostroem et al. 2019 MNRAS 485 5120 (text sec 2) | 2 (3 detections) | no | examined: NOT eligible (clause b) |
| PSN J14102342-4318437 | Ib | B21 | REMAINING | Hancock and Horesh ATel 8504 | 1 | no | ATel only |
| PSN J22460504-1059484 | Ib | B21 | REMAINING | Kamble et al. ATel 7845 | 1 | no | ATel only |
| SDSS-II SN 12882 | ? | S21 | REMAINING | Stroh+2021 Table 1 (VLASS 3 GHz; 2 epochs) | 1 | no | single frequency |
| SDSS-II SN 8524 | ? | S21 | REMAINING | Stroh+2021 Table 1 (VLASS 3 GHz; 1 detection) | 1 | no | single frequency |

## 3. Remaining objects that looked eligible ('yes' or 'unclear') at step 1

| SN | Step-1 guess | Flux-table references | Outcome after reading the primary paper |
|---|---|---|---|
| 1985L | unclear | Van Dyk et al. 1998 AJ 115 1103 (6 and 20 cm VLA) | could not access the primary paper (ADS page returned empty; not on arXiv); undecided |
| 1992ad | unclear | Van Dyk et al. IAUC 6378; B21 re-reduced archival data (B21 machine-readable table; one band) | no refereed flux table known; only circular plus B21 single-band re-reductions; not examined |
| 2006aj | unclear | Soderberg et al. 2006 Nature 442 1014 Table 1 (VLA 1.43/4.86/8.46/22.5 GHz; Ryle 15 GHz) | examined: NOT eligible (clause b); relativistic |
| 2008bo | unclear | Stockdale et al. ATel 1477 and 1484; Weiler website data used by B21 (7 points at one band) | no refereed flux table; ATel/website only; not examined |
| 2009bb | yes | Soderberg et al. 2010 Nature 463 513 Tables 1-2; Bietenholz et al. 2010 ApJ 725 4 (text) | examined: ELIGIBLE; transcribed (53 rows); relativistic |
| 2010P | unclear | Romero-Canizales et al. 2014 MNRAS 440 1067 Tables 2 and 4 | examined: ELIGIBLE (marginal); transcribed (21 rows) |
| 2010as | unclear | B21 own ATCA data (machine-readable table; 10 points at one band); Ryder et al. CBET 2242 | Folatelli+2014 (optical paper; arXiv source checked) has no radio table; B21 table gives one band only; fails a unless the unpublished second band is released |
| 2010bh | unclear | Margutti et al. 2013 ApJ 778 18 Table (ATCA 5.4 and 9.0 GHz) | examined: NOT eligible (clause b); relativistic |
| 2011ja | unclear | Chakraborti et al. 2013 ApJ 774 30 Table 2 (ATCA 5.5/9/18 GHz) | examined: NOT eligible (clause b; one epoch of detections) |
| 2012ap | yes | Chakraborti et al. 2015 ApJ 805 187 (fluxes in figure only); Sfaradi et al. 2026 arXiv:2605.16495 Table 2 (late time); Stroh+2021 (VLASS) | examined: NOT eligible as published (clause b: early declining fluxes not tabulated; late emission is a flat rebrightening); relativistic |
| AT2014ge | yes | Chandra et al. 2019 ApJ 877 79 Tables 1-2 (GMRT and VLA) | examined: ELIGIBLE; transcribed (59 rows) |
| 2015J | unclear | B21 own data; Ryder et al. ATel 7762 (5 points at one band) | no refereed multi-frequency table known; not examined |
| 2016bas | unclear | B21 own ATCA data (8 points at one band); Ryder et al. ATel 8836 | B21 table gives one band only; fails a as published; not examined further |
| 2017iuk | yes | Maity and Chandra 2021 ApJ 907 60 Table 1 (uGMRT); Leung et al. 2021 MNRAS 503 1847 Table 2 (ATCA/ASKAP plus compiled VLA etc.); Urata et al. 2019 (ALMA; not obtained) | examined: ELIGIBLE; transcribed (90 rows); relativistic (GRB 171205A) |
| 2018bvw | unclear | Ho et al. 2020 ApJ 893 132 Table (VLA 3/6/15 GHz) | examined: NOT eligible (clause b; only 6 GHz declines) |
| 2018cow | yes | Ho et al. 2019 ApJ 871 73 Table 1 (SMA/ALMA/ATCA); Margutti et al. 2019 ApJ 872 18 (VLA); Nayana and Chandra 2021 ApJL 912 L9 (uGMRT); Bietenholz et al. 2020 MNRAS 491 4735 (not obtained) | examined: ELIGIBLE; transcribed (151 rows) as at2018cow.csv; FBOT not a classified SN |
| 2020bvc | unclear | Ho et al. 2020 ApJ 902 86 Table (VLA 3/6/10/15 GHz; SMA limit) | examined: ELIGIBLE (marginal; literal reading); transcribed (8 rows); engine-driven candidate |
| 2020qmp | yes | Srinivasaragavan et al. 2022 A&A 660 A138 Table 2 (VLA 2.3-22 GHz) | examined: ELIGIBLE; transcribed (22 rows) |

The other 28 remaining objects were judged 'no' at step 1 (single frequency, single epoch, or circular-only data) and were not examined, except PTF12gzk, ASASSN-15oz and SN 2018gep, whose primary papers I opened and which fail clause (b).


## 4. Per-object sections (remaining objects whose primary paper I opened)

Conventions: F_nu ∝ t^b nu^(-alpha). Sources were read as arXiv LaTeX source (https://arxiv.org/e-print/<id>); rows were parsed by script. "Spot-checked" means I compared the CSV row against the printed source line after writing the file. Journal volume/page marked (*) are from memory; the DOI is from arXiv metadata.

### SN 2009bb — ELIGIBLE, transcribed — flag: `relativistic`
- Verdict: clauses (a)-(c) met. 8.46 GHz declines from the first epoch (17 d) with 17 detections; 4.86 GHz has 7 detections after its second maximum at 52 d; 22.5 GHz 3 declining detections; 1.43 GHz 2 detections after its maximum.
- Type Ic-BL, engine-driven relativistic SN without detected GRB; host NGC 3278; d ≈ 40 Mpc (Soderberg et al.).
- t0 = 2009 March 19.0 UT (Soderberg et al.: "Mar 19 ± 1 UT").
- Sources: (1) 2010Natur.463..513S, Soderberg et al. 2010, Nature 463, 513, DOI 10.1038/nature08714; Table 1 (VLA 1.43/4.86/8.46/22.5 GHz, 2009 Apr 5.2 - Aug 11.8) and Table 2 (GMRT 1287/617/332 MHz) of the supplementary section in arXiv:0908.2817 (https://arxiv.org/e-print/0908.2817). (2) 2010ApJ...725....4B, Bietenholz et al. 2010, ApJ 725, 4 (*), arXiv:1006.2111; three VLA values quoted in the text of sec. 3.1 (2009 Jun 12 at 8.4 GHz; 2009 Oct 23 at 8.4 and 5.0 GHz).
- File: `staging/sn2009bb.csv`; 53 rows, all detections; 9 frequencies (0.332-22.5 GHz); ages 0.047-0.597 yr (17-218 d).
- Errors: Soderberg tables give no error rule (small values, evidently statistical only; no calibration term). Bietenholz values include 5 per cent scale and galaxy-subtraction terms. Bietenholz et al. quote the first Soderberg point as 24.5 ± 1.2 mJy (same observation as the 24.681 ± 0.066 row, with a 5 per cent term added).
- What the papers say: SSA spectra with nu_p ≈ 6, 3, 1, 0.8 GHz at successive epochs (≈ 6 GHz at 20 d); optically thin F ∝ nu^-1 (p ≈ 3). Early (<40 d) emission decays at both thick and thin frequencies, F_8.46 ∝ t^-1.4, attributed to a decelerating relativistic outflow. A bump near t ≈ 52 d, strongest at 5 GHz (factor ~2, to 12 mJy). Bietenholz: average decay to 220 d S_8.5 ∝ t^(-1.4±0.1), S_5 ∝ t^(-0.7±0.2); similar slopes after the bump; possible flattening at t > 100 d but galaxy subtraction makes it uncertain. Host contamination: NGC 3278 contributes 240 ± 100 µJy at 8.4 GHz at 3.4"×2.0" resolution; the Soderberg C-configuration points (Jun 26 - Aug 11) are not stated to be galaxy-subtracted; 1.43 GHz used a restricted uv-range; 332 MHz is host-dominated (subtracted by scaling). VLBI recovered less flux than the VLA (Bietenholz appendix).
- Suggested fit window: ages ≥ 0.17 yr (≥ 62 d, after the 52 d bump) to 0.60 yr at 4.86/5.0 and 8.4/8.46 GHz; add 1.43 GHz only from 0.27 yr (after its ~90-99 d maximum; 2 points). Alternatively the whole 8.46 GHz curve from 17 d, accepting the bump.
- Spot-checked: Apr 8.2 4.86 GHz 12.863±0.161; Jun 17.0 1.43 GHz 12.133±0.249; Aug 11.8 8.46 GHz 1.084±0.091; all 53 rows viewed against the source listing.
- Not obtained: nothing later than 218 d was found.

### AT 2014ge = MASTER OT J120451.50+265946.6 — ELIGIBLE, transcribed
- Verdict: (a)-(c) met with many bands. File name follows the Bietenholz designation (AT 2014ge).
- Type Ib; host NGC 4080; d ≈ 15 Mpc.
- t0 = 2014 September 26.0 UT (Chandra et al. sec. on explosion date, from V-band template matching).
- Source: 2019ApJ...877...79C, Chandra, Chevalier, Chugai et al. 2019, ApJ 877, 79 (*), DOI 10.3847/1538-4357/ab1900, arXiv:1904.06392; Table 1 (GMRT 1.39/0.61/0.33 GHz) and Table 2 (VLA 1.5-24.5 GHz, four epochs).
- File: `staging/at2014ge.csv`; 59 rows (57 detections, 2 limits at 0.33 GHz); 14 frequencies; ages 0.097-3.170 yr (35.5-1158 d).
- Errors: GMRT = JMFIT plus 10 per cent (15 per cent at 0.33 GHz) in quadrature; VLA = map rms plus 5 per cent in quadrature (table comments). The two 0.33 GHz limits equal 3× the tabulated map rms. One table inconsistency: 2015 Aug 21.6 is listed with age 326.6 d (date implies 329.6 d); the CSV age is computed from the date.
- What the paper says: optically thin above 2.53 GHz at all epochs; ≤ 1.5 GHz data largely optically thick. 1.39 GHz peaks at ≈126 d (≈3.2 mJy), 0.61 GHz at ≈253 d (≈2.5 mJy). Optically thick index is flat (1.40 ± 0.17), interpreted as an inhomogeneous emitter. Spectra evolve very little between 47 and 103 d (temporal index near zero at high frequencies), attributed to the shock crossing a dense shell; a global constant-index model does not fit the early data. No host contamination within 3 sigma.
- Published indices (F ∝ t^-beta nu^-alpha): FFA, full data: alpha = 0.84 ± 0.12, beta = 1.15 ± 0.08; SSA, full data: beta = 1.21 ± 0.09, p = 2.65 ± 0.20; inhomogeneous SSA, full data: beta = 1.59 ± 0.10, p = 2.98 ± 0.18; inhomogeneous SSA, t > 87 d: beta = 1.72 ± 0.05, p = 3.04 ± 0.05.
- Suggested fit window: ages ≥ 0.28 yr (≥ 103 d, after the flat 47-103 d phase): VLA 2.5-24.5 GHz at 103, 207, 307 d; 1.39/1.515 GHz from 0.35 yr (after the 126 d peak) to 2.57 yr; 0.61 GHz from 0.70 yr (after 253 d) to 2.59 yr. Exclude 0.33 GHz (peak not constrained).
- Spot-checked: 2014 Nov 12.5 13.499 GHz 0.886±0.046; 2015 Jul 13.5 0.33 GHz limit 1.086; 2017 Apr 21.6 1.39 GHz 0.22±0.06.

### SN 2010P — ELIGIBLE (marginal), transcribed
- Verdict: (a) met (1.7, 5, 8.5, 29 GHz detections); (b) met narrowly: 8.5 GHz has 6 detections at 521-1081 d, after the modelled 8.5 GHz peak (280-344 d); 5 GHz has detections at 540, 876, 1025 d, the first at or just after the modelled peak (464-538 d). (c) met.
- Type IIb (Kankare et al. 2014, cited as Paper I); host Arp 299 (NGC 3690/IC 694); adopted D = 44.8 Mpc.
- t0 = 2010 January 10 (adopted by the authors from Kankare et al.).
- Source: 2014MNRAS.440.1067R, Romero-Cañizales et al. 2014, MNRAS 440, 1067 (*), DOI 10.1093/mnras/stu430, arXiv:1403.1036; Table 1 (observation log, dates and arrays), Table 2 (measured flux densities), Table 4 (contamination-free/adopted flux densities).
- File: `staging/sn2010p.csv`; 21 rows = 13 measured rows (11 detections, 2 limits) + 8 Table-4 rows for the same observations where the authors changed the value (7 host-background-subtracted VLA/e-MERLIN values; E6 converted from 8.4 to 8.5 GHz). Each Table-4 row is marked `same obs as Table 2 row`; use one or the other, not both. Frequencies 1.7-36 GHz; ages 0.052-2.960 yr.
- Errors: rms plus 5 per cent calibration in quadrature. Limits are 3× rms. Fluxes published in µJy, written in mJy.
- What the paper says: background (host) emission affects the low-resolution epochs E2, E4, E5, E9, E11-E13 (178, 123, 200 µJy at 4.7, 8.5, 29 GHz); several corrected 8.5 GHz values are then only 1.4-2.7 sigma. Spectral indices (S ∝ nu^alpha): 5-8.5 GHz 0.04 ± 0.58 at 1.4 yr (becoming transparent at ~500 d), -1.62 ± 0.33 at 2.4 yr, -1.40 ± 0.83 at 2.8 yr; 1.7-5 GHz -0.44 ± 0.09 at 2.4 yr (1.7 GHz still partly absorbed; modelled 1.7 GHz peak at 1300-1400 d). Light-curve model (FFA): alpha = -1.62 ± 0.33, beta = -1.49 (+0.01, -0.05), delta = -2.22; peaks 464 d (5 GHz), 280 d (8.5 GHz) for FFA, 538 and 344 d for SSA.
- Suggested fit window: ages ≥ 1.43 yr at 8.5 GHz (E4, E6, E9, E11-E13) and ≥ 1.48 yr at 5 GHz (E5, E7, E10), using Table-4 values for the low-resolution epochs. Exclude 1.7 GHz (not past maximum) and 29 GHz (single point, host dominated). Mixed arrays (VLA-A, e-MERLIN, EVN); the SN is unresolved in all.
- Spot-checked: E4 8.5 GHz 541±92 µJy; E10 5.0 GHz 284±19 µJy; E12 corrected 71±49 µJy.

### SN 2020qmp — ELIGIBLE, transcribed
- Verdict: (a)-(c) met: 5, 7, 10, 15 GHz each decline over 3-4 epochs (51-136 d).
- Type IIP; host UGC 07125; D = 15.6 ± 4 Mpc.
- t0 = 2020 July 23, 09:15 UT (= July 23.385; mean of last ZTF non-detection and first Gaia detection, as adopted in the paper).
- Source: 2022A&A...660A.138S, Srinivasaragavan et al. 2022, A&A 660, A138, DOI 10.1051/0004-6361/202142158, arXiv:2109.02159; radio table (label `fluxtable`, the second table).
- File: `staging/sn2020qmp.csv`; 22 rows, all detections; 11 sub-band frequencies (2.31-22 GHz); ages 0.140-0.372 yr (51-136 d).
- Dates: the table gives only integer days since explosion; the first epoch is stated in the text as 2020 September 13; the other three dates are computed from the age (`date from age`, uncertain by ±1 d). age_yr is the published age / 365.25.
- Errors: IMFIT error, image rms and 10 per cent calibration in quadrature (stated in the text).
- What the paper says: optically thin at ≥ 5 GHz at 51 d; at 57 d a turnover near 4 GHz (fit: peak 0.28 ± 0.03 mJy at 2.9 (+0.5, -0.7) GHz, optically thin index 1.0 ± 0.2); at 104 d optically thin down to 2.31 GHz with flux at low frequencies above the earlier peak (interpreted as variable CSM density); at 136 d thin with a possible turnover near 2.3 GHz. The text quotes the first epoch as 0.25 mJy at "C band (6 GHz)" whereas the table gives 0.32 (5 GHz) and 0.19 (7 GHz).
- Suggested fit window: 5, 7 (6 at the last epoch), 10 and 15 GHz at 51-136 d (ages 0.14-0.37 yr). Treat 2.3-3.6 GHz separately (only 104 → 136 d, and affected by the low-frequency rebrightening). No published b.
- Spot-checked: 51 d 5 GHz 0.32±0.04; 104 d 2.31 GHz 0.59±0.09; 136 d 15 GHz 0.04±0.01.

### SN 2020bvc — ELIGIBLE on a literal reading (marginal), transcribed — flag: engine-driven candidate, mildly relativistic (Gamma*beta > 0.28); not a GRB-SN
- Verdict: (a) met (3, 6, 10, 15 GHz). (b): 10 GHz 63 → 50 µJy and 6 GHz 83 → 63 µJy (two detections each, both after maximum since the authors place the spectral peak below 3 GHz at 24 d); with 3 GHz (111 → 106 µJy, "no evidence for fading") and the single 15 GHz point there are 7 optically thin detections, so ≥ 5 overall. (c) met. The decline is only 2 sigma per band, and the bands were observed on different days.
- Type Ic-BL; host UGC 09379; 122 Mpc in Bietenholz et al. 2021 Table 1.
- t0 = 2020 February 3.67 UT (ATLAS last non-detection, the authors' reference epoch).
- Source: 2020ApJ...902...86H, Ho et al. 2020, ApJ 902, 86 (*), DOI 10.3847/1538-4357/aba630, arXiv:2004.10406; radio table (label `tab:radio-flux`).
- File: `staging/sn2020bvc.csv`; 8 rows (7 VLA detections; 1 SMA 230 GHz limit, which the caption gives as the 1-sigma rms); ages 0.016-0.117 yr (5.8-42.7 d). Fluxes published in µJy.
- Errors: table gives ± values without stating the rule.
- What the paper says: F_6GHz ∝ t^(-0.23±0.15), F_10GHz ∝ t^(-0.25±0.16), no fading at 3 GHz; peak frequency < 3 GHz at 24 d with peak flux > 113 µJy. The authors argue the emission is from the transient, not the host, but state that late-time observations are needed to subtract any host contribution (7" beam at 3 GHz).
- Suggested fit window: all VLA epochs (13-43 d) at 6 and 10 GHz; alpha from the non-simultaneous 3-15 GHz points. Expect a weak constraint.
- Spot-checked: all 8 rows against the source listing.

### AT 2018cow — ELIGIBLE, transcribed — flag: fast blue optical transient, not a classified supernova (listed as "SN 2018cow, Ic pec" by Bietenholz et al.); shock speed ~0.1c
- Verdict: (a)-(c) met: 215-250 GHz SMA declines over many epochs after ~20-25 d; 1.25 GHz declines over 5 epochs after 139 d, 0.75 GHz over 4 after 175 d, 0.40 GHz over 3 after 234 d; 34 GHz 34 → 81 d.
- Host CGCG 137-068; D = 66 Mpc (Nayana & Chandra).
- t0 adopted = 2018 June 16.44 UT (discovery; used by Margutti et al. and Nayana & Chandra). Ho et al. count days from MJD 58285.0 (June 16.0); their rows have date = MJD 58285 + published age (`date from age`), so age_yr is their age minus 0.44 d.
- Sources: (1) 2019ApJ...871...73H, Ho et al. 2019, ApJ 871, 73 (*), DOI 10.3847/1538-4357/aaf473, arXiv:1810.10880, Table 1 (SMA 82 rows, ALMA 17, ATCA 14). (2) 2019ApJ...872...18M, Margutti et al. 2019, ApJ 872, 18 (*), DOI 10.3847/1538-4357/aafa01, arXiv:1810.10720, radio table (label `Tab:Radio`; 12 VLA D-configuration rows at 82-92 d and one 22.3 GHz VLBI value). (3) 2021ApJ...912L...9N, Nayana & Chandra 2021, ApJL 912, L9 (*), DOI 10.3847/2041-8213/abed55, arXiv:2103.06008, Table 1 (uGMRT 1.25/0.75/0.40 GHz, 11-570 d).
- File: `staging/at2018cow.csv`; 151 rows (148 detections, 3 limits); 0.40-671 GHz; ages 0.014-1.560 yr.
- Errors (none added by me): SMA formal errors only (night-to-night systematics 10-15 per cent); ALMA systematics ~5 per cent (Bands 3-4), 10 per cent (Bands 7-8), 20 per cent (Band 9); ATCA formal errors, ~10 per cent systematic; four SMA rows at 31.2 d carry a 20 per cent calibration flag; Margutti VLA errors statistical only (~5 per cent systematic); uGMRT statistical only (10 per cent systematic at 1.25 and 0.75 GHz, 15 per cent at 0.40 GHz). The sigma level of the two uGMRT limits and of the ATCA 5.5 GHz limit is not stated in the tables (Ho et al. figure caption says 3 sigma).
- What the papers say: spectral peak ≈ 100 GHz at 22 d (Ho et al.), shock v ≈ 0.13c; still rising at ~9 GHz at 80 d (Margutti); 5 GHz peak near 102 d (Mohan et al., quoted by Nayana & Chandra); uGMRT model peaks at 138, 182, 257 d at 1.25, 0.75, 0.40 GHz with 1.1, 0.9, 0.6 mJy; flat optically thick index 1.23 ± 0.36 (inhomogeneous emitter); inhomogeneous SSA model with optically thin decline index 2.07 ± 0.19 and p = 2.33 ± 0.33 (a commented-out sentence in the source gives t^(-2.17±0.17)); evidence for a dense shell with a density cut-off (Ho et al.).
- Anomaly, transcribed as published: uGMRT 1.25 GHz on 2018 Nov 02.26 is 2882 ± 69 µJy, about three times its neighbours (872 and 992 µJy) and the paper's own 1.1 mJy model peak. I could not tell whether it is real or a typographical error; check before using.
- Suggested fit window: uGMRT 1.25 GHz at ages ≥ 0.47 yr, 0.75 GHz ≥ 0.62 yr, 0.40 GHz ≥ 0.85 yr (to 1.56 yr). The millimetre decline (SMA 215-250 GHz, ~25-76 d; 34 GHz, 34-81 d) is a separate, earlier window; the transcribed set has no band that is optically thin in both windows. The centimetre decline (5-22 GHz after ~100 d) is published in Bietenholz et al. 2020 (MNRAS 491, 4735) and Mohan et al. 2020, which I did NOT obtain.
- Spot-checked: ATCA 10.48 d 9 GHz 0.27±0.06; ATCA 34.43 d 34 GHz 42.68±0.19; uGMRT 2020 Jan 06.33 1.25 GHz 93±30 µJy; VLA 2018-09-07 9.0 GHz 9.10±0.30.

### SN 2017iuk / GRB 171205A — ELIGIBLE, transcribed — flag: `relativistic` (GRB-SN)
- Verdict: (a)-(c) met: 1.25 GHz declines over ~10 epochs after its ~105 d maximum; 0.6-0.75 and 0.40 GHz decline at late times; 5.5 and 9 GHz ATCA detections at 76, 859, 884 d after the 50-70 d maximum.
- Type Ic-BL with low-luminosity GRB 171205A. Distance not transcribed (not read from the papers in this session).
- t0 = 2017 December 5.306 UT (Swift/BAT trigger 07:20:43 UT, as given by Leung et al., whose text misprints the year as 2019). Published ages agree with this to ~0.04 d.
- Sources: (1) 2021ApJ...907...60M, Maity & Chandra 2021, ApJ 907, 60 (*), DOI 10.3847/1538-4357/abd2be, arXiv:2012.05166, Table 1 (uGMRT bands 3, 4, 5; 4.8-937 d; 42 rows; three rows commented out in the source were not transcribed). (2) 2021MNRAS.503.1847L, Leung et al. 2021, MNRAS 503, 1847 (*), DOI 10.1093/mnras/stab326, arXiv:2102.01948, Table 2 (48 rows: their own ATCA and ASKAP-RACS data, plus VLA, GMRT, RATAN-600, VLBA, e-MERLIN and VLASS values they compiled from GCN circulars, Urata et al. 2019 and Lacy et al. 2020; the notes column names the origin).
- File: `staging/sn2017iuk.csv`; 90 rows (84 detections, 6 limits); 0.40-44 GHz; ages 0.012-2.566 yr.
- Errors: uGMRT statistical only (the authors add 15 per cent in quadrature when fitting); Leung: GCN values as reported, VLASS includes ~8 per cent and RACS ~30 per cent systematic; limits 3 sigma. The VLBA 4.4 GHz value has no error in the source. The uGMRT limits have no stated sigma level.
- Possible duplicates: Leung's compiled GMRT 1.4 GHz rows (2017 Dec 10.07 limit < 0.180; Dec 19.07 0.782 ± 0.057, from GCN circulars) are probably preliminary reductions of the Maity & Chandra observations of Dec 10.10 (< 0.07 at 1.255 GHz) and Dec 19.91 (0.64 ± 0.05 at 1.265 GHz); dates differ slightly so I could not confirm; both kept.
- What the papers say: uGMRT light curves fitted with pre- and post-peak temporal indices +1.37 ± 0.20 and -0.72 ± 0.06; 8-12 GHz light curve peaked at ~50-70 d (Leung); spectral peak 30 GHz at 4.3 d and 1.55 ± 0.48 GHz at ~909 d with post-break spectral index -0.90 ± 0.04, so the uGMRT bands are near the spectral peak, not clearly optically thin, even at 900 d; wind-like medium inferred.
- Suggested fit window: 5.5 and 9 GHz from 76 d to 859-884 d (ages 0.21-2.42 yr; three epochs); 1.25-1.37 GHz at ages ≥ 0.51 yr (≥ 187 d). The 0.40 and 0.6-0.75 GHz bands should be used with caution (near the spectral peak).
- Spot-checked: 2017 Dec 09.58 16.0 GHz 14.01±0.11; 2018 Mar 20.68 1.352 GHz 5.79±0.08; 2020 Apr 12.46 9.0 GHz 0.25±0.03.
- Not obtained: Urata et al. 2019 (ALMA 90-345 GHz light curves), and any data after 2020.

### SN 2012ap — NOT eligible as published (clause b) — would be flagged `relativistic`
- Chakraborti et al. 2015 (ApJ 805, 187, DOI 10.1088/0004-637X/805/2/187, arXiv:1402.6336) tabulate only fitted SSA peaks (F_p, nu_p at 12.0, 18.2, 27.0, 37.9 d); the per-band VLA/GMRT flux densities appear only in a figure. Sfaradi et al. 2026 (arXiv:2605.16495, "A 14-year-old Mystery") tabulate 21 late-time flux densities (2017-2024; VLASS, VLA 1.3-10 GHz, VLITE, uGMRT, ALMA 211 GHz), but describe the late emission as a rebrightening that "has barely evolved during ≈ 4 years" (3 GHz: 3.9, 4.2, 4.2, 3.6 mJy). There is therefore no tabulated post-maximum decline at two frequencies. Not transcribed. If the early per-band fluxes were obtained from the authors the object would qualify.

### SN 2006aj / GRB 060218 — NOT eligible (clause b) — relativistic
- Soderberg et al. 2006 (Nature 442, 1014, DOI 10.1038/nature05087, arXiv:astro-ph/0604389), Table 1: 8.46 GHz has many declining detections (453 ± 77 µJy at 1.87 d downwards), but at 4.86 GHz the only detections are 287 ± 56 and 328 ± 61 µJy (3.83 and 4.85 d, rising); later 4.86 GHz values are below 2 sigma. 22.5 GHz has one detection; 1.43 and 15 GHz none. Only one frequency has post-maximum detections.

### SN 2010bh / GRB 100316D — NOT eligible (clause b) — relativistic
- Margutti et al. 2013 (ApJ 778, 18, DOI 10.1088/0004-637X/778/1/18, arXiv:1308.1687), ATCA table: 5.4 GHz detections 90 ± 20, 128 ± 19, 68 ± 21, 50 ± 16 µJy (18.9-69.9 d); 9.0 GHz has a single detection (81 ± 26 µJy at 29.9 d), the rest 3-sigma limits.

### SN 2011ja — NOT eligible (clause b)
- Chakraborti et al. 2013 (ApJ 774, 30, DOI 10.1088/0004-637X/774/1/30, arXiv:1302.7067), Table 2: three ATCA detections on 2011 Dec 19-20 (18, 9, 5.5 GHz) and one 9 GHz limit on 2012 Apr 11. One epoch only.

### SN 2018bvw (ZTF18aaqjovh) — NOT eligible (clause b)
- Ho et al. 2020 (DOI 10.3847/1538-4357/ab7f3b, arXiv:1912.10354): 6 GHz 32.5, 29.6, 26.6 µJy (16-34 d, declining) and a limit at 276 d; 3 GHz 26.0 → 34.6 µJy (rising); 15 GHz one detection. Only one declining frequency.

### SN 2018gep — NOT eligible (clause b)
- Ho et al. 2019 (DOI 10.3847/1538-4357/ab55ec, arXiv:1904.11009): three VLA detections (9.7 GHz at 4.9 d; 9 and 14 GHz at 15.9 d), then limits; the authors discuss host contamination.

### PTF12gzk — NOT eligible (clause b)
- Horesh et al. 2013 (ApJ 778, 63, DOI 10.1088/0004-637X/778/1/63, arXiv:1306.5755), Table 1: two detections (4.8 and 7.4 GHz at 1.42 d), all later points are limits.

### ASASSN-15oz — NOT eligible (clause b)
- Bostroem et al. 2019 (MNRAS, DOI 10.1093/mnras/stz570, arXiv:1901.09962), text: 4.8 GHz 120 ± 23 µJy (day 28) and 210 ± 21 µJy (day 42, rising); 15 GHz 80 ± 17 µJy (day 42). No decline observed.

### SN 1985L — undecided (could not access)
- Van Dyk et al. 1998 (AJ 115, 1103) is not on arXiv and the ADS page returned no content. Sfaradi et al. fit a 4.86 GHz peak at 335 d (0.897 mJy); Bietenholz et al. used 7 points. Whether a second frequency has two post-maximum detections is unknown to me.

### SN 2010as, SN 2016bas, SN 2015J — not eligible from what is published (clause a)
- Bietenholz et al. 2021 reduced their own ATCA data for these, but their machine-readable table holds one band per SN (10, 8 and 5 points). Folatelli et al. 2014 (SN 2010as; arXiv:1407.6711) has no radio table. I did not download the Bietenholz machine-readable table itself.

## 5. Eligible objects known to me that are in none of the lists (not transcribed; from memory, references unverified)
- SN 2020ywx (IIn): Baer-Way et al. 2025, multi-frequency VLA/GMRT light curves over ~3 yr.
- SN 2003lw / GRB 031203 (relativistic): Soderberg et al. 2004, Nature 430, 648 (VLA 1.4-22.5 GHz).
- iPTF17cw (Ic-BL, engine-driven candidate): Corsi et al. 2017, ApJ 847, 54.
- SN 2019dge-like and other recent ZTF events were not checked.

## 6. Things I could not obtain or verify
- Weiler et al. 2002 ARA&A table (HTTP 403); replaced by the 2000 conference version of the same table, so objects first listed there after SN 1998bw may be missed (those I know of, e.g. 1997eg, 1998S, 1999em, 2000ft, 2001gd, 2001ig, are in the other compilations).
- ADS (bibcodes unverified; volume/page marked (*) from memory).
- Van Dyk et al. 1998 (SN 1985L); Bietenholz et al. 2020 and Mohan et al. 2020 (AT 2018cow cm bands); Urata et al. 2019 (GRB 171205A ALMA); the Bietenholz et al. 2021 machine-readable flux table.
- The Sfaradi et al. Table 2 (upper limits) was downloaded but not used.
