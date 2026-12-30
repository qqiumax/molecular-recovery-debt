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

## 4. Provenance correction and exploratory residual-vector decomposition (~01:35)
- **Window label correction (numbers unchanged):** script88 primary `late_norm_split` uses DCD frames `L=xyz[300:425]` with2ps frames and recovery frames175:425; this is **recovery250–500ps** (absolute600–850ps), not recovery300–500ps as loosely stated in earlier prose. `R_split` uses same window. Full details/new exploratory doc: `RESIDUAL_VECTOR_DECOMPOSITION.md`; script108 output `mechanism_explore/causal_vector_decomposition_per_trajectory.csv`.
- Exact-window validation: decomposition `late_norm_mean` matches stored `late_norm_split` correlation1.00000/maxabs1.8e-5; `R_window` matches stored `retention_split` correlation1.00000/maxabs2.6e-5.
- Time-resolved exploratory (n6/n6, posthoc): per-residue early-perturb vector dp=P−B_A; recovery-window residual dl=W−B_B decomposed into parallel/orthogonal components. At late250–500ps arm means: coil heat late_norm8.963/parallel_abs3.720/orthogonal7.751/orth_fraction.865/R.296 vs coil sham7.955/2.753/7.127/.896/.024; helix heat10.051/4.048/8.767/.873/.377 vs helix sham8.649/3.022/7.828/.905/.108.
- Paired heat−sham late: R coil+.272 vs helix+.269 → ΔΔ+.003 p=.981; parallel_abs coil+.967 vs helix+1.026 → ΔΔ−.059 p=.918; orthogonal coil+.624 vs helix+.938 → ΔΔ−.314 p=.589; orth_fraction ΔΔ+.001 p=.976; late_norm ΔΔ−.395 p=.561. Raw late correlations: late_norm–orthogonal r=.969, –parallel .793, –R .495; R–parallel .752, R–orthogonal .348.
- **Exploratory interpretation:** R null for interaction is genuine dissociation—heat−sham R is positive (~+.27) under both restraints, coil does not selectively alter normalized parallel coherence; late amplitude is dominated by orthogonal component (~.86–.90 fraction), and coil's weak late amplitude attenuation is reflected more in absolute orthogonal (−.314, ns) than parallel (−.059, ns), with unchanged orth_fraction (no selective shape claim). Time-resolved posthoc sign reversal: paired heat−sham late_norm ΔΔ +.607 early0–100ps, +.488 mid100–250ps, −.395 late250–500ps (all p≥.38; wide SDs) → possible timing/relaxation differences, not uniform early suppression; hypothesis-generating only.
- CA context: raw across-trajectory CA_late–late_norm r=.54 but paired heat−sham changes correlate≈−.03; CA own-mean no arm effect; helix sham1703 CA1.733 outlier; CA is a distinct global-displacement/noisy axis, not confirmation of local ENSEMBITS amplitude. Do not claim robust reverse CA (point ΔΔ+.199,p=.314).
