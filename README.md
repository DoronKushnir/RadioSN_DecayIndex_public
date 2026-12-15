# The radio decay-index floor

Code and data for *How fast can a radio supernova fade?*
(D. Kushnir, MNRAS, in preparation).

For an optically thin synchrotron light curve $F_\nu\propto t^{\,b}\nu^{-\alpha}$
from a non-relativistic shock that does not lose momentum, in any
circumstellar density profile $\rho\propto r^{-k}$ with $k<3$ and for a fixed
electron-injection cutoff, the decline cannot be steeper than

$$b \ge -\tfrac32\,(1+\alpha).$$

The repository contains everything needed to reproduce every number, table
and figure of the paper: the archived photometry of 57 core-collapse radio
supernovae, the fitting and inversion scripts, the symbolic checks of the
analytic results, and the figure scripts.

## Quick start

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python run_all.py          # regenerate all results and figures (~1 min)
python -m pytest tests     # check them against the stored results
```

Developed with Python 3.14, numpy 2.5, scipy 1.18, matplotlib 3.11,
sympy 1.14 and astropy 8.0; nothing depends on recent features of these
packages. Results agree with the stored ones to floating-point round-off.

## Examples

```bash
# apply the floor to one measured decline (b, alpha, optional VLBI m)
python examples/floor_calculator.py -3.61 0.65 --m 0.69

# refit one supernova from its photometry table, all documented windows
python examples/fit_one_supernova.py sn1986j
```

The first prints, for the SN 1986J shell, a margin of $-1.14$ below the
floor, and shows that with the VLBI expansion index the decline would require
$k=3.6>3$, i.e. no solution. The second reproduces the corresponding rows of
the census table from `data/sn1986j.csv`.

## What produces what

All scripts are in `code/` and are run from that directory (`run_all.py`
does this). Printed output is stored in `code/*_output.txt`, machine-readable
results in `data/*.json`, figures in `figures/`.

| Paper | Script | Output |
|---|---|---|
| Section 2: the floor, the regime lines, the inversion for $k$, the GRB and kilonova slopes | `theory_checks.py` | `theory_checks_output.txt` |
| Section 2.3: cooling, moving injection cutoff, absorption, varying microphysics | `cooling_injection_checks.py`, `escape_route_checks.py` | `data/cooling_injection_checks.json`, `data/escape_route_checks.json` |
| Section 2.3: fossil (post-interaction) fading band | `fossil_model.py`, `fossil_homology_checks.py` | `data/fossil_geometry_results.json` |
| Section 2.4, Fig. 1: regime map | `fig_regimes.py` | `figures/fig_regimes.pdf` |
| Section 3, Table 1: census of 57 core-collapse radio SNe | `bound_test.py` with the fit windows in `cases.py` and `cases_extension.py` | `run_output.txt`, `data/census_results.json` |
| Section 3.2, Tables B1-B2 (robustness of all 57 fits; sources of the photometry): dependence of each census fit on likelihood, censored upper limits, a 5 per cent error floor, frequency range and single dates | `robustness.py` | `robustness_output.txt`, `data/robustness_results.json` |
| Tables 1, 2 and B1 as LaTeX rows | `make_tables.py` | `tables_output.tex` |
| Fig. 2: census on the $(\alpha,b)$ plane | `fig_census.py` | `figures/fig_census.pdf` |
| Section 4, Table 2: VLBI over-determined test | `vlbi_test.py` | `vlbi_test_output.txt`, `data/vlbi_results.json` |
| Fig. 3 | `fig_vlbi.py` | `figures/fig_vlbi.pdf` |
| Section 5: fossil interpretation of the violators | `case_studies.py` | `case_studies_output.txt` |
| Section 5: SN 1970G in VLASS (upper limit) | `sn1970g_archive.py` | `sn1970g_archive_output.txt` |
| Section 6, Table 3: TDEs, FBOTs, SN 2020eyj, GRB afterglows | `extensions.py`; `transient_refits.py` fits the published fluxes in `data/transient_refits.csv` | `extensions_output.txt`, `data/transient_results.json` |
| Fig. 4 | `fig_transients.py` | `figures/fig_transients.pdf` |
| Section 7: SN 1979C forecast and what a new epoch decides | `proposal_sn1979c.py` | `proposal_sn1979c_output.txt`, `data/proposal_results.json` |
| Section 7, last paragraph: what a new epoch adds for the other objects near the floor | `followup_candidates.py` | `followup_candidates_output.txt`, `data/followup_candidates.json` |
| Section 3.1: the candidate ledger (116 objects, one recorded decision each) | `tools/build_candidate_ledger.py` (`--fetch` downloads the flux table of Bietenholz et al. 2021 from the publisher and checks its SHA-256) | `data/candidate_ledger.csv`; search reports and transcribed tables in `literature/census_extension_2026-12-11/` |
| Appendix B: field-by-field comparison of the transcribed fluxes with the tables of the source papers (`--fetch` downloads the sources that can be downloaded; `--selftest` runs negative controls) | `tools/verify_transcription.py` | `code/verify_transcription_output.txt`, `data/transcription_check.csv` |
| Section 3.1: data at the fitted frequencies after each window | `window_ledger.py` | `window_ledger_output.txt`, `data/window_ledger.csv` |
| Section 3.1: source manifest of the headline fits (checked by `robustness.py`) | `headline_sources.py` | |
| Section 4: expansion-informed margins for the alternative selections | `vlbi_test.py` | `vlbi_test_output.txt`, `data/vlbi_variants.json` |
| Section 7: SN 1979C in VLASS | `vlass_sn1979c.py` | `vlass_sn1979c_output.txt`, `data/vlass_sn1979c.json` |
| Fig. 5 | `fig_proposal.py` | `figures/fig_proposal.pdf` |
| Appendix: light curves and fit windows of all 57 objects | `fig_lightcurves.py` | `figures/fig_lightcurve_*.pdf`, `data/lightcurve_fit_manifest.json` |

`plot_style.py` sets the figure fonts.

## Data

- `data/sn*.csv`: the photometry of each supernova, transcribed from the
  original publications. Each row carries its epoch, frequency, flux, error
  and a note with the source and reduction. Every row has a persistent
  identifier (`obs_id`); `cases.py` names excluded rows by identifier, and
  `bound_test.py` refuses a selection with two rows at the same date and
  frequency unless the pair is declared independent. The selection of optically thin
  windows, and the reason for every choice, is documented in `code/cases.py` (the 18 objects of the first census) and `code/cases_extension.py` (the 36 objects added from the wider literature search, with the eligibility rule and the candidates examined and not fitted).
- `data/cutouts/`: the public survey images used for forced photometry of
  SN 1979C and SN 1970G (VLASS 3 GHz Quick Look and Single Epoch cutouts from
  NRAO, served by the CADC; one LoTSS DR2 cutout). `code/fetch_cutouts.py`
  downloads them again, and also fetches the wider SN 1979C cutouts
  (24 MB, not stored) used for a flux-scale cross-check. Run it once before
  `run_all.py` to reproduce that cross-check; without it everything else is
  unchanged.
- Literature values that enter the analysis directly (VLBI expansion
  indices, transient decline and spectral indices, GRB slopes) are listed
  with their references in `code/vlbi_test.py` and `code/extensions.py`.

## Tests

`python -m pytest tests` runs two groups of checks (about 15 s):

- `test_formulas.py`: the closed-form results (the floor as the infimum over
  driven and decelerating shocks, the Sedov-Taylor lines, the $m$-informed
  floor, the inversion for $k$ and $n$, the fossil band).
- `test_reproduce.py`: reruns the analysis in a temporary copy and compares
  every stored result file with the fresh one.
