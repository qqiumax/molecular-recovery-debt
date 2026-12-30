# Exploratory L0 token hotspot analysis (4AKE discovery24 + validation18; cross-protein 1AKI)

**Date:** 2026-12-27 ~21:55 (corrected after unit bug found in new 1AKI token script; original 4AKE token files from `01_tokenize_confirm.py` were always raw Å and valid). Scripts `45_tokenize_1aki_existing.py` corrected to feed raw Å coordinates to ENSEMBITS descriptors; all 1AKI tokens re-extracted. Results below replace an earlier invalid 1AKI run.

## 4AKE: high-residual tokens (L0; original tokens valid)
Token occurrences in late recovery weighted by actual shared-baseline late_norm of the residue. 483 tokens with >=40 discovery and >=30 validation late occurrences: token mean late_norm correlation discovery–validation Pearson r=.651, Spearman .66.

Top high-residual tokens (mean late_norm discovery/validation; residues in4AKE):
- token502: 16.78/17.09; residue214 only (C-terminal **GLY**). Arm-specific discovery heat19.58/pressure14.67/sham16.20; validation17.09/16.33/17.46 → high in all arms, not heat-specific.
- token475: 14.05/16.06; residues122/79/73; arm-inconsistent.
- token712: 13.81/12.29; residue211(LYS); discovery heat16.71/pressure11.49/sham9.09; validation15.75/9.55/11.41 → heat higher both, but token712 absent from 1AKI.
- token634: 12.77/11.34; arm-inconsistent. token691:12.27/12.71; residues119/120. token1411:12.69/11.98; residues119/211/173.

## 4AKE: heat-enriched late tokens (counts heat/pressure)
Overall log2 heat/pressure enrichment across tokens correlates only r=.155 discovery–validation. Directionally replicated candidates: token816(res119 ARG):31/0→32/1; token840(res121 VAL):35/1→45/8; token7(res138 ASN):80/16→19/3; token727(res60 THR):79/0→32/15; token712(res211 LYS):85/21→14/6; token691:38/13→18/16. Many top-depleted tokens flip in validation. Exploratory, no FDR/noise/flexibility control.

## Cross-protein 1AKI long trajectories (corrected)
Corrected tokenization: 12 trajectories, raw Å descriptors, 5-frame blocks=50 ps (baseline4 blocks, perturb3, recovery60; 129 residues; 103,716 token occurrences). Because 1AKI long frames are 10 ps vs4AKE short2 ps, block durations differ (50 vs10 ps); token statistics not perfectly matched.

- 1AKI top residual-associated tokens: 1484(mean late_norm45.58,n25,1 residue),1175(29.28,n60),1478(26.99,n130),**502(22.15,n55)**,1134(21.59,n147),155(15.48,n23),1601(15.42,n21),593(14.99,n353),...
- **Token502 is the one striking shared hotspot token across both proteins**: in1AKI it appears **only at residue129 (C-terminal LEU)** and only in heat recovery (55 occurrences, all from heat arm; 0 in pressure/sham/baseline/perturb in this tokenized set), mean late_norm22.15. In4AKE token502 is also exclusively the C-terminal residue214 (GLY), present in all arms, high residual.
- Other4AKE candidates in corrected1AKI: 475 n1;691 n10 (res114/97);1411 n26(res113);840 n2;712/634/816/7/727 absent. 153 tokens occur enough in both proteins; their mean late_norm rank correlation only rho=.076 (Pearson .125) → no general cross-protein mapping of residual-associated token identity.
- 1AKI heat-enriched recovery tokens:502(55/0, log2 heat/pressure5.81),619(23/0,4.59),379(17/0,4.17),566(18/1,3.25),455(23/2,3.00),260(10/1,2.46),1014(15/2,2.42),572(9/1,2.32),918(12/2,2.12),155(12/2,2.12),1022(110/26,2.04),1808(40/10,1.90).

## Interpretation
- The strongest cross-protein commonality is **token502 ↔ C-terminal residue** (4AKE GLY214;1AKI LEU129) with high late residual. This is a plausible semantic token motif (C-terminus/terminal local geometry) rather than a universal heat-memory token; in4AKE it is high in all arms; in1AKI it appears only in heat recovery, which needs matched-block validation. Terminal residues have special backbone geometry/flexibility and may be noise-prone.
- Apart from token502, there is no evidence of a shared universal hotspot token between4AKE and1AKI; most4AKE candidates are sequence-position-specific.
- Need matched 10-ps blocks across proteins (queued short-protocol panel) and full L1/L2 family analysis before claiming a universal hotspot token family. See `TOKEN_FAMILIES_EXPLORATORY.md` for corrected 4AKE hierarchy results.

### Matched 10-ps-block check using existing 1AKI pilot trajectories (negative for token502 universality)

Existing `out_pilot_1aki` trajectories (seeds101/202/303 × sham/heat/pressure, 400 ps protocol: baseline50 ps, perturb150 ps, recovery200 ps; 200 frames at2 ps) were tokenized with the same 5-frame=10 ps blocks as the 4AKE short protocol (360 residue129 token occurrences). At 1AKI C-terminal residue129:
- L0 token **1959** occurs in **358/360** blocks (L1=84; L2 mostly91 or28);
- token502 occurs only **2 times**, both in heat perturb; it never occurs at residue129 during recovery in these pilot trajectories.
- Therefore the token502↔C-terminus association seen in the 1AKI long-recovery 50-ps-block tokenization is **not stable across block durations/protocols**. It is not a universal semantic C-terminal hotspot token. The earlier token502 observation is block-time/context dependent and should not be presented as cross-protein replicated.
- Broad conclusion after this check: within4AKE short-protocol trajectories there are moderate token/family residual associations and some heat-enriched candidates, but there is currently **no replicated cross-protein hotspot token/family**; token identities are strongly tied to local context, protein sequence/residue position, and block timescale.
