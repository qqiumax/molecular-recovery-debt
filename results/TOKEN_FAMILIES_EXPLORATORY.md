# Exploratory hierarchical (L0,L1,L2) token-family analysis, 4AKE discovery24 + validation18 (corrected)

**Date:** 2026-12-27 ~21:55. Script `46_token_families_4ake.py` corrected: raw Å coordinates are passed to ENSEMBITS descriptors (an intermediate run had incorrectly passed nm, making tokens invalid; all hierarchy files were deleted and re-extracted; corrected L0 arrays now match original saved L0 tokens exactly). 414,090 baseline+late occurrences; 230,050 late occurrences. Full tuples from frozen `encode_all` on 5-frame (10 ps) blocks. Actual shared-baseline per-residue late_norm. Exploratory, no FDR/multiple-testing control.

## Token tuple families and late residual association (corrected)
| Family definition | families total | with enough n both sets | corr mean late_norm discovery–validation |
|---|---:|---:|---:|
| exact (L0,L1,L2) | 58,405 | 617 | r=.670 |
| prefix (L0,L1) | 16,368 | 1058 | r=.628 |
| L1 family | 128 | 128 | r=.718 |
| L2 family | 128 | 128 | r=.615 |

Top exact families by discovery mean late_norm → validation (n_disc→n_val):
- **(502,39,87): 16.56→17.17 (n52→33)** — replicates; this is a C-terminal token family (L0 502 occurs exclusively at residue214 GLY in4AKE, and at C-terminal residue129 LEU in1AKI).
- (2033,114,125):15.48→11.56; (1660,111,72):14.34→12.44; (1580,84,42):14.16→5.49 (drops); (1147,26,30):12.93→14.30; (2014,12,9):12.91→10.17; (1807,115,84):12.90→10.61; (1343,69,114):12.69→8.29.
- Prefix (L0,L1) top: (502,39)17.00→16.91; (502,75)16.45→15.76; (502,127)16.29→17.86; several token502 prefixes dominate. L1 family top59:10.53→10.89,103:9.90→8.61,41:9.69→8.95,58:9.61→9.02. L2 family top88:10.40→8.84,48:9.63→10.31,4:9.52→9.97.

## Heat vs pressure late enrichment at exact family level (corrected)
Overall correlation of family log2(heat/pressure) enrichment discovery vs validation: **r=.159** (weak; similar to L0 .155). Some families are heat-enriched in discovery and remain directionally enriched in validation:
- **(1058,50,8)**: discovery heat26 vs pressure0; validation23 vs7 (log2 4.75→1.58);
- (1470,110,99): discovery29 vs5; validation26 vs17 (2.32→.58);
- (1927,31,69): discovery26 vs0; validation17 vs13 (4.75→.36, attenuates strongly);
- (930,51,111): discovery39 vs5; validation28 vs29 (2.74→−.05, flips); many other top discovery families flip in validation.

## Interpretation / caveats
- Full hierarchical families give moderate residual-association reproducibility (r≈.62–.72) but do NOT sharpen the overall heat-specific enrichment signal (r≈.16 only). A small number of sparse candidate families replicate direction; likely tied to local motifs/residue positions.
- **Cross-protein commonality:** the standout is token502/C-terminal residue: exact family (502,39,87) is the top replicated high-residual family in4AKE, and L0 token502 is the top shared hotspot token at C-terminal residue129 in1AKI (mean late_norm22.15; only heat-recovery occurrences in that 50-ps-block tokenization). This looks like a semantic terminal-motif token, not evidence of universal heat memory; terminal geometry/flexibility could inflate residual.
- No matched-block cross-protein family test yet; queued short-protocol panel uses10-ps blocks like4AKE and can be tokenized with encode_all for that test.
- Treat as hypothesis-generating candidate families, not a confirmed universal hotspot family.
