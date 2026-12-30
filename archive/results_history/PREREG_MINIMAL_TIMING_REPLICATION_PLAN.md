# DRAFT ONLY — minimal preregistered design for a future high-power H2 timing replication (not registered, no new runs; for user decision)

Prepared09:00, 2026-12-30 after exploratory timing results; **must not be treated as preregistration of analyses already seen**. It is a proposal for an independent dataset, to be finalized and time-stamped/registered before any new trajectory is launched. No new GPU/rental until user approves budget.

## 1. Question and hypotheses (directional, prespecified)
Primary mechanism question: **does coil-region torsional flexibility during the recovery window maintain the heat-induced late conformational residual in1UBQ?**
- **H2 timing (primary):** restraining coil torsions only during recovery (k=0 baseline/perturb, k300 recovery) reduces paired heat−sham late residual relative to recovery-only helix k680 (coil34 vs helix15, total curvature20400 comparable), i.e. ΔΔ=coil−helix<0. Stronger directional prediction: recovery-only coil heat−sham≈0 while recovery-only helix preserves positive heat−sham amplitude and torsion excess.
- Secondary/control modes: perturb-only coil (restraint active only during150ps perturbation) and non-target region (27 other residues,52 torsions,k392.3077 all-stage) are included as specificity controls. **Current exploratory evidence is mixed/not replicated:** remote n3 suggested perturb-only coil preserves positive torsion excess (JS+.0276/TV+.0220) and amplitude+.671, while local n3 perturb-only coil gave torsion JS+.0025/TV−.0092≈0 and amplitude+.149 (closer to local recovery-only coil than helix); remote non-target positive, local non-target pending. Therefore do NOT state as a confirmed prediction that perturb-only/non-target will preserve response; treat them as two-sided control tests. If perturb-only coil also reduces torsion excess on both platforms, strict recovery-stage specificity (H2) is not supported; the primary contrast recovery-coil vs recovery-helix alone cannot distinguish stage-specificity from nonspecific coil stiffening/carryover.
- H1 all-stage coil vs helix remains a separate secondary question; do not pool its seeds/outcomes with timing primary.

## 2. Primary endpoint and hierarchy (lock before data)
- **Primary endpoint:** paired heat−sham difference in ENSEMBITS `late_norm_split` (frames300:425 = recovery250–500ps; baseline0:100; perturb100:175; same code/version frozen) for **recovery-only coil minus recovery-only helix** (interaction ΔΔ). Two-sided α=.05 exact permutation/bootstrap CI; direction predicted<0.
- **Key secondary mechanism endpoint:** torsion `late` mean basin JS and TV heat−sham interaction coil−helix (same windows/scripts frozen); plus R_split (directional retention), torsion shift. Hierarchical gate: secondaries reported with multiplicity control (Holm/BH or closed testing) and confidence intervals; no promotion to primary if primary null.
- **Controls/tertiaries (prespecified, not cherry-picked):** perturb-only coil vs recovery-only helix/coil; non-target region vs coil; all-stage coil vs helix; ENSEMBITS late_shared; CA global drift decomposition; raw/relative/standardized sensitivity. All modes/timing contrasts listed here before collection; exploratory secondary treated accordingly.
- **Normalization:** primary ENSEMBITS split is unitless descriptor norm as originally defined; report also shared and relative/standardized sensitivity, but do not switch primary after seeing outcomes. Torsion JS/TV are fixed transformations, no posthoc rescaling.

## 3. Design and platforms
- **Two independent hardware platforms if funded:** localRTX3060 (prespecified primary platform; own institution) and remoteRTX4090 (independent platform; budget approval required). Same protocol versions/scripts hash pinned; separate seed lists; a seed label across platforms is NOT a paired block (observed trajectories diverge strongly).
- Within each platform, paired heat/sham trajectories per seed per arm; **no reuse of seeds1701–1706** from discovery/timing; generate a predeclared disjoint seed list, one trajectory per seed per arm, deterministic order. If multiple sites/platforms, platform is a prespecified block/random effect; no pooling raw unless prespecified hierarchical model.
- Conditions: recovery-only coil, recovery-only helix, perturb-only coil, non-target all-stage; all-stage coil/helix optional secondary/context. Same residue sets, k values, total curvature, equilibration/baseline/perturb/recovery lengths, thermostats/integrators,2ps frames as frozen scripts; record software/GPU/driver versions and hashes; trace baseline/perturb/recovery restraint E/force to verify stage/target manipulation.
- Blinding/automation: generate trajectories independently of outcome review; freeze scripts before start; no optional stopping/adaptive extension based on p-values; any extension must be new prespecified batch and reported separately.

## 4. Sample size and power (design planning; corrected08:58)
Approx two-sample t power (two-sidedα=.05) using observed exploratory standardized interaction effects—**uncertain and platform-dependent, not truth**:
| contrast/source | observed ΔΔ | coil SD | helix SD | pooledSD | d | n pairs/arm for80% |
|---|---:|---:|---:|---:|---:|---:|
|local primary all-stage n6|−.395|.979|1.329|1.167|−.338|~139|
|remote all-stage n3|−2.107|.447|1.545|1.137|−1.853|~6|
|remote recovery-only coil vs helix n3|−2.116|.6215|1.689|1.273|−1.663|~7|
|local recovery-only coil vs helix n3|−1.606|3.439|1.565|2.672|−.601|~45|
Local timing variance is huge and effect smaller standardised than remote; planning should use conservative local estimate, not remote optimistic one. **Proposed starting point for discussion (not yet funded):** local primary-platform timing replication n=48 pairs/arm for recovery-only coil vs recovery-only helix (~82% for d.60 under t approximation), plus nested/platform budget for remote; adding perturb-only coil and non-target each with same n would multiply trajectories. If only limited budget, choose one primary contrast and treat others as secondary with clear reduced power; do not run many arms n3 and interpret p. Exact power/feasibility/budget to be confirmed by simulation and user approval.
Cost estimate rough from overnight wall times: local~20min/trajectory, remote~6.5min/trajectory; 48 pairs/arm×2 arms×2 arms? Each condition needs48 heat+48 sham=96 trajectories; two conditions=192 trajectories→~64h local GPU or~21h remote GPU for one contrast; four conditions 384 trajectories→~128h local/~42h remote. This is substantial; user decision required. (Numbers illustrative from actual observed wall times; verify before purchase.)

## 5. Analysis plan (frozen code)
1. Primary: within each platform compute paired heat−sham late_norm_split differences for recovery-only coil and helix; exact randomization test on interaction (all allocations or Monte Carlo≥100k with seed fixed), bootstrap95%CI (≥10k), effect size/standardized d; report separately by platform and (if prespecified) hierarchical platform random-effect estimate. No pooling without model.
2. Secondary hierarchy: torsion JS/TV/shift interactions and R/CA; exact/permutation/bootstrap; Holm/BH across prespecified family; report both unadjusted and adjusted. All estimates with CI; do not select metric by significance.
3. Manipulation/QC: verify done counts/durations, temperature logs, restraint trace E=0 in inactive stages and expected active energy/forces; predefine technical exclusion rules (incomplete/corrupt trajectory, protocol/restraint trace mismatch, nonfinite values) only; no outcome-based outlier removal. Report all seeds; sensitivity leave-one-seed-out/robust medians.
4. Model-based sensitivity: mixed model with platform/seed random effects if data support; raw/relative/standardized regional sensitivity; multiple-readout correlation matrix. Prespecify primary analysis before seeing outcomes.
5. Report ALL conditions/endpoints collected; negative/null and adverse heterogeneity included; data/code provenance (hashes, no raw DCD in git if size).

## 6. Decision rules after replication
- If primary interaction significant (<.05 two-sided) with CI excluding0 in predicted direction and torsion secondaries directionally consistent after correction, plus manipulation valid → evidence for recovery-stage coil timing effect (still not universal across proteins; next generalization plan).
- If primary null with CI excluding meaningful negative effect (e.g., upper bound near0 or positive) → H2 not supported; if CI spans moderate negative, call underpowered/inconclusive not negative proof.
- If platforms conflict/hierarchical estimate unstable → report platform-fragile, do not pool into positive claim; pivot to robust phenotype/multi-readout observational programme.
- Regardless outcome: publish/record final report; no p-hacking/optional stopping.

## 7. What will NOT be done
No new runs/rental without explicit user approval; no redefining primary endpoint after seeing data; no combining current exploratory n3 with future confirmatory n in a “significant overall” claim without prespecifying and correcting; no claiming H2 established from current exploratory data.
