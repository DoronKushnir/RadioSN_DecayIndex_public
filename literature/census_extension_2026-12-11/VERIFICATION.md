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

## Scripted check (`tools/verify_transcription.py`)

The working scripts of the first check were adapted paper by paper and were
not kept as one program. They are replaced by `tools/verify_transcription.py`.
Its printed result is `code/verify_transcription_output.txt`; its row-by-row
result, with the status of each field, is `data/transcription_check.csv`.

**What is tested.** For each archive row the script finds a table line of the
source paper that carries the flux, and tests five fields separately:

| field | test | weaker outcomes that still pass |
|---|---|---|
| flux | value on the line, in the unit used by the rest of that paper | |
| error | quoted error next to the flux; for SN 2020ywx and SN 2023fyq, whose archived errors we construct, recomputed from the tabulated terms, each term taken once from its own column | |
| date | day, month and year printed on the line (or carried down inside the table) | `no year`: the table prints day and month only; `age`: the table gives no calendar date, and a tabulated age, (M)JD or epoch is matched, so the calendar date rests on the adopted explosion or discovery date |
| band | the column header of the source names the frequency (`header`), or the frequency column of the table holds it (`column`) | `line`: the frequency is a number on the line, column not identified |
| limit | the source marks the flux as an upper limit if and only if the row is flagged as one | |

A row is `verified` only if all five pass; otherwise it is `partial`, with the
failing fields listed, or `absent`. Values quoted in the running text of a
paper are never `verified`. Nothing is inferred from the archive labels of
other rows.

**Result** for the 39 objects of `code/cases_extension.py` (1935 rows): 1675
rows have a machine-readable source; 1654 are verified in all five fields.
Of these, the date is printed in full for 1200, without a year for 124, and
is an age or epoch only for 330; the band comes from a column header for 330,
from a frequency column for 1167, and from a number on the line for 157; the
error is recomputed for 131. The 21 partial rows are values quoted in running
text (SN 2007gr-003, -017, -028, -029; SN 2007uy-002; SN 2008D-081, -115,
-116; SN 2019oys-001, -106), a table footnote (SN 2004dk-037), a co-added
epoch dated at its midpoint (SN 2002ap-025), two rows whose printed date is a
misprint noted in the CSV (SN 2011hs-003, -004), and the table of
Perez-Torres et al. (2009), whose dates are column headers and whose archived
values are background-subtracted (SN 2000ft-001, -002, -005, -017, -019,
-020, -021, -022), with one further row of that object (SN 2000ft-003). Six
of the 21 enter headline fits (SN 2002ap-025; SN 2008D-115, -116;
SN 2000ft-017, -020, -021); they were compared by eye. 260 rows have no
machine-readable source (the scanned papers of item 3 above, 145 rows, read
by eye; and the 115 archive-only rows that were not checked).

**Negative controls** (`--selftest`; the archive is perturbed in memory and
the verified rows are tested again). Perturbed rows still accepted:

| perturbation | accepted / perturbed |
|---|---|
| every error multiplied by ten | 0 / 1487 |
| constructed error (SN 2020ywx) with one of its two tabulated terms used twice | 0 / 75 |
| calendar year increased by one, age unchanged; tables that print the year | 0 / 1200 |
| the same; tables without a printed year (not detectable from the source) | 454 / 454 |
| the two commonest band labels of a paper exchanged; band from a header or a frequency column | 2 / 625 |
| the same; band matched as a number on the line | 13 / 94 |
| limit flags inverted | 0 / 1654 |

The two accepted rows of the fourth line are the limits of SN 2011hs at 5.5
and 9.0 GHz on 2011 Nov 17, which the source prints with the same value in
both columns. The 13 of the fifth line are coincidences between a frequency
and another number of the line; that class is the weakest band test. For the
454 rows of the third line the year is fixed only by the explosion or
discovery date adopted in the CSV, which `tools/ingest_photometry.py` checks
for internal consistency and not against a source.

**Not covered.** The 18 objects of the first census; the 260 rows without a
machine-readable source; the identity of the source table itself (a row is
searched for in the whole paper); primary data reduction.

The source papers are not redistributed. `python tools/verify_transcription.py
--fetch` downloads the arXiv e-prints and the machine-readable table of
Bietenholz et al. (2021); two publisher tables (Alberdi et al. 2006, Table 1;
Soderberg et al. 2008, Supplementary Table 6; 104 rows) have to be saved by
hand, as the script explains.
