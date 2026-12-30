# Confirmation A — fixed protocol before outcomes (written 2026-12-30 12:07 Asia/Shanghai, before any confirm-A trajectory completed)

**Authorization:** user TickTick comments 11:13 (“做A或者B吧，我觉得这个规律很重要也很有意义。显卡晚上9点用完我们资源还是够的”) and11:22 (“而且不要管平台的事情了，都是显卡力场一样不用管区别”). Assistant chose A because within the available ~9h GPU window a multi-arm strict-timing B would leave each arm too small; A tests the key simple contrast at maximal feasible n. This is a user-directed confirmation batch, not a preregistration created before the earlier exploratory timing observations; protocol below is frozen before any confirmation outcome is seen.

## Fixed question / prediction
Among 1UBQ under the same AMBER protocol, does **recovery-only coil restraint (k=300, coil34 torsions)** produce a smaller heat−sham late conformational residual than **recovery-only helix restraint (k=680, helix15 torsions)**? Directional prediction from exploratory n3 data: ΔΔ=coil−helix<0 for paired heat−sham `late_norm_split`. Strict stage-specificity H2 is NOT assumed/claimed by this batch: local perturb-only coil also suppressed torsion excess, so this run tests the coil-targeted recovery-restraint vs helix contrast, not whether perturb-only preserves response.

## Design fixed at launch
- Same 1UBQ PDB/AMBER protocol/runner99; mode recovery: restraint k=0 through minimization/equilibration/baseline/perturbation, active only recovery0–500ps; residue lists coil34 and helix15 as all previous; total curvature20400.
- **Remote RTX4090** (launched11:59:40): seeds **2001–2018**, heat/sham for recovery-only coil then same seeds heat/sham for recovery-only helix → **18 pairs per arm per condition (72 trajectories)**.
- **Local RTX3060** (auto-launched12:03:53 after non-target control completed): seeds **2101–2106**, heat/sham for recovery-only coil then same seeds heat/sham for recovery-only helix → **6 pairs per arm per condition (24 trajectories)**.
- Total fixed: **24 seeds paired across coil/helix × heat/sham = 24 paired differences per contrast, 96 trajectories**. New seeds disjoint from all discovery/timing seeds1701–1706. Per user instruction, primary analysis pools the two GPU batches as one same-FF/same-protocol sample; hardware-stratified (remote18/local6) results are reported as secondary sensitivity only, not as a veto.
- No optional stopping/adaptive extension: fixed n24; only technical failures (missing/corrupt output, trace/protocol mismatch) may be replaced by next predeclared seed with documentation; no outcome-based exclusions. If a platform runs slower than expected, report whatever complete predeclared seeds finish by deadline and missingness explicitly (no cherry-picking).

## Primary endpoint/analysis (frozen)
- For each seed s and condition c∈{recovery_coil,recovery_helix}: paired difference d_{s,c}=late_norm_split(heat)−late_norm_split(sham), computed by frozen script88 (frames: baseline0:100, perturb100:175, late300:425 = recovery250–500ps; same descriptors). Interaction D_s = d_{s,coil}−d_{s,helix}; primary estimand mean(D_s) over all24 seeds.
- Test: two-sided α=.05 randomization/sign-flip test on D_s (exact enumeration if feasible; otherwise Monte Carlo≥200,000 with fixed seed for reproducibility); bootstrap95%CI (≥20,000 resamples, fixed seed); report mean/SD/median, effect size d, per-platform estimates (remote18, local6) and leave-one-seed-out. Prediction ΔΔ<0; two-sided decision regardless of direction.
- If data violate pairing (missing one condition for a seed), report available paired seeds and missing pattern; no imputation.

## Secondary endpoints (fixed; interpret with multiplicity caution)
From same trajectories/scripts88,104/126-type torsion analysis: paired heat−sham torsion mean shift, mean JS (φ/ψ), basin TV; R_split, late_norm_shared, init_norm_split; CA RMSD physical (if computed) as auxiliary. Same seed-level interaction coil−helix, two-sided tests/CI; report all, with Holm/BH adjusted q for prespecified secondary family (shift/JS/TV/R) and unadjusted labelled exploratory. No promotion of secondary to primary after results.

## Execution/QC
- Status logs: `feasibility/confirm_A_local_status.log`, `.../confirm_A_remote_status.log`; raw local `out_confirm_A/recovery_coil`, `recovery_helix`; remote `/root/md/out_confirm_A/...` downloaded later. Trajectory/state/done.json counts must be6 local,18 remote per cell; restraint energy/force trace must show zero inactive stages/active recovery; temperature/atoms/time length checked.
- Expected runtime from observed staged runner: remote~6.6min/traj (72→~8h, launch11:59→~20:05), local~20min/traj (24→~8h, launch12:04→~20:05), GPU window until~21:00. No new rental; remote GPU already paid/available per user.

## What result would mean
- Significant negative ΔΔ with CI excluding0 and directionally coherent torsion/R → supports a coil-targeted recovery-restraint effect relative to helix in this protein/protocol (still not universal or strict stage-specificity; prior local primary all-stage weak/4AKE opposite remain).
- Null with CI excluding meaningful negative effect → coil-vs-helix recovery contrast not supported at this n.
- Null/wide CI spanning negative → inconclusive/underpowered (power~75–80% only if pooled observed d≈.8; ~55% if d=.6; honest interpretation; no optional extension).
- Positive ΔΔ → contradiction to exploratory direction; report.
All outcomes reported; no p-hunting; no new exploratory branches during confirmation; do not modify this protocol after seeing data (deviations documented).
