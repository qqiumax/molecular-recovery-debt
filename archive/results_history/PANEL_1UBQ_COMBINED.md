# 1UBQ ubiquitin — combined independent remote (seeds1001–1004, 4090) + local (seeds1101–1104, 3060) cohorts: 8 seeds/arm

**Date:** 2026-12-28 ~07:45. Same short protocol (2 ns warm-up,200 ps baseline,150 ps perturb,500 ps recovery,2 ps frames); independent seeds on two GPUs. Corrected raw-Å actual descriptor analysis (`40_panel_short_analysis.py`); data `panel_results/panel_1ubq_combined.csv`; remote/local subsets saved separately.

## Direction-independent primary `late_norm_split` (8 seeds/arm)
| Arm | mean±SD | individual values (remote1001–1004; local1101–1104) |
|---|---:|---|
| heat | **11.685±1.092** | 11.272,12.115,10.663,13.938; 10.687,11.722,10.895,12.186 |
| pressure | **9.653±0.795** | 9.506,10.274,8.469,8.817; 9.996,9.231,10.856,10.070 |
| sham | **9.251±0.917** | 9.813,8.830,9.557,10.568; 7.913,8.225,9.031,10.073 |

- **AUC heat vs nonheat=.984**. Exact two-sided Mann–Whitney heat-pressure **p=.00062**; heat-sham **p=.00016**. (One pressure10.856 above one heat10.687; heat otherwise above all; heat likewise above all sham.)
- Initial response `init_norm_split`: heat **9.051±0.864** vs pressure **9.458±0.690** vs sham8.286±0.775; heat AUC heat-vs-nonheat=.555 (not separable; heat-pressure p=.328). Late heat residual is larger while initial heat response is slightly SMALLER than pressure.
- Directional `R_split`: heat **.486±.179** vs pressure.116±.100 vs sham.097±.127; AUC.906; heat-pressure exact p=.00699, heat-sham p=.00295. (Secondary, self-aligned.)
- Shared-baseline late_norm: heat11.130±1.043 vs pressure8.885±.807/sham8.450±.861; AUC.969.

## Mechanism in 1UBQ (remote n4/arm + local n4/arm)
| Arm | φ/ψ mean shift remote | φ/ψ mean shift local | combined mean | ΔR̄ combined (concentration) | ΔRMSF local (Å) |
|---|---:|---:|---:|---:|---:|
| heat | .1348±.0137 | .1386±.0176 | **.1367** | ≈−.0004 | +.0195±.0314 |
| pressure | .0974±.0208 | .1107±.0027 | .1041 | ≈−.0013 | +.0663±.0224 |
| sham | .0885±.0150 | .1039±.0148 | .0962 | ≈−.0023 | +.0030±.0143 |

- Heat mean-angle shift is largest in both cohorts (~.137 vs ~.104/.096 rad); concentration/resultant change ~0; local Cα RMSF change is not heat-specific/elevated (pressure higher here). Replicates the 4AKE geometric signature: persistent shift of local torsional mean angles, not increased local flexibility/variance.
- Deposited energy (combined8/arm, state logs): heat ΔEtotal **+40.15k±.20k kJ/mol = +2.476±.011 per atom**; pressure internal **−2.660k±.06k = −.164±.004 per atom** plus compression work; sham≈0. Per-atom heat input is in the same range as 4AKE heat350–380; pressure same sign/scale.

## Meaning and caveats
- This is a genuine independent-protein replication (ubiquitin β-grasp fold,76 aa) of the direction-independent heat>pressure/sham residual elevation and its dihedral mean-shift/unchanged-RMSF geometric signature, on two GPUs and8 independent seeds/arm. Combined with4AKE discovery/validation it gives **two proteins with reproducible pattern**;1AKI long protocol remains attenuated/exception and1PGB/1CRN/1VII pending.
- Still energy/severity-confounded: heat input per atom2.48 vs pressure~−.16 plus compression work; cannot yet claim heat-type-specific mechanism. Mild-heat310/320 controls running; quench control already shows heat residual persists.
- Short500 ps only for1UBQ; no long recovery; n=8/arm; exploratory protocol; not a universal law.
