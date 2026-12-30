# Local RTX3060 recovery-only coil vs helix timing result — complete n3 each (recovery_helix done08:03:58; analyzed~08:10, 2026-12-30)

Same-platform local staged runner99 (k=0 baseline/perturb; active only recovery); recovery_coil k300 coil34 done06:03:25; recovery_helix k680 helix15 done08:03:58 (`ALL DONE wall_s7232.2`), n3 pairs seeds1701–1703 heat/sham each. Outputs `panel_results/local_staged_timing_results.csv` (recovery_coil + recovery_helix; derived from local_recovery_coil_full + new full), `mechanism_explore/local_recovery_timing_torsion_per_trajectory.csv` (script126). Trace for recovery-only coil/helix verified earlier: baseline/perturb E=0/force0; recovery active (coil meanE75.72/h1701; helix restraints added k680 mode recovery). Exploratory; n3; local primary platform; exact p floor n3vs3=.10 two-sided; actual p=.70 due variance.

## ENSEMBITS late_norm/R
Recovery-only coil (from prior): heat13.052/9.701/12.576 mean11.776±1.813; sham9.958/13.402/11.955 mean11.771±1.729; paired heat−sham **+3.094,−3.701,+.621 → mean+.005±3.439**; R heat−sham mean+.243±.287.
Recovery-only helix:
| arm | seed | late_norm | R_split |
|---|---:|---:|---:|
|heat|1701|12.178|.515|
|heat|1702|10.286|.410|
|heat|1703|9.236|.269|
|sham|1701|10.266|−.022|
|sham|1702|7.283|.076|
|sham|1703|9.319|−.102|
heat mean10.567±1.491 vs sham8.956±1.524; paired heat−sham **+1.911,+3.003,−.082 → mean+1.611±1.565**; R heat−sham+.537,+.334,+.370 → mean+.414±.108.
- **Local recovery-only ΔΔ coil−helix=−1.606**; exact two-sided p=.70/one-sided.35 (dominated by coil huge variance; seed1703 helix−.082). R ΔΔ coil−helix−.171 (coil+.243 vs helix+.414).
- Absolute late high both modes (~9–12) because baseline/perturb unrestrained; compare paired heat−sham only.

## Torsion local
recovery_coil heat−sham: shift+.0209,−.0675,+.0033 → mean−.0144; JS+.0252,−.0564,+.0194 → mean−.0039; TV+.0140,−.0608,+.0130 → mean−.0113 (mean slightly negative; mixed signs, dominated seed1702).
recovery_helix heat−sham: shift+.0385,+.0875,+.0153 → mean+.0471 (all3+); JS+.0339,+.0398,+.0133 → mean+.0290 (all3+); TV+.0248,+.0655,+.0140 → mean+.0347 (all3+).
→ Local recovery-only helix preserves strong positive torsion response in all3 seeds; coil mean≈0/negative for shift/JS/TV (responses not preserved on average).

## Local vs remote recovery-only (group-level convergence)
| endpoint paired heat−sham | local coil | remote coil | local helix | remote helix |
|---|---:|---:|---:|---:|
|late_norm mean±SD|+.005±3.439|−.069±.622|+1.611±1.565|+2.047±1.689|
|R mean|+.243|+.182|+.414|+.409|
|torsion JS mean|−.0039|+.0004|+.0290|+.0227|
|torsion TV mean|−.0113|−.0040|+.0347|+.0114|
- **Both platforms show the same direction/pattern:** recovery-only coil mean amplitude/torsion heat−sham excess≈0 while recovery-only helix preserves amplitude (+1.61 local/+2.05 remote), R (.414/.409), and positive torsion JS/TV. ΔΔ coil−helix: local−1.606 vs remote−2.116; R pattern also nearly identical (helix>coil by~.17 local/.23 remote). This is the strongest cross-platform H2 timing-specificity support so far.
- **But statistical strength weak:** local exact two-sided p=.70 (coil SD3.44; n3), remote p=.20; n3; exploratory posthoc after all-stage primary; multiple timing contrasts; absolute values differ by platform/mode. Group means converge despite individual trajectories/seed signs differing strongly → suggests real distribution-level timing effect with high per-trajectory variance, not deterministic single-trajectory effect; requires much larger preregistered n (power doc: observed remote timing d~.78→~27 pairs/arm for80%; local variance implies ≥~20–30/arm or more) and platform-blocked/hierarchical analysis.
- Local perturb-only coil (running next ~10:05) and non-target (~12:05) remain; on remote perturb-only retained torsion positive (+.028/+ .028/+ .022) and non-target positive; if local perturb/nontarget also preserve response while local recovery-only coil≈0 and helix positive, timing+region specificity pattern replicates on primary platform. Do not announce causal H2 established; state strongest exploratory cross-platform support with n3/underpowered and pending controls.

## Exact local recovery-only interaction tests (computed08:20; n3vs3, exploratory; no multiplicity adjustment)
| endpoint | coil mean heat−sham | helix mean heat−sham | ΔΔ coil−helix | exact two-sided p | observed-direction p |
|---|---:|---:|---:|---:|---:|
|late_norm_split|+.0049|+1.6108|−1.606|.70|.35|
|late_norm_shared|+.2231|+1.9057|−1.683|.40|.20|
|retention_split|+.2431|+.4137|−.171|.40|.20|
|torsion mean_shift|−.0144|+.0471|−.0615|.20|.10|
|torsion mean_JS|−.0039|+.0290|−.0329|.30|.15|
|torsion mean_basinTV|−.0113|+.0347|−.0460|.20|.10|
Local torsion interactions are directionally consistent (p=.20–.30 two-sided; none<.05); primary late_norm interaction p=.70 due to huge coil variance (seed1702−3.701). All n3 exploratory/underpowered; no significance claim.
