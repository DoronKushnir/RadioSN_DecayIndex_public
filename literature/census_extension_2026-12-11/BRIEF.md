# Brief: transcribe published radio photometry of supernovae

## Goal
We test an inequality on the optically thin radio decline of non-relativistic
supernova shocks: with F_nu ∝ t^b nu^(-alpha) after the radio maximum,
b >= -1.5(1+alpha). A census of 18 core-collapse SNe already exists
(1957D, 1970G, 1978K, 1979C, 1980K, 1986J, 1988Z, 1993J, 1994I, 1996cr,
2001gd, 2001ig, 2003bg, 2003L, 2004C, 2006jd, 2008iz, 2011dh). We now want
every other supernova for which b and alpha can be measured from published
tabulated fluxes. You are given a list of candidate objects. For each one,
decide whether it is eligible and, if so, transcribe its photometry.

## Eligibility rule (apply it literally and report the outcome per object)
An object is eligible if published, tabulated flux densities exist with
(a) detections at two or more frequencies, and
(b) at each of at least two of those frequencies, detections at two or more
    epochs after the light-curve maximum at that frequency (declining phase),
    with at least three such post-maximum detections in total beyond the
    minimum four, i.e. >= 5 post-maximum detections overall, and
(c) quoted flux uncertainties (or a stated rule for them, e.g. "5 per cent
    plus rms").
Relativistic, engine-driven events (GRB-SNe, SN 2009bb, SN 2012ap) are
transcribed but flagged `relativistic` in the report. Thermonuclear SNe are
out of scope.
If an object fails, say which clause fails and stop; do not transcribe it.
If you know of an eligible supernova that is neither in the existing 18 nor
in any candidate list (you only see yours), name it in your report with the
reference; do not transcribe it.

## What to transcribe
ALL published flux measurements of the object (rising phase, upper limits,
all frequencies), from the primary papers' tables. Prefer machine-readable
sources: VizieR/CDS tables, arXiv source or HTML (arxiv.org/abs, ar5iv),
journal HTML, ADS full text. If a table exists only as a scanned image you
cannot read reliably, say so and do not guess. NEVER reconstruct numbers
from memory, from figures, or from model parameters: every row must be read
from a table or explicit statement in a paper you opened in this session.
If two papers give the same observation (same date and band), keep both
rows and say so in `notes` (e.g. `same obs as <ref>`).

## Output per eligible object
Write `staging/<name>.csv`
(name lower case, e.g. `sn2004et.csv`, `ptf11qcj.csv`), comma separated,
header exactly:

    date_iso,age_yr,freq_GHz,flux_mJy,err_mJy,limit_flag,instrument,reference,notes

- date_iso: UT date YYYY-MM-DD of the observation (if the paper gives only
  days since explosion, compute the date from the adopted t0 and say
  `date from age` in notes).
- age_yr: (date - t0)/365.25, 4 decimals, t0 = adopted explosion date.
- flux_mJy, err_mJy: as published, in mJy. If the paper gives no error, leave
  err_mJy empty and explain in notes. Do not add systematic terms yourself;
  if the paper says its errors exclude a calibration term, record that in
  the report, not in the numbers.
- limit_flag: 0 detection; 1 upper limit (flux_mJy = the limit as published;
  notes say `3sigma` etc.).
- instrument: e.g. VLA-A, ATCA, GMRT, MERLIN, AMI-LA, ALMA.
- reference: ADS bibcode of the paper the row was read from.
- notes: free text without commas (use semicolons).
No commas inside fields. Rows sorted by date then frequency.

## Report per object
Append to `staging/REPORT_<your group letter>.md`
a section per candidate with:
- eligibility verdict and the clause that decided it;
- SN type, host, distance if given;
- adopted explosion date t0 and its source;
- every source used: ADS bibcode, authors, year, journal, volume, page, DOI,
  the table number transcribed, and the URL you read it from;
- number of rows, frequencies, age range;
- what the source papers say about when each band becomes optically thin
  (peak time per frequency, absorption model, any reported late break,
  flattening, rebrightening, spectral-index evolution, contamination by the
  host or by a second component, resolved-out flux in extended arrays);
- a suggested fit window (ages and frequencies) in which every band is past
  its maximum and declining, with the reason; and any published b (their
  beta) and alpha for comparison;
- anything you could not obtain or verify.

## Rules
- Report honestly. "Could not access" is a valid result; invented or
  approximate rows are not.
- After writing each CSV, re-open two or three rows against the source and
  confirm them; say in the report which rows you spot-checked.
- Do not write anywhere except the directory above. Do not run git.
- Outside requests must carry no personal or project information: use
  plain queries (object names, bibcodes) only.
