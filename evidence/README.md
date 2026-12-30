# Curated evidence layer

This folder contains **read-only convenience copies of stored authoritative outputs**, extracted on 2026-12-30 for reading, citation and writing. Nothing here was recomputed. Each file's private source path, role, size and SHA-256 are recorded in `PROVENANCE.csv`; every copy matched its source at extraction.

## confirmation_A

The decisive final experiment (n=24 paired seeds; 96 trajectories). Start with the repository-root `CONFIRM_A_FINAL_RESULT.md`, then use `confirm_A_primary_results.csv` row `late_norm_split, descriptor, all, n=24`. Per-trajectory descriptor inputs: local 24 rows + remote 72 rows = 96. Torsion secondary: 96 rows. Probe/restraint QC is in `confirm_A_QC_trace_summary.csv`. The protocol was frozen before outcomes; see `CONFIRM_A_PROTOCOL.md`.

## replication_and_controls

- `FINAL_VALIDATION_24.md`, `validation_results_FINAL24.json`: 4AKE independent-seed final validation n=8/arm. The renamed JSON is the stored authoritative validation summary.
- `PANEL_1UBQ_COMBINED.md`, `panel_1ubq_combined.csv`: 1UBQ standard short-protocol cohort, remote + local n=8/arm. Local raw summary is OpenCL mixed; only remote is CUDA.
- `QUENCH_CONTROL_RESULTS.md` and `quench_1UBQ380/`: final report includes earlier 4AKE tests and the final matched 1UBQ380 quench (n=3/arm, bulk temperature matched early, residual persists). Cite the 1UBQ380 matched section for the strongest quench statement.
- `CHARMM36/`: local and remote n=3 directional second-force-field results; small n, ENSEMBITS/torsion directional support only, CA platform-dependent.
- `NUMERIC_AUDIT_SNAPSHOT.md`: stored audit snapshot of final endpoint p values, not a new computation.

## negative_findings

- `FINAL_DENSE_GRID_REPLICATION_RESULT.md`: independent 1PGB 420 K n=6 failed to reproduce the original n=3 strong signal; full grid non-monotone.
- `FINAL_DOSE_RESPONSE_RESULT.md`: final stored model comparison favors weak gradual/linear high-temperature trend, not threshold/sigmoid.
- `4AKE_GENERALIZATION_RESULT.md`: independent-protein causal test opposite prediction; n=3 paired seeds per condition.

## Not in this folder

This is a curated evidence layer, not the whole archive. Historical drafts, superseded ledgers/tables, exploratory n=3/n=6 results, the post-hoc mining follow-up and raw trajectories are kept separately and are graded in `../EVIDENCE_LEDGER.md`. Public Git does not include raw DCD/tar/large arrays.
