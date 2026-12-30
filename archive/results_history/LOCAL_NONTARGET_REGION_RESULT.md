# Local RTX3060 non-target region control complete12:03:40 (2026-12-30): heat−sham amplitude/R retained strongly, supporting anatomical-region specificity direction; n3 exploratory

All-stage restraint on27 residues outside coil+helix (52 torsions,k392.307692 mode all; total curvature20400 matching coil/helix), seeds1701–1703 heat/sham; completed12:03:40 (`nontarget_region DONE`, `LOCAL_STAGED_ALL_DONE`); `out_causal_local_staged/nontarget_region`; trace should be verified from files; outputs `panel_results/local_staged_all4_results.csv`, `mechanism_explore/local_staged_all4_torsion_per_trajectory.csv` (script128). Exploratory n3, posthoc timing/region block after primary failure; no causal proof.

## ENSEMBITS late_norm/R
| arm | seed1701 | seed1702 | seed1703 | mean±SD |
|---|---:|---:|---:|---:|
|heat late_norm|13.072|12.335|9.117|11.508±2.103|
|sham late_norm|6.856|8.843|8.818|8.172±1.140|
|paired heat−sham|+6.216|+3.493|+.299|**+3.336±2.962** (all3 positive)|
R heat−sham:+.645,+.478,+.394 →mean**+.505** (all3 positive). Exact one-condition sign-flip late two-sided p=.25 (all3 same sign; min for n3), observed-direction1.0; not significant but strong consistent direction.
## Torsion local nontarget
heat−sham shift+.0586,+.0367,−.0506 →mean**+.0149**; JS+.0478,+.0297,−.0141 →mean**+.0211**; TV+.0228,+.0126,−.0175 →mean**+.0060** (2/3 positive each; seed1703 negative). Nontarget−recovery-helix interactions: shift−.0322 p=.50; JS−.0079 p=.80; TV−.0288 p=.20 (n3, ns).
## Four-condition local staged summary (paired heat−sham late mean / R / torsion JS,TV)
| condition | late mean±SD | R | torsion JS/TV |
|---|---:|---:|---|
|recovery-only coil|+.005±3.439|+.243|−.0039/−.0113≈0|
|recovery-only helix|+1.611±1.565|+.414|+.0290/+.0347 (all3+)|
|perturb-only coil|+.149±.644|+.096|+.0025/−.0092≈0/mixed|
|non-target region all-stage|**+3.336±2.962**|**+.505**|+.0211/+.0060 (mixed positive mean)|

## Interpretation (final local control)
- **Anatomical region specificity direction supported on local:** non-target region stiffening (27 other residues, curvature matched) does NOT suppress heat−sham amplitude or R; heat−sham remains strongly positive (+3.336 all3 positive; R+.505 all3 positive), roughly similar direction to remote nontarget (+.901/R+.272 all3 positive; seed1701 huge). Target coil-restraint modes (recovery-only≈0; perturb-only+.149/R.096 low) and helix? recovery-only helix preserves strong positive late (+1.611), while non-target too preserves positive (+3.336); so "coil-targeted restraint lowers amplitude versus helix and non-target" gains cross-platform directional support (n3 each; local exact p high due variance; not significant).
- **Timing/stage specificity NOT supported locally:** local perturb-only coil torsion excess≈0 like recovery-only coil, unlike recovery-only helix positive; remote perturb-only was positive. Thus only **coil-region/restraint effect (target-specific, possibly active in perturb and/or recovery)** is cross-platform directional; strict "recovery-stage only" H2 is not replicated. Mechanisms could include carryover/ensemble effects from perturb-only coil, nonspecific coil stiffening, or low power/noise; cannot distinguish.
- Local four-condition comparisons with n3 and high variance; exact tests not significant; no causal establishment; primary all-stage local weak/nonsignificant remains prespecified primary. User subsequently authorized confirmation A (recovery-only coil vs helix, new seeds, remote+local combined, fixed n) at11:13/11:22; launched remote11:59:40 (seeds2001–2018) and local12:03:53 (seeds2101–2106) after nontarget completion; analysis pending, to be reported separately and pre-fixed primary hypothesis is simple coil vs helix effect (not strict timing if perturb-only contradicts).
