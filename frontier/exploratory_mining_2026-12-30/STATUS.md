# Open exploratory lead — status 2026-12-30

**Not confirmatory. Does not change Confirmation A. Not a final conclusion.**

`EXPLORATORY_MINING_RESULTS.md` and `EXPLORATORY_MINING_PLAN_2026-12-30.md` are the original post-hoc plan/interim report (~20:23–20:27), with tables under `tables/`. They mine existing 1UBQ AMBER trajectories only: 195 assembled, 192 torsion-matched, 96 paired torsion-complete. Candidate signals include:

- most paired late_norm variance is within-group trajectory/seed noise (descriptive ICC≈0–.18); compatible with n=3/n=6 sign instability, not proof no effect;
- amplitude change and torsion mixing co-vary across readouts (Δlate_norm vs Δtorsion JS r≈.686 across n=96), with PCA PC1 44.5%; ENSEMBITS descriptors are themselves derived from local backbone geometry, so shared geometry is expected and this is not independent proof or established mediation;
- later vector decomposition of Confirmation A suggests orthogonal residual may carry the covariance; post hoc, hypothesis-generating only;
- baseline-vs-difference/ratio correlations are partly mathematical coupling/regression-to-mean; no independent predictor established.

**Stale status correction.** The original files say the local unrestrained negative control is “running/ETA ~00:20”. The private project status log is newer and records:

`NO_RESTRAINT_LOCAL_START 2026-12-30T20:17:26.754…`
`NO_RESTRAINT_LOCAL_STOPPED_BY_USER 2026-12-30T20:27:14.441…`

Output directory contained only empty nested folders; zero trajectory files, zero-byte logs, no DONE line. It was stopped after ~9m48s. **M6 has no data; the negative control is incomplete, not running/completed/negative.** Optional M5 regional extension was not run. No new remote rental/tasks were launched by this curation.

Any future test of this candidate axis requires a fresh preregistered, adequately powered design with independent data; do not put it in the final-results section of a manuscript or grant as established.
