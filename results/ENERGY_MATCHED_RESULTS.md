# Mild-heat energy-matched controls and energy/severity response (4AKE short protocol)

**Date:** 2026-12-28 ~08:15. Remote RTX 4090, 2 ns warm-up,200 ps baseline,150 ps perturb,500 ps recovery,2 ps frames. New mild-heat batches: heat310 K and heat320 K, seeds911–913 each (n=3); standard heat350/380/420, pressure2500/5000/8000, sham from dose/discovery batches. Corrected raw-Å actual descriptor analysis (`51_energy_matched_analysis.py`); outputs `panel_results/energy_matched_actual.csv`, `energy_matched_energy.csv`. Energy from state logs: ΔPE + ΔKE (3/2 N R ΔT) perturb−baseline; pressure pΔV compression work approximate from first-frame box; energy per atom normalization.

## Dose/severity response including mild heat
| Condition | n | total ΔE perturb (kJ/mol) | ΔE per atom (kJ/mol) | init_norm_split | late_norm_split | R_split | late/init |
|---|---:|---:|---:|---:|---:|---:|---:|
| sham dose |3| +0.01k±.17k | .000 |6.619|8.872±1.185|.001±.118|1.337|
| heat310 K |3| **+16.54k±.39k** | **.319±.006** |8.667±.640| **8.694±.977** | **.100±.147** | ~1.00 |
| heat320 K |3| **+33.19k±.27k** | **.641±.004** |7.507±.523| **8.853±.960** | **.294±.121** | ~1.18 |
| heat350 K |3| +82.18k |1.60|7.328|9.618±.588|.349±.051|1.312|
| heat380 K ref |8| +128.36k |2.49|8.506|10.186±.621|.437±.074|1.198|
| heat420 K |3| +189.30k |3.68|8.699|11.838±.276|.598±.133|1.361|
| pressure2500 |3| internal−6.04k; pΔV≈+11.73k |−.12 internal |6.858|7.839±.430|.031±.083|1.149|
| pressure5000 ref |8| internal−8.44k; pΔV≈+19.05k |−.16 internal |8.695|8.065±.630|.082±.099|.928|
| pressure8000 |3| internal−9.14k; pΔV≈+24.84k |−.18 internal |8.016|7.888±.324|−.015±.090|.985|

- **Heat residual grows with deposited energy/temperature across310→320→350→380→420 K:** late_norm_split 8.69→8.85→9.62→10.19→11.84; R_split .10→.29→.35→.44→.60. Mean φ/ψ shift likewise rises (heat350 .074,380 .089,420 .105 rad; mild-heat dihedral pending).
- **Mild heat is not a strong positive perturbation:** heat310 has total energy comparable to pressure5000 compression work (~16.5k vs~19k), and its residual/R_split (8.69/.10) is similar to pressure5000 (8.07/.08) or sham (8.87/.00), while initial norm is similar/larger (8.67). heat320 (energy33k) gives intermediate late8.85/R.294. This shows the large heat residual at380–420 K is tied to much larger energy deposition, not an all-or-none heat label: at matched energy scale, heat no longer clearly outperforms pressure/sham.
- **Quench control** (strong γ=10/ps first100 ps at380 K): heat late10.58/R.482 persists → residual is structural, not merely residual bulk temperature. **Energy and quench together:** larger heat dose deposits more energy and leaves a larger structural residual; the residual is not explained by lingering temperature alone, but severe heat is a much stronger energy perturbation than the tested pressure pulses.
- Caveats: n=3 for new dose points; pressure work approximate from first-frame volume and does not include full solvent/barostat energy exchange; internal ΔE for pressure is negative and heat positive, so "energy matching" is approximate/not strict total-energy equivalence; heat310/320 still different T mode; initial norm varies with dose; 0.5 ns short only. Still, this is the first direct energy/severity gradient spanning mild heat to pressure work scale.
