# Multi-protein recovery panel summary — short-protocol proteins + 1AKI long exception (2026-12-28)

**Date:** 2026-12-28 ~18:40 Asia/Shanghai. Remote 4090 rental ended ~12:10 (connection refused); completed remote results downloaded. Local RTX3060 completed independent 1UBQ and1VII cohorts (`out_panel_local`, seeds1101–1104). 1CRN had6/12 remote done but was not downloaded before rental ended → unavailable/excluded (no results used).

## Direction-independent primary: split-baseline actual-descriptor `late_norm_split`
| Protein (fold/length) | Cohort / n per arm | heat | pressure | sham | heat vs pressure | heat vs sham | init heat vs pressure | verdict |
|---|---|---:|---:|---:|---:|---:|---:|---|
| **4AKE** Adk (α/β,214) | discovery8 + final validation8 | disc10.186 / val10.276 | disc8.065 / val8.334 | disc8.382 / val8.558 | disc p=.00016; val p=.000622; val AUC.969 | disc .000622; val .000622 | disc8.506 vs8.695; val8.305 vs8.251 | **positive replicated** |
| **1UBQ** ubiquitin (β-grasp,76) | remote4 + local4 =8 | **11.685±1.092** | **9.653±.795** | **9.251±.917** | exact p=.00062; AUC.984 | exact p=.00016 | 9.051 vs9.458 (heat slightly lower) | **positive, independent protein, two GPUs** |
| **1VII** villin headpiece (3-helix,36) | remote4 + local4 =8 | **12.621±1.823** | **10.449±2.389** | **11.024±2.392** | exact p=.06496; AUC heat-vs-nonheat .742 | exact p=.19487 | 9.784 vs10.349 | **supportive trend, not significant** |
| **1PGB** protein G B1 (α/β,56) | remote4 | **7.592±2.752** | **8.548±1.546** | **8.173±1.790** | heat mean lower; no separation | — | 7.273 vs7.982 | **negative/null (one heat seed extreme11.62)** |
| **1AKI** lysozyme (α+β,129) | long3 ns remote4 | late_norm_split heat11.283 | pressure11.571 | sham11.036 | p=.886; AUC.531 | p=.686 | — | **negative for direction-independent magnitude (long protocol)** |
| 1CRN crambin | remote partial6/12 | — | — | — | — | — | — | **incomplete/lost; excluded** |

Secondary self-aligned `R_split`: 4AKE val .495/.090/.170 (AUC1.0);1UBQ combined .486/.116/.097 (AUC.906, heat-pressure p=.00699);1VII combined .538/.114/.138 (AUC.938, heat-pressure p=.00109);1PGB heat.149/pressure.098/sham−.042 (weak/unclear);1AKI heat.107/pressure−.083/sham.021 (heat-pressure p=.0286; heat-sham p=.114). Directional persistence is not universal either but is positive/trend in all except noisy1PGB; cross-fitted direction templates still failed on4AKE validation, so no universal direction code.

## Geometric mechanism signature across proteins (dihedral mean shift late−baseline; ΔR̄ concentration; local Cα RMSF)
| Protein | heat φ/ψ mean shift (rad) | pressure | sham | ΔR̄ (heat) | local RMSF heat vs others | matches magnitude? |
|---|---:|---:|---:|---:|---|---|
| 4AKE discovery | .0889±.0122 | .0699 | .0714 | −.0011 | all arms similar (+2–6%) | yes |
| 4AKE validation24 | .0951±.0141 | .0692 | .0711 | −.0005 | heat not highest | yes |
| 1UBQ remote4 | .1348±.0137 | .0974 | .0885 | ≈0 | heat not elevated | yes |
| 1UBQ local4 | .1386±.0176 | .1107 | .1039 | ≈0 | pressure higher than heat | yes |
| 1PGB remote4 | **.0739±.0213** | **.1116** | .0837 | +.0002 | heat ΔRMSF−.017 vs pressure+.006/sham+.017 | **mechanism absent, residual negative** |
| 1VII remote4 | **.1467±.0748** | .0766 | .1079 | ≈0 | heat ΔRMSF+.061 vs pressure+.049/sham+.018 (noisy) | heat largest but noisy |
| 1AKI long4 | .0941±.0288 | .0885 | .0809 | ≈0 | all arms similar | weak/overlapping |

**Interpretable pattern:** in every protein where heat late residual is elevated (4AKE,1UBQ;1VII trend), heat has the largest φ/ψ mean-angle shift; where heat residual is not elevated (1PGB), the dihedral signature is absent/reversed. Concentrational/variance proxy ΔR̄≈0 and local Cα RMSF does not show a heat-specific increase; the residual is mainly a persistent **mean torsional-angle offset**, not local softening/increased fluctuations. 1AKI long shows same ordering but magnitude overlaps.

## Energy/severity controls (4AKE short)
| Condition | total ΔE perturb (kJ/mol) | per atom | init | late_norm_split | R_split |
|---|---:|---:|---:|---:|---:|
| sham | +0.01k | .000 | 6.619 | 8.872 | .001 |
| heat310 | +16.54k | .319 | 8.667 | 8.694 | .100 |
| heat320 | +33.19k | .641 | 7.507 | 8.853 | .294 |
| heat350 | +82.18k | 1.60 | 7.328 | 9.618 | .349 |
| heat380 | +128.36k | 2.49 | 8.506 | 10.186 | .437 |
| heat420 | +189.30k | 3.68 | 8.699 | 11.838 | .598 |
| pressure2500 | internal−6.0k; pΔV+11.7k | −.12 internal | 6.858 | 7.839 | .031 |
| pressure5000 | internal−8.4k; pΔV+19.1k | −.16 internal | 8.695 | 8.065 | .082 |
| pressure8000 | internal−9.1k; pΔV+24.8k | −.18 internal | 8.016 | 7.888 | −.015 |

- Heat residual/R_split and dihedral mean shift grow monotonically with deposited heat energy (310→420 K). At mild heat310 energy~16.5k comparable to pressure5000 compression work~19k, heat residual8.69/R.10 is near pressure8.07/.08/sham8.87/.00 rather than large; heat320 intermediate. This supports an **energy/severity-dependent** residual, not heat-label all-or-none.
- Strong-thermostat quench control (γ=10/ps first100ps recovery at380 K, n3/arm): heat late10.581±1.498/R.482 vs pressure8.272/.121/sham8.114/.058; bulk early T similar across arms (301.3–301.6K); residual persists → not merely lingering kinetic temperature. Combined with energy gradient: severe heat deposits much more energy than tested pressure pulses and leaves a larger structural residual; the residual is not explained by simple residual heat alone.
- 1UBQ energy per atom: heat+2.476±.011 kJ/mol vs pressure−.164±.004/sham≈0; same per-atom heat input as4AKE350–380 and same pressure sign/scale.

## Long recovery (4AKE seed705 n=1/arm, 50 ns)
- Direction-independent magnitude converges: last1 ns actual late_norm_split heat13.95/pressure12.73/sham13.56; dihedral .204/.198/.222.
- Directional `R_split` persists for heat (~.36–.49 through50ns; last.467) while pressure/sham decay to≈0/negative (last.004/.001 actual; dihedral−.064/−.083). Supports long-lived heat perturbation-direction alignment within a trajectory, but n=1/arm, self-aligned, no cross-seed direction template; not permanent memory.

## Baseline flexibility as an exploratory across-protein predictor (n=4 short proteins with direction-independent data)
| Protein | mean baseline Cα RMSF (Å) | heat late/init ratio | heat late residual outcome |
|---|---:|---:|---|
| 4AKE | ~.61 | ~1.22 | positive |
| 1VII | ~.50 | 1.290 | trend |
| 1UBQ | ~.469 | 1.291 | positive |
| 1PGB | ~.422 | 1.044 | negative |
Baseline flexibility orders roughly with heat residual persistence (higher flexibility→more heat residual), but n=4, exploratory, protocol/sequence confounds;1AKI long (.44) is negative magnitude despite moderate flexibility. Do not claim predictive law without more proteins/independent tests.

## Bottom line for top-tier goal
- **Multiple proteins (4AKE,1UBQ;1VII trend) now show the direction-independent heat residual elevation;1PGB clearly does not,1AKI does not on magnitude.** The effect is protein-dependent, not universal.
- **Interpretable relaxation pattern:** where heat residual occurs, it is a persistent shift of local torsional mean angles (dihedral mean shift larger), not increased variance/RMSF; this signature is absent in1PGB where the residual is absent.
- **Energy/severity controls:** mild-heat energy gradient (310–420 K) and quench control show residual tracks deposited energy and is not bulk-temperature artifact; current data still cannot prove heat-type-specific mechanism independent of energy.
- **Major limitations:** n=4 for1PGB/1VII remote;1VII combined8 trend only;1UBQ8 robust;1PGB negative;1AKI only long;1CRN lost/incomplete; no pressure-dose curve for other proteins; approximate pΔV matching; 50ns n=1; cross-fitted direction templates failed. A top-tier general principle is not yet established, but a defensible multi-protein+mechanism+energy-control specialist paper is now much stronger than before.
