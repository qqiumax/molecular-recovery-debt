# Backbone dihedral mechanism: late mean-angle shift vs concentration/variance change

**Date:** 2026-12-27 ~22:45. Scripts `49_dihedral_mean_variance.py`, `50_dihedral_mean_variance_validation.py`, plus compact 1AKI long analysis; outputs `mechanism_results/dihedral_mean_variance_*`. Circular mean angle of each φ/ψ dihedral over baseline vs late frames; **mean shift** = absolute circular difference of phase mean angles (rad); **resultant change ΔR̄** = mean resultant length late − baseline (0=uniform,1=concentrated; negative ΔR̄ indicates broader/more variable torsional distribution). Averaged over φ/ψ and residues per trajectory.

| Dataset | Arm | mean dihedral shift (rad) | ΔR̄ (variance proxy) | fraction residues ΔR̄<0 |
|---|---|---:|---:|---:|
| 4AKE discovery (n8/arm) | heat | **.0889±.0122** | −.0011±.0018 | .537±.045 |
| | pressure | .0699±.0136 | +.0002±.0019 | .532±.039 |
| | sham | .0714±.0101 | −.0003±.0014 | .527±.033 |
| 4AKE validation (n6–7/arm) | heat | **.0951±.0141** | −.0005±.0020 | .544±.062 |
| | pressure | .0705±.0074 | −.0003±.0024 | .509±.049 |
| | sham | .0711±.0090 | −.0003±.0017 | .522±.049 |
| 1AKI long (n4/arm) | heat | .0941±.0288 | −.0007±.0003 | — |
| | pressure | .0885±.0150 | −.0018±.0024 | — |
| | sham | .0809±.0050 | −.0010±.0016 | — |

## Interpretation (exploratory but replicated pattern)
- In 4AKE discovery and validation, **heat has a larger shift of local backbone dihedral mean angles than pressure/sham** (~.089–.095 rad vs .070–.071; ~25–34% larger), while **concentration/resultant-length changes are tiny (<.001–.002) and similar across arms**. Combined with the aligned local RMSF result (late flexibility rises ~2–6% in all arms; heat not above sham/pressure), this argues that the heat late residual is predominantly a **shifted local torsional ensemble mean / persistent backbone-angle offset**, not simply increased local fluctuation/variance or local softening.
- 1AKI long recovery shows the same ordering (heat .094 > pressure .089 > sham .081), but differences are much smaller relative to SD (n4), consistent with the weak/absent direction-independent magnitude separation in1AKI. This is a plausible **interpretable relaxation pattern across two proteins with protein-dependent amplitude**: perturbation shifts local dihedral means; heat stronger than pressure; amplitude tracks how much residual magnitude is observed.
- Not yet a full mechanism/energy proof: heat energy input is much larger; mean shifts could be a generic consequence of energy deposition severity. Need energy/severity controls (queued quench, mild-heat energy-matched batch, panel) and matched-block replication in the panel. No claim of specific H-bond/side-chain mechanism; no variance-exclusion beyond φ/ψ and Cα RMSF.
