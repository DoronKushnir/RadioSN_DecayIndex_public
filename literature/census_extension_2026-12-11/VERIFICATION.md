# Check of the transcribed photometry against the source papers (2026 Dec 11)

Scope: the 36 objects of the census extension (`code/cases_extension.py`),
1788 archived rows, of which 644 enter the headline fits.

## Method

1. **Papers with arXiv source (27 papers, 1372 rows; 470 fitted).** The LaTeX
   source of each paper was downloaded again from arXiv, independently of the
   transcription. A script (see the last section) requires, for every row of
   `data/<object>.csv`, a line of the paper's tables that carries the flux,
   its error, the frequency, and the date (day of month or tabulated age; the
   date is carried down where the paper leaves it blank on continuation rows).
   A second test checks, for tables with one row per epoch,
   that the fluxes follow the same frequency order on every line (guards
   against a flux entered in the wrong band column).
2. **Publisher tables (3 papers, 156 rows; 68 fitted).** Alberdi et al. 2006
   (ApJ HTML table), the machine-readable table of Bietenholz et al. 2021
   (SN 2008ax), and Supplementary Table 6 of Soderberg et al. 2008 (SN 2008D):
   same script on the publisher files.
3. **Scanned papers (6 papers, 145 rows; 106 fitted).** Weiler et al. 1986
   (Tables 7, 8), Van Dyk et al. 1992 (Table 3), Van Dyk et al. 1993 (Table 5),
   Yin 1994 (Table 3), Lonsdale et al. 1992 (Table 2), Panagia et al. 1986
   (Table 2): every row read by eye from the page images against the CSV.

## Result

- All 644 fitted fluxes agree with the source tables in flux, error, band and
  date. No row was changed.
- Rows that match on the flux and error but not on a table line, with the
  reason: values quoted in running text (SN 2007gr-003, -017, -028, -029;
  SN 2007uy-002; SN 2004dk-037; SN 2008D-115), a co-added epoch dated at its
  midpoint (SN 2002ap-025), 3 sigma limits formed from tabulated 1 sigma
  values (SN 2008ax-035, -049) and one limit in different units
  (AT 2014ge-053). None enters a headline fit except where stated in
  `cases_extension.py`.
- Printing errors in the sources, kept as noted in the CSVs: Weiler et al.
  1986 Table 7 prints "1982 Sep 17" for day 763 (1983 Sep 17) and Table 8
  prints "1983 Sep 19.7" for day 95 (1983 Oct 19.7).
- **Not checked (115 rows from 21 papers, none in any fit):** archive-only
  rows from papers without an accessible source file, e.g. Sramek et al. 1984
  (same observations as Weiler et al. 1986), Corsi et al. 2014 (first peak of
  PTF11qcj), Maeda et al. 2023a (ALMA, SN 2018ivc), Schinzel et al. 2009.

## Weiler et al. (2002), Table 1

The review (`literature/annurev.astro.40.060401.093744.pdf`) lists 141 SNe, 29
marked DT (detection) or LC (light curve). All 29 were already examined
through the other compilations: 15 are in the census, SN 1998bw is excluded
as relativistic, SN 1987A is treated separately, and the remaining 12 are
recorded in the reports as not eligible or not obtainable (SN 1923A, 1950B,
1968D, 1985L, 1986E, 1992ad, 1996N, 1996cb, 1997X, 1997eg, 1998S, 1999em).

## Scripted check (rebuilt 2026 December 15)

The working scripts of the first check (`check_rows.py`, `check_columns.py`)
were adapted paper by paper and were not kept as one program. They are
replaced by `tools/verify_transcription.py`, a single script that reruns the
comparison for every row whose source paper has a machine-readable table
(arXiv LaTeX source or a publisher table). Its printed result is
`code/verify_transcription_output.txt` and its row-by-row result is
`data/transcription_check.csv`.

Result for the 39 objects of `code/cases_extension.py` (1935 rows): 1675 rows
have a machine-readable source; 1659 are verified (1366 on a table line that
carries flux, error, date and frequency; 293 in tables with one column per
band, by flux, error, date and a consistent column). The 16 others match on
flux and error but not on a dated table line, or are quoted from running text:
values quoted in the text of the source (SN 2007gr-003, -017, -028, -029;
SN 2007uy-002; SN 2008D-081, -115, -116), a table footnote (SN 2004dk-037), a
co-added epoch dated at its midpoint (SN 2002ap-025), and the table of
Perez-Torres et al. (2009), whose dates are column headers (SN 2000ft-001,
-002, -017, -020, -021, -022). Six of the 16 enter headline fits
(SN 2002ap-025; SN 2008D-115, -116; SN 2000ft-017, -020, -021); they were
compared by eye. 260 rows have no machine-readable source (the scanned papers
of item 3 above, 145 rows, read by eye; and the 115 archive-only rows that
were not checked).

The source papers are not redistributed. `python tools/verify_transcription.py
--fetch` downloads the arXiv e-prints and the machine-readable table of
Bietenholz et al. (2021); two publisher tables (Alberdi et al. 2006, Table 1;
Soderberg et al. 2008, Supplementary Table 6) have to be saved by hand, as
the script explains. The 18 objects of the first census are not covered by
the script.
