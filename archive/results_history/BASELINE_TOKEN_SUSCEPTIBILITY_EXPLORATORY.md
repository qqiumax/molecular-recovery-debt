# Baseline ENSEMBITS tokenizer features vs heat-specific torsion shift — CPU exploratory held-out check (negative)

**Date:** 2026-12-28 ~21:00. CPU-only script `57_baseline_tokenizer_smallpanel.py` (raw Å, DEV=cpu; tokenize **baseline frames0–100 only**, 20 five-frame blocks; no late/outcome used) and `58_baseline_token_susceptibility.py`; outputs `token_results/baseline_token_{residue,protein}_features.csv`, `baseline_token_vs_shift_per_residue.csv`, `baseline_token_shift_correlations.csv`. Trajectories:1UBQ remote1001–1004+local1101–1104,1VII remote+local,1CRN remote,1PGB remote; n per residue46–76, n=4/arm/cohort.

## What was tested (pre-outcome features; anti-circular by construction)
Baseline tokenizer usage per residue across20 baseline blocks: normalized Shannon entropy (token diversity across time), purity (max token frequency), dominant token; all at L0/L1/L2 hierarchy. Outcome from independent late window (frames300–425): heat-specific torsion contrast per residue = mean heat torsion shift − mean(pressure,sham shift), and absolute heat torsion shift. No late tokens or late residuals were used to construct features. Remote cohorts were treated as discovery and local cohorts as held-out replication where available; no residue selection by outcome.

## Result: no robust baseline-token susceptibility signal
- Across all protein/cohort/level/feature combinations vs **heat-specific torsion contrast**, Pearson p-values were all >.05; Spearman nominal p<.05 only1VII remote L2 purity rho=.335(p=.046)/entropy rho=−.316(p=.060), which did **not** replicate in1VII local (purity rho=.137,p=.426; entropy rho=−.152,p=.375).
- 1UBQ remote L2 purity rho=.214(p=.064) but local purity rho=−.087(p=.453) — opposite direction, no cross-cohort replication.
- 1CRN/1PGB remote all weak and nonsignificant (|rho|≤.18; Pearson p>.16).
- Even vs **absolute heat torsion shift**, no Pearson p<.05; weak rho around−.21..+.23.
- Protein-level token repertoire aggregated over baseline residues/blocks (normalized token entropy L0–L2 ~.60–.68; unique tokens per trajectory ~80–125 L0, ~94–122 L1/L2) is nearly identical across proteins/arms and does not track responder status (1PGB entropy slightly higher than1UBQ). n=5 protein-level is underpowered and not fitted.

## Interpretation
Baseline tokenizer diversity/purity summarizes local microenvironment token usage in this model, but in our small panel it does **not** identify residues with larger heat-specific backbone torsion shifts or predict responder proteins. This is consistent with earlier tokenizer negatives (token-ID classifier, family hotspot replication, matched-block token502 failure) and with the fact that heat-specific per-residue contrast did not replicate remote-vs-local (r≈−.22 for1UBQ,−.02 for1VII). It does **not** support reusing tokenizer tokens as a susceptibility predictor beyond generic geometry; a larger held-out protein set would be needed to rule out weak effects. Exploratory/negative only; no claim that ENSEMBITS encodes recovery history or mechanism. No git pushes.
