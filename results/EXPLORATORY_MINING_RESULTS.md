# Exploratory mining of existing 1UBQ AMBER data — interim results (2026-12-30 ~20:27; NOT confirmatory; plan `EXPLORATORY_MINING_PLAN_2026-12-30.md`)

**Scope/status:** all existing 1UBQ AMBER descriptors/torsion tables assembled (195 trajectories; 192 with torsion matched; 98 paired heat/sham rows; 97 complete late_norm pairs; 96 paired torsion-complete). Exploratory only; does not change frozen confirm A result. Local pure no-restraint negative control started20:17:26 (same local seeds2101–2106 heat/sham,12 trajectories, ETA~00:20); only QC so far. Time-resolved vector decomposition of confirm A96 complete (288 rows). Remote not extended/no new rental per user.

## M1. Heterogeneity/variance: seed noise dominates; cohort/condition means are weak
Paired heat−sham `late_norm_split` mean±SD by group (see `heterogeneity_group_summary.csv`):
- confirm A remote: recovery coil**+1.378±1.648** (n18), helix**+0.285±1.612**; local coil**+0.438±2.081** (n6), helix**+1.938±1.899**.
- earlier staged n3: remote coil−.069±.622, helix+2.047±1.689; local coil+.005±3.439, helix+1.611±1.565; remote perturb+.671±.929,nontarget+.901±2.892; local perturb+.149±.644,nontarget+3.336±2.962.
- all-stage: local coil1.007±.979,helix1.403±1.329; remote coil−.441±.447,helix1.666±1.545; dose k100−.038±.555,k6002.063±1.622.
Descriptive one-way variance components (`variance_components_late_norm.csv`):
| pool | n pairs | mean | SD | groups | ICC(cohort×platform×condition) | between var | within var |
|---|---:|---:|---:|---:|---:|---:|---:|
|recovery_coil all|30|.908|1.883|4|0.000 (negative estimate clipped)|0.000|3.548|
|recovery_helix all|30|.924|1.777|4|0.175|0.593|2.800|
|confirm_A all|48|.921|1.779|4|0.091|0.296|2.955|
|all paired non-dose|91|.978|1.757|17|0.038|0.117|2.982|
→ **Most variance is within-group seed/trajectory noise; group/platform/cohort mean differences explain little (ICC≈0–.18, crude/descriptive with small unbalanced groups).** With SD~1.8–2.4, n3/n6 estimates can easily change sign; this quantitatively explains remote/local old/new inconsistency. Does not prove no condition effects; shows current sample/base cannot resolve small effects and p-hunting subsets would be unreliable.

## M2. Robust exploratory cross-readout axis: amplitude co-varies with torsional redistribution; R/entropy separate
Paired heat−sham differences across all96 paired torsion-complete rows (`cross_readout_correlations.csv`, `mining_selected_correlations.csv`; BH FDR):
- Δ`late_norm_split` vs Δtorsion**mean_JS r=.686** (p=1.3e-14, n96), **mean_basinTV r=.543** (p=1.1e-8), mean_shift r=.550 (p=6.3e-9); in **confirm A alone** (n48): JS**r=.690**, TV**.572**, shift**.516**.
- Δlate_norm_shared vs JS r=.733; late_norm vs Δretention_split only r=.305 (p=.0024); late_norm vs Δdelta_entropy r=−.032 (n.s.); mean_shift vs ΔRlate r=−.322.
- **PCA of 9 paired change features** (complete n96; `paired_response_PCA_loadings.csv`): **PC1 44.5% variance** loads ENSEMBITS late_split(.428)/shared(.449) + torsion shift(.422)/JS(.464)/TV(.420), PC1 correlates late_norm diff r=.856; **PC2 14.9%** loads Δretention(.513)+Δentropy(.631)−ΔPPII_occ(.535); **PC3 12.4%** shift(.349)+ΔalphaR_occ(.805). PCA is exploratory/posthoc.
- **Interpretation/caveat:** strong shared amplitude–torsional-mixing covariance is expected partly because ENSEMBITS descriptors are derived from local backbone geometry/dihedrals—not two independent proofs. Still, it defines a **candidate primary response axis** (amplitude + torsion mixing) distinct from directionality/entropy/PPII axis. Coil vs helix recovery intervention did not shift this axis in confirm A (torsion secondaries null). Hypothesis for future independent data: perturbations that change ENSEMBITS amplitude do so mainly via torsional mixing; R/entropy/PPII changes form a separate low-variance axis.

## M3. Confirm A time-resolved ENSEMBITS decomposition (new96 trajectories; `confirm_A_vector_decomposition_per_trajectory.csv`, `time_resolved_decomposition_paired_tests.csv`)
For each trajectory/window (early0–100ps,mid100–250ps,late250–500ps recovery) relative to early perturb direction: signed projection, parallel_abs, orthogonal_mean, orth_fraction, R_window. No coil−helix interaction reached significance:
- late250–500ps: ΔΔ late_norm **+.4445** (p=.379) matches primary+.4447; **orthogonal_mean +.478** (p=.297), parallel_abs+.038(p=.913), R−.005(p=.923), orth_fraction+.0098(p=.497), signed_proj+.171(p=.712).
- early0–100ps: ΔΔ late_norm−.085(p=.842), orthogonal−.073(p=.842), parallel+.055(p=.885), R+.031(p=.563), signed_proj+.508(p=.281).
- mid100–250ps: late+.241(p=.647), orthogonal+.326(p=.503), parallel−.015(p=.963), R−.003(p=.959).
- **Remote vs local opposite in every window** (remote late ΔΔ+1.093, orthogonal+.961; local−1.501, orthogonal−.969), mirroring primary heterogeneity; no hidden early/mid/orthogonal-only coil benefit.
- Trajectory-level late-window correlations (all96): orthogonal_mean vs late_norm_split r=.959; vs torsion shift.632/JS.614/TV.608; parallel_abs vs late_norm .739 but torsion smaller shift.400/TV.341; R_window equals retention_split r=1.00; orth_fraction vs R−.593; R_window vs torsion only moderate; signed_proj mostly retention coherence.
- **Exploratory candidate:** amplitude–torsion covariance is preferentially carried by the **orthogonal/non-parallel residual component** (orthogonal vs torsion ~.61–.63; parallel vs torsion ~.34–.40), while R/retention is a directionality axis nearly independent of amplitude (late_norm vs R .41). This extends earlier local all-stage decomposition to the new confirm A n24 cohort and links M2 axis to orthogonal component. Caveats: ENSEMBITS/torsion shared geometric origin; confirm A intervention null; posthoc; needs prereg independent test.

## M4. Baseline predictors: mostly mechanical coupling/regression-to-mean, not a new biological law
Sham/baseline vs paired changes (`baseline_predictors_exploratory.csv`, `baseline_coupling_checks.csv`):
- sham baseline torsion predicts **heat absolute state** strongly: sham_mean_JS vs heat_mean_JS r=.944; sham_mean_basinTV vs heat .799. Shared seed/cohort equilibrium states.
- But sham baseline vs **heat−sham difference** negative: sham_late_norm vs diff−.636; sham_retention vs diff−.713; sham_mean_JS vs diff−.303; sham_mean_basinTV vs diff−.371. Sham_late_norm vs heat alone r only .265; vs heat/sham ratio −.653.
- **Do not call this “high baseline predicts lower response” as biology:** difference includes −sham; ratio has sham in denominator → mathematical coupling/regression-to-mean/denominator bias. A valid baseline predictor must model heat outcome conditional on sham baseline (or use independent baseline) and be validated out-of-sample; αR occupancy weak r=.205 p=.045,FDRq=.063 with late_norm diff is not robust/claimable. Current mining does not establish independent baseline predictor.

## Pending
- Local no-restraint negative control (12 trajectories; started20:17:26; ETA~00:20): QC only until complete; then M6 compare unrestrained vs recovery coil/helix within same local seeds2101–2106 (exploratory n6; local only; no remote).
- M5 regional time-resolved torsion not yet run; optional.
- No new GPU/remote rental; only local own GPU no_restraint running + CPU mining. Confirm A final primary/claims unchanged.
