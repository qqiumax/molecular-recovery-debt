# Molecular recovery debt — a bounded heat-residual phenotype and a negative causal confirmation

**Curated research snapshot — 2026-12-30, evidence cutoff 20:27 Asia/Shanghai (UTC+8).**
**Computational study only; not peer reviewed; no experimental validation.** Public Git contains analyses, derived summaries, documentation and code, **not** raw DCD trajectories/tarballs/large arrays. This README replaces all earlier live-status banners; historical snapshots are isolated under `archive/`.

> **Definitive result — Confirmation A (n=24 paired seeds, 96 trajectories).** The protocol-frozen prediction was that recovery-only coil restraint would reduce the heat−sham late `late_norm_split` residual relative to matched helix restraint, i.e. paired interaction ΔΔ = coil−helix **< 0**. Observed **ΔΔ = +0.4447 (opposite direction)**, SD 2.4269, exact two-sided sign-flip **p=.3775**, bootstrap 95% CI **−.4971 to +1.3969**, standardized d=.183. Remote18 **+1.0929** (p=.0443 nominal, opposite) and local6 **−1.5002** (p=.1875) have opposite signs; the merged 24-pair result is primary. Secondary endpoints (`late_norm_shared`, R, torsion shift/JS/basinTV) are all null. All 96 trajectories pass trace/state QC. **The exploratory n=3 coil direction did not replicate; the coil-recovery causal hypothesis is not supported and is closed.** The CI includes small negative effects: this is not an equivalence or “zero effect” proof, and the opposite nominal remote result is not a confirmed universal harm.

**What survives, within scope:** in tested 4AKE and 1UBQ under a specific short protocol, transient heating leaves a higher late local-backbone-geometry residual than tested pressure/sham, with independent-seed/window/CA-RMSD support; matched quenching removes early bulk-temperature excess yet residual persists (1UBQ, n=3/arm); a second force field gives small-n directional support for ENSEMBITS/torsion, not global CA. Mechanistic readouts (Ramachandran substate redistribution, contact/H-bond turnover) are convergent accompaniments in the same trajectories, not independent causal proofs. **Not supported/withdrawn:** tokenizer history memory, transferable direction code, universal token hotspots, the 1PGB 420 K threshold switch (failed n=3→n=6 replication), static low-packing law, quasi-equilibrium/detailed-balance/firm ΔG language, universal strand dominance, and any confirmed coil-specific causal mechanism.

## Read in this order

| File | What it is |
|---|---|
| [`preprint/manuscript.pdf`](preprint/manuscript.pdf) | **Completed preprint draft, positive-main revision with full literature Background** (25 pages, 35 verified references; seven subsections of targeted background synthesis; main figures embedded inline in Results; main text reports confirmed positive phenotype only; all negative causal and exploratory analyses in Appendices A–C; seven figures; LaTeX source in `preprint/manuscript.tex`; not yet submitted) |
| [`EVIDENCE_LEDGER.md`](EVIDENCE_LEDGER.md) | **Single current claim ledger** — exact numbers, what is supported/withdrawn/exploratory, and canonical evidence paths |
| [`CONFIRM_A_FINAL_RESULT.md`](CONFIRM_A_FINAL_RESULT.md) | Final report of the decisive confirmation, including QC, all endpoints, interpretation and n=13 look disclosure |
| [`BOUNDED_STORY_AND_CLAIMS.md`](BOUNDED_STORY_AND_CLAIMS.md) | Final bounded synthesis/H1–H2 boundary; its title's “draft/pending” is an earlier header, the final 20:15 addendum is authoritative |
| [`HYPOTHESIS_TO_CONCLUSION.md`](HYPOTHESIS_TO_CONCLUSION.md) | Writing dossier (Chinese): eight substantive revisions from original hypothesis to final conclusion, with usable narrative wording and claims to avoid |
| [`evidence/README.md`](evidence/README.md), [`evidence/PROVENANCE.csv`](evidence/PROVENANCE.csv) | Guide to curated authoritative outputs; each file mapped to private source and SHA-256 |
| [`archive/README.md`](archive/README.md) | Historical/superseded material retained for provenance only |

## Current repository map

```text
.
├─ README.md
├─ EVIDENCE_LEDGER.md
├─ CONFIRM_A_FINAL_RESULT.md
├─ BOUNDED_STORY_AND_CLAIMS.md
├─ HYPOTHESIS_TO_CONCLUSION.md
├─ preprint/                              ← completed manuscript: manuscript.pdf, manuscript.tex, refs.bib, figures/, make_figures.py, README_PREPRINT.md
├─ CITATION.cff / LICENSE
├─ evidence/                              ← curated current evidence, stored outputs copied from private authoritative files
│  ├─ confirmation_A/                     ← n=24 frozen protocol, per-trajectory descriptors/torsion, primary/secondary stats, QC
│  ├─ replication_and_controls/           ← 4AKE final validation, 1UBQ standard, matched quench, CHARMM36 directional, stored numeric audit
│  └─ negative_findings/                  ← 1PGB replication failure, final dose model, 4AKE opposite causal generalization
├─ frontier/
│  └─ exploratory_mining_2026-12-30/      ← post-hoc candidate lead only; NOT confirmatory, does not alter final result
├─ code/                                  ← scripts/queues 01–133 (with gaps), retained as the computational record
└─ archive/
   ├─ reports_history/                    ← dated historical reports + pre-curation README snapshots
   ├─ results_history/                    ← complete earlier mixed results snapshot, including interim/backup/v1/partial tables
   ├─ project_setup_history/              ← early docs/plans/status
   └─ early_figures_snapshot_2026-12-27/  ← early figures; no final Confirmation A figure exists
```

## Evidence status in one view

- **Final confirmatory result:** `evidence/confirmation_A/confirm_A_primary_results.csv`, row `late_norm_split, descriptor, all, n=24`; per-trajectory local24 + remote72 descriptor rows = 96 trajectories; torsion96 rows. Raw local/remote DCDs are private-only.
- **Bounded positives:** 4AKE final validation n=8/arm `late_norm_split` 10.276 heat vs 8.334 pressure / 8.558 sham, exact p=.000622; 1UBQ standard combined n=8/arm 11.685±1.092 vs 9.653±.795 / 9.251±.917, AUC .984. Matched 1UBQ380 quench n=3/arm: first100ps recovery T≈301.59/301.55/301.60 K yet heat late residual 11.277 vs 8.883/8.201. CHARMM36 local n=3 direction heat10.587>pressure7.045/sham7.685, exact two-sided p=.10/.20; small n, directional only, CA force-field/platform-dependent.
- **Withdrawn/negative:** original raw-L0 token+microenv 4AKE classification BA .4167, p=.281; cross-fitted direction templates fail; 1PGB original 420 K n=3 strong signal (late12.041±1.668) not replicated by independent n=6 (9.635±1.902; new420 vs380 p=.2015); dense grid non-monotone, models favor weak gradual trend not threshold. Low packing null after controls. Causal coil-restraint local final n6/n6 ΔΔ−.395 p=.561 weak/unconfirmed; 4AKE generalization ΔΔ+.555 opposite. Confirmation A final null/opposite closes the line. Never cite the superseded provisional −.723 n6-vs-n5 as final.
- **Open only:** `frontier/exploratory_mining_2026-12-30/` is post-hoc mining of existing data: variance heterogeneity and candidate amplitude–torsion covariance axis carried mainly by orthogonal residual; shared geometry with ENSEMBITS, not independent mediation. See its `STATUS.md`. **The planned local unrestrained negative control was stopped by the user after ~10 min; it produced zero trajectories/results and M6 was not run.** Older report wording that it was “running” is stale. No active compute job is assumed by this repo.

## Reproducibility, limits and curation notes

- Short protocol: Amber14/TIP3P explicit solvent, 0.15 M NaCl, OpenMM; 2 ns warm-up, 200 ps baseline, 150 ps perturb (heat380 K / pressure5000 bar / sham300 K), 500 ps recovery at300 K/1 bar, 2 ps frames, 425 frames. Primary EOF is ENSEMBITS-derived local geometry; late window is recovery250–500ps (frames300:425, absolute600–850ps). Raw late_norm units are descriptor-scale, not cross-protein calibrated. Readouts are computational, not experimental observables.
- 1UBQ standard n=8 combined cohort: remote half is CUDA mixed, local half is **OpenCL mixed**, not both CUDA. Later local causal/confirmation runs are CUDA. CHARMM36 values are not pooled with AMBER.
- S4/early reports had a coordinate-unit bug in some token/1UBQ token scripts; invalid interim outputs were replaced/archived. Some token/hierarchy errors and p-value convention corrections are documented in archived final reports; current ledger numbers follow the stored final audit/CSV. Public raw arrays are not included, so full raw-to-result reproduction requires the private complete record.
- Public `code/` remains at repository root because scripts and historical docs refer to it; code is provided as record, not as a standalone one-command pipeline. Archived docs are verbatim historical snapshots with pre-curation relative paths; use `EVIDENCE_LEDGER.md` and `evidence/` for current pointers.
- Curation on 2026-12-30 moved historical/mixed material into `archive/`, deduplicated verified identical root/report copies, and promoted curated current outputs into `evidence/`. It did not rewrite Git history, alter raw data, or rerun simulations/statistics. See citation metadata in `CITATION.cff`.
