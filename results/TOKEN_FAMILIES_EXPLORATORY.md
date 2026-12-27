# Exploratory hierarchical (L0,L1,L2) token-family analysis, 4AKE discovery24 + validation18

**Date:** 2026-12-27 ~21:45. Script `46_token_families_4ake.py` (encoding completed; summary computed separately from saved `hierarchy_occurrences.pkl`, 414,090 baseline+late occurrences, 230,050 late occurrences). Full tuples from frozen ENSEMBITS `encode_all` on 5-frame (10 ps) blocks. Actual-descriptor shared-baseline late_norm per residue. Exploratory, no FDR/multiple-testing control.

## Token tuple families and late residual association
| Family definition | # families | # with enough n both sets | corr mean late_norm discovery–validation |
|---|---:|---:|---:|
| exact (L0,L1,L2) | 8235 | 824 | r=.630 |
| prefix (L0,L1) | 1697 | 464 | r=.631 |
| L1 family | 126 | 111 | r=.610 |
| L2 family | 128 | 121 | r=.703 |

Top exact families by mean late_norm discovery → validation:
- (1746,28,47): 16.71→9.26 (n34→22) — drops;
- (1949,81,20): 16.63→14.06 (n29→25) — retains high;
- (1297,73,59): 16.21→12.36 (n32→44);
- (1030,72,73): 14.72→11.15;
- (880,63,48): 14.56→12.29;
- (1589,94,37): 14.27→12.56.
Rank correlation is moderate but absolute family residual shifts between cohorts; top families not uniformly stable. L2 family top:59(13.56→11.67),88(10.77→8.88),53(10.43→9.99),43(10.23→10.01), etc.

## Heat vs pressure late enrichment at exact family level
Overall correlation of family log2(heat/pressure) enrichment discovery vs validation: **r=.186** (weak, similar to L0 .155). A few exact families are heat-enriched in both:
- (1291,7,49): discovery heat40 vs pressure3; validation heat13 vs pressure2 (log2 3.36→2.22);
- (1491,13,82): discovery63 vs8; validation26 vs1 (2.83→3.75);
- (1678,70,68): discovery52 vs7; validation24 vs1 (2.73→3.64);
- (1297,73,59): discovery28 vs4; validation14 vs6 (2.54→1.10);
- (1589,94,37): discovery23 vs1; validation10 vs7 (3.58→0.46, attenuates).
Many other top discovery families flip direction in validation (e.g.,66/1/66 3.17→−0.28;384/93/75 2.86→−1.00).

## Interpretation / caveats
- Full hierarchical families do not sharpen the global heat-specific enrichment signal beyond L0 (overall r ~.19 vs .155); a handful of sparse candidate families replicate direction, but multiple testing/sparsity/baseline usage/flexibility/noise floor are uncontrolled.
- Families are still tied to 4AKE residue positions/local motifs; no matched-block cross-protein family test yet (1AKI long used 50-ps blocks and L0-only; queued small-protein short-protocol panel uses 10-ps blocks and can be tokenized with encode_all for a true matched cross-protein test).
- Treat as hypothesis-generating candidate families, not a confirmed universal hotspot family.
