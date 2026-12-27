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
