# Exploratory L0 token hotspot analysis (4AKE discovery24 + validation18)

**Date:** 2026-12-27 ~21:35. Source: saved L0 token IDs (`results/tokens/*.npz`, validation `validation_results_smoketest/tokens`; baseline20 blocks, perturb15, late25; 5-frame blocks=10 ps in short protocol) and actual-descriptor per-residue shared-baseline late_norm. Outputs `mechanism_results/token_hotspot_summary.csv`, `token_heat_enrichment.csv`. Exploratory, no multiple-testing correction, no noise-floor/flexibility control yet.

## Mean late_norm associated with token occurrences (tokens with >=40 discovery and >=30 validation late occurrences; 483 tokens)
- Correlation of token mean late_norm discovery vs validation: Pearson r=.651, Spearman .66.
- Top high-residual tokens (mean late_norm discovery / validation; main residues):
  - token502: 16.78 / 17.09; residue214 only (C-terminal). Arm-specific discovery heat19.58/pressure14.67/sham16.20; validation17.09/16.33/17.91 → high in all arms, not heat-specific.
  - token475: 14.05 / 16.06; residues122/79/73; arm-inconsistent.
  - token712: 13.81 / 12.29; residue211 only; discovery heat16.71/pressure11.49/sham9.09; validation15.79/9.55/11.41 → heat higher both.
  - token634: 12.77 / 11.34; residues60/156/112; arm-inconsistent.
  - token691: 12.27 / 12.71; residues119/120; discovery heat14.2/pressure7.97/sham10.13; validation14.05/13.52/8.08.
  - token1411: 12.69 / 11.98; residues119/211/173.
- Tokens are strongly tied to specific residue positions of 4AKE; "high-residual token" is not yet a general token family.

## Heat-vs-pressure late token enrichment (counts; >=20 combined occurrences per dataset)
- Overall log2 heat/pressure enrichment across tokens correlates only r=.155 between discovery and validation: no global vocabulary shift.
- Heat-enriched in both directions: token816 (res119) discovery31 vs pressure0; validation32 vs1. token840 (res121) 35 vs1; validation45 vs8. token7 (res138) 80 vs16; validation19 vs3. token727 (res60) 79 vs0; validation32 vs15. token712 (res211) 85 vs21; validation14 vs6. token691 (res119/120) 38 vs13; validation18 vs16.
- Many top depleted tokens flip in validation (e.g.1413 discovery0 heat vs64 pressure; validation25 vs8), so enrichment is not uniformly robust; only a small candidate set replicates direction.

## Caveats / next tests
- L0 token IDs alone; hierarchical L1/L2 token families not yet extracted.
- Single sequence/fold (4AKE): same token ID can be tied to fixed residue position and local structure; cross-protein tokenization (1AKI and queued small-protein panel) is required to test whether hotspot token IDs/families transfer across proteins or merely mark residue-specific motifs.
- Need baseline token-frequency/flexibility/noise-floor controls, FDR, and pre-specified hotspot definitions on discovery with independent validation.

## Cross-protein check in existing 1AKI long-recovery trajectories (`45_tokenize_1aki_existing.py`)

Tokenized all12 existing 1AKI long trajectories with frozen ENSEMBITS L0 (5-frame blocks=50 ps because 1AKI long DCD frames are spaced10 ps; baseline4 blocks, perturb3, recovery60 blocks; 129 residues; 103,716 token occurrences total). Late_norm for token association = actual-descriptor last500ps minus baseline.

- **None of the 4AKE candidate tokens (502,475,712,634,691,1411,816,840,7,727) occurs even once in the 1AKI token set** (0/103,716 occurrences under these blocks).
- 1AKI top residual-associated tokens: 1297 (mean late_norm3.74, n51), 1871 (3.60, n876), 1170 (3.57, n196), 1013 (3.53, n341), 1430 (3.47, n27), 725 (3.35, n763), 898 (3.34, n405), 1786 (3.32, n421), 2015 (3.28, n955), 857 (3.23, n2137), 1145 (3.22, n2628), 1922 (3.21, n1828).
- 1AKI heat-enriched recovery tokens (n>=10; log2 heat/pressure): 1271(1.74),350(1.38),1297(1.06),151(1.02),630(1.00),1363(.62),233(.62),1749(.54),710(.49),1362(.31),402(.31),725(.26),1922(.25),1871(.24). No overlap with the 4AKE heat-enriched candidate set.
- Caveat: 1AKI long-recovery tokens use 50-ps blocks (5×10ps) whereas 4AKE short-protocol tokens use 10-ps blocks (5×2ps); tokenizer ensembles over different time spans, so token-ID absence cannot be interpreted as proof of no shared semantic family. A matched 10-ps-block cross-protein comparison requires tokenizing the queued short-protocol small-protein panel (2-ps frames) or generating matched 1AKI short trajectories.
- Bottom line: at the L0 token-ID level, there is no evidence so far of a universal hotspot token/family shared between 4AKE and 1AKI; 4AKE candidate tokens are sequence/position-associated. This is a negative cross-protein token result (with time-block caveat), not a positive general mechanism.
