# Remote staged/region controls — exact paired tests (~06:30, 2026-12-30)

Exploratory exact sign-flip permutation tests on n3 paired heat−sham differences (2^3=8 sign allocations; two-sided p minimum .25 for a single condition; interaction/contrast n3vs3 min two-sided .10). Output `mechanism_explore/remote_staged_exact_tests.csv`. Inputs: staged_timing_results.csv, nontarget_results.csv, remote_repl_results.csv. Exploratory; no multiplicity adjustment across many contrasts.

## Single-condition paired heat−sham late_norm_split
| condition | n | mean Δ | SD | exact two-sided p | observed-direction p |
|---|---:|---:|---:|---:|---:|
|perturb-only coil|3|+.671|.929|.50|.25|
|recovery-only coil|3|−.069|.622|1.00|.50|
|recovery-only helix|3|+2.047|1.689|.25|.125|
|non-target region|3|+.901|2.892|1.00|.50|
|all-stage coil|3|−.441|.447|.25|.125|
|all-stage helix|3|+1.666|1.545|.25|.125|
(exact two-sided for n3 all-same-sign=.25; none of the single-condition mean differences reaches .05.)

## Pairwise condition contrasts (interaction ΔΔ, late_norm_split; exact two-sided p)
- all-stage coil − all-stage helix: −2.107, p=.10
- recovery-only coil − recovery-only helix: −2.116, p=.20
- recovery-only helix − all-stage coil: +2.488, p=.10
- perturb-only coil − recovery-only coil: +.740, p=.30
- perturb-only coil − recovery-only helix: −1.376, p=.30
- perturb-only coil − all-stage coil: +1.112, p=.20
- perturb-only coil − non-target: −.230, p=1.00
- recovery-only coil − non-target: −.970, p=.90
- recovery-only coil − all-stage coil: +.372, p=.60
- recovery-only coil − all-stage helix: −1.735, p=.20
- recovery-only helix − non-target: +1.146, p=.70
- all-stage helix − non-target: +.765, p=.70
- non-target − all-stage coil: +1.342, p=.90

## Calibration
Remote staged/timing/region patterns are directionally suggestive but **no individual n3 test or pairwise contrast reaches two-sided p<.05**; smallest p=.10. Do not overstate remote results as statistically significant. Power analysis (`POWER_ANALYSIS_FUTURE.md`) shows larger n needed for definitive tests; local same-platform controls (recovery_helix running, perturb/nontarget pending) are decisive for robustness.
