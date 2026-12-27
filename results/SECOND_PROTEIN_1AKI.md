# Second-protein long-recovery validation: 1AKI hen egg-white lysozyme

**Protocol:** same as 4AKE long recovery: 2 ns warm-up, 200 ps baseline, 150 ps perturb (heat 380 K or pressure 5000 bar; sham 300 K/1 bar), 3000 ps recovery, 10 ps frames; remote RTX 4090 CUDA; seeds 801–804 × sham/heat/pressure = 12/12 complete on 2026-12-27 ~18:03 Asia/Shanghai. Protein: 1AKI chain A, 129 residues (different fold/size from 4AKE).

## Results (direction-independent magnitude and directional retention)

ENSEMBITS actual 256-D descriptor, mean±SD across 4 seeds/arm:

| Window | heat R | pressure R | sham R | heat late_norm | pressure late_norm | sham late_norm |
|---|---:|---:|---:|---:|---:|---:|
| 350–600 ps (first) | 0.601±0.082 | 0.412±0.047 | 0.527±0.064 | — | — | — |
| 3100–3350 ps (last) | **0.483±0.051** | **0.301±0.084** | **0.417±0.030** | (see CSV) | (see CSV) | (see CSV) |

- Last window directional R: heat vs pressure exact two-sided p=0.0286 (all four heat > all pressure); pressure vs sham p=0.0286 (all pressure < all sham); heat vs sham p=0.1143 (mean diff +0.066; 3/4 heat > corresponding seed sham). AUC heat vs nonheat at last window = 0.938 (one heat seed 0.418 below two sham values).
- per-seed last R: heat [0.470,0.507,0.537,0.418], pressure [0.327,0.379,0.314,0.183], sham [0.454,0.410,0.421,0.382].
- Raw dihedral control last window: heat .589±.252, pressure .314±.090, sham .447±.074; heat vs pressure p=.0571, heat vs sham p=.4857, pressure vs sham p=.0571; AUC heat vs nonheat .812 (noisy; one seed high).

## Interpretation (updated, non-circular framing)

- Cross-protein support: **heat leaves larger persistent residual than pressure** replicates in a second, unrelated protein; **pressure lying below sham** also replicates (but we do NOT call this reverse memory/undershoot—it is simply a group difference).
- 4AKE showed a large heat-vs-sham separation at 3 ns; 1AKI shows only a smaller nonsignificant heat-vs-sham gap at 3 ns (p=.114). So the robust cross-protein claim is narrower: **heat leaves larger persistent residual than pressure; heat-vs-sham may be protein/protocol dependent**.
- Only 4 seeds/arm, one dose, 3 ns; no permanent-memory claim. Files: `05-analysis/confirm/long_recovery_results/long_recovery_1aki_retention.csv`.

### Split-baseline / direction-independent check on 1AKI (`28_split_baseline_1aki.py`)

- Direction-aligned retention with independent baseline halves (baseline frames0:10 vs10:20): last window (3100–3350 ps) heat **0.107**, pressure **-0.083**, sham **0.021**; AUC heat-vs-nonheat .938; exact two-sided heat-vs-pressure p=.0286, heat-vs-sham p=.1143. Early window 350–600 ps: heat .203, pressure .036, sham .087; heat-vs-pressure p=.0571. The heat>pressure separation survives independent baseline; pressure late projection tends negative.
- **Direction-independent late_norm_split does NOT separate groups in 1AKI**: last window heat **11.283**, pressure **11.571**, sham **11.036**; AUC heat-vs-nonheat .531, heat-vs-pressure p=.886, heat-vs-sham p=.686. At early window: 10.761 / 8.971 / 9.863 (AUC .906, p=.0571 heat-pressure).
- Therefore: in 4AKE both residual magnitude and alignment separate heat from pressure/sham; in 1AKI residual magnitude is equal/slightly higher for pressure, yet direction-aligned retention still separates heat>pressure. The cross-protein common signal is therefore **perturbation-direction-specific persistence**, not simply larger residual magnitude. This makes the directional readout scientifically meaningful in 1AKI, while still remaining an operational description (not proof of permanent memory/tokenizer encoding). Files: `long_recovery_results/long_recovery_1aki_split_baseline.csv`.
