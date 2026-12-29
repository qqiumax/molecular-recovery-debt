# Addendum to OVERNIGHT report (2026-12-30 ~01:25): final same-platform 1UBQ n6/n6 primary result is weaker (ΔΔ−.395, p=.561); GPT commentary audit and accepted pivot

**Supersedes the provisional coil n6 vs helix n5 numbers (ΔΔ−.723) in the overnight report.** All other data/tables (matched quench, CHARMM,4AKE, energy, prediction, reviewer action plan) remain as in `PROJECT_REPORT_2026-12-30_OVERNIGHT.md`. Not peer reviewed; computational only.

## 1. Final local same-platform 1UBQ n6/n6 (experiment closed)
helix_local seed1706 completed~01:19: heat late_norm8.751/R.258/CA.817; sham late8.984/R−.033/CA.800 → paired heat−sham**−.234**. `HELIX_LOCAL_EXPAND_DONE`; local queue moved to local CHARMM36.
- coil n6 late heat8.963±.832/sham7.955±1.458; paired heat−sham+1.062,+1.572,−.324,+1.316,+.087,+2.332 → mean**+1.007±.979**, n6.
- helix_local n6 heat10.051±1.101/sham8.649±.508; paired+2.551,+.267,+2.974,+.695,+2.162,**−.234** → mean**+1.403±1.329**, n6.
- **Primary ΔΔ=coil−helix=1.007−1.403=−.395** (final; H1 predicted<0). Direction still negative but small; exact randomization two-sided**p=.561** / observed-direction one-sided**p=.280** (924 allocations); not statistically significant/underpowered.
| endpoint | coil h−s mean | helix h−s mean | ΔΔ | exact two-sided p (924) | interpretation |
|---|---:|---:|---:|---:|---|
|late_norm_split (primary)|+1.0072|+1.4027|**−.3954**|.5606|weak direction only; small magnitude/CI wide|
|R_split|+.2716|+.2687|+.0029|.9805|null|
|CA RMSD late Å|+.2109|+.0122|+.1987|.3139|opposite/noisy|
|mean shift|+.0095|+.0281|−.0186|.0758|direction, not significant|
|JS|+.0105|+.0230|−.0125|.1515|direction, not significant|
|basinTV|+.0074|+.0180|−.0106|.1753|direction, not significant|
|late_norm_shared|+1.1711|+1.4281|−.2570|.7554|same direction weak|
- absolute mean late: coil heat8.963/sham7.955 (ratio1.1266); helix heat10.051/sham8.649 (ratio1.1622). Coil lowers absolute levels too (nonspecific dampening); ratio difference small.
- Leave-one-pair-out ΔΔ remains negative but can become near0: drop coil seeds →−.406,−.508,−.129,−.457,−.211,−.660; drop helix seeds →−.166,−.622,−.081,−.537,−.244,−.723. Range−.081 to−.723. Not single-seed driven in sign, but magnitude/CI fragile.
- Manipulation passes all trajectories (coil arm targeted coil R .9942–.9952 vs helix-target .9845–.9864; helix arm helix-target .9967–.9970 vs coil-target .9770–.9778).
- **Final interpretation:** preregistered primary is directionally supportive but now **weak (|ΔΔ|≈.40, ~28% relative helix excess) and statistically unconfirmed**; secondary torsion shift/JS/TV same direction but none two-sided<.05 after final pair; R null; CA opposite; all-stage restraint energy/force/per-torsion k not matched and nonspecific dampening present. **H2/coil-specific torsional causal mechanism not established; protocol-level ENSEMBITS amplitude effect also only weak/inconclusive.** Do not quote provisional−.723 or nominal secondary p<.05 as final. Essential staged same-platform controls (recovery-only coil/helix, perturb-only coil, non-target) now run locally after CHARMM; remote dose/staged continue.

## 2. Audit of user-supplied GPT commentary (strategic direction accepted; corrections)
### Accepted/strong
- Findings hierarchy: (1) robust heat-pulse late ENSEMBITS phenotype (1UBQ foundation, matched quench, CHARMM directional,4AKE validation); (2) structural-context dependence promising; (3) torsional causal mechanism not established/open question. Final n6/n6 makes (3) even weaker, supporting the pivot.
- Pivot central question to **protein-dependent secondary-structure/local-microenvironment thermal response regimes** (helix/strand/coil continuous dominance index, baseline architecture predictors, time-resolved response, hierarchical trajectory/protein statistics, protein-level held-out validation; no premature classification from2 positives/ML expansion; staged causal tests only after identifying regimes). Do not abandon thermal perturbation; drop recovery-debt as manuscript center.
- Finish existing dataset and controls first; no large new restraint collection; CA dissagreement does not prove ENSEMBITS superiority—validate against torsion/Hbond/contact physics.
### Corrections needed before reusing commentary
1. **Mislabeled data:** GPT states4AKE contact-distribution changes/TV coil.0854/β-strand.1071/helix.0251; these are actually **4AKE validation torsion substate TV** (script91; `4AKE_STRUCTURAL_LOCALIZATION.md`). Heavy-contact/Hbond changes are separate readouts; correct label before citing. The ordering (strand>coil>helix for torsion TV) is correct; helix shift/JS small increases were significant (helix buffered not inert).
2. **Outdated causal numbers:** GPT quotes provisional n6vs5 ΔΔ−.723; final n6/n6 is−.395,p=.561 and secondary JS/TV p>.15 two-sided. Update external reviewer.
3. **Unverified citations:** Cieplak et al.2002/ubiquitin temperature-jump papers named by GPT were not verified by us; must confirm DOI/content with literature tools before use.
4. **“4AKE natural regional suggests coils causal”** invalid: natural torsion localization≠restraint causality;4AKE intervention ΔΔ+.555 opposite. Keep descriptive/causal separate.
5. **Cost/scale:** pilot10–12 then20+ proteins is a long-term programme requiring new budget/power analysis; current paid remote window/queued controls must finish first; do not launch large panel without user approval/registration.
6. Formula R_{p,s}(t) = [Y_heat(t)−Y_heat(0)]−[Y_sham(t)−Y_sham(0)] should use paired seeds/windows, normalized composition, continuous D_p; no categories from small n.

## 3. Immediate next steps (Stage A; no new GPU rental)
- Let local CHARMM (started~01:20) finish→analyze same-platform second FF; local staged controls auto-run after.
- Remote: finish dose k100(done)/k600→platform replication→staged recovery/perturb/non-target; download/QC/analyze; stop after paid window; no additional rental/panel without approval.
- CPU new analysis: **time-resolved regional response** in existing1UBQ/4AKE trajectories (baseline, perturb, early/intermediate/late recovery) by SS class torsion/contact/Hbond + ENSEMBITS regional late; paired seed heat−sham/heat−pressure; trajectory-level aggregation/hierarchical/multiple testing; continuous dominance indices; validate structural-context heterogeneity before any new proteins. This directly implements GPT Stage A/C using existing data.
- Update final report/README; ensure external reviewers see this addendum.
