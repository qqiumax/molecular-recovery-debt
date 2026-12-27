# Exploratory coarse mechanism statistics (CPU) for 4AKE discovery24 + validation21

**Date:** 2026-12-27 ~21:05. Script `37_mechanism_hb_sasa_water.py`; raw per-trajectory table `mechanism_results/mechanism_all.csv`. Protein-only topology from 4AKE chain A; waters identified in DCD after protein (triples with O–H ~1.0 Å, H–H ~1.6 Å; ions are trailing non-water atoms and excluded from water counting).

Sampled frames: baseline every20 ps (frames0:100 step10) and late recovery frames300:425 step10 for SASA/H-bonds; cavity/hydration frames0,25,50,75 baseline and300,325,350,375,400 late. Cavity: 0.2-nm grid, heavy-atom vdW+0.14 nm probe obstacles, internal free voxels not connected to box boundary. First-shell hydration: unique water O within0.35 nm of any protein heavy atom. Internal-cavity water: water O inside the enclosed internal free voxels.

| Metric (late−baseline mean±SD) | discovery heat (n8) | discovery pressure | discovery sham | validation heat (n7) | validation pressure | validation sham |
|---|---:|---:|---:|---:|---:|---:|
| SASA (nm²) | +1.27±1.61 | −0.07±1.44 | +0.61±1.04 | +2.40±5.63 | −0.32±1.55 | +0.82±2.86 |
| protein H-bonds count | −1.72±4.76 | −1.37±5.04 | −0.52±2.82 | −0.91±6.71 | +1.22±3.06 | +0.84±2.67 |
| enclosed cavity volume (nm³) | +0.01±0.02 | −0.00±0.03 | −0.00±0.02 | +0.01±0.03 | +0.01±0.02 | −0.01±0.02 |
| first-shell hydration count | +0.10±20.71 | −0.76±14.15 | −0.42±9.18 | −7.59±14.63 | +10.69±14.29 | −2.81±21.66 |
| internal-cavity water count | +0.03±0.36 | −0.12±0.37 | +0.06±0.19 | +0.06±0.24 | +0.33±0.89 | +0.14±0.88 |

## Interpretation (coarse, exploratory)
- SASA: small consistent positive trend in heat both batches (+1.3, +2.4 nm²), pressure not; but variance large and changes tiny relative total ~124 nm². Not a strong unfolding/expansion signature.
- Hydrogen-bond total count: changes of order ±1–2 with SD 3–7; no reproducible heat-specific loss.
- Enclosed cavity volume: tiny absolute values (~0.09 nm³) and changes ~0.01 nm³; coarse grid likely misses open/solvent-accessible cavities; not evidence of no cavity effect.
- First-shell hydration and internal-cavity water counts are noisy and batch-inconsistent; no robust heat-specific hydration/penetration signature at this level.
- These CPU analyses do not reveal a clean hydrogen-bond/solvation/cavity mechanism behind the geometric residual. Finer per-pair H-bond occupancy, residue hydration/RDF, and higher-resolution cavity/alpha-shape analysis are needed; do not claim hydration mechanism is absent, only that coarse counts are uninformative.
- Caveat: 2 ns warm-up/short windows; shared protocol; water grid sensitive to box/ions; no per-water trajectory tracking; saturation limited.

## 1AKI coarse mechanism statistics (`41_mechanism_1aki.py`, `mechanism_results/mechanism_1aki.csv`)

1AKI long-recovery trajectories (n=4/arm; 10 ps frames; baseline frames0:20, late recovery frames160–300). Late−baseline:

| Metric | heat | pressure | sham |
|---|---:|---:|---:|
| SASA change (nm²) | −0.26±1.11 | −0.14±1.04 | −0.05±0.56 |
| H-bond count change | −3.33±4.53 | +0.91±2.67 | +1.99±2.15 |
| enclosed cavity change (nm³) | −0.00±0.00 | +0.00±0.01 | −0.00±0.00 |
| first-shell hydration change | +24.58±24.66 | +4.36±14.81 | +7.86±13.31 |
| internal-cavity water change | −0.08±0.17 | −0.22±0.32 | −0.06±0.17 |

- Heat shows a possible small loss of protein H-bonds (−3.3±4.5 vs pressure+0.9±2.7/sham+2.0±2.2) and higher first-shell hydration change (+24.6±24.7 vs+4.4/+7.9), but baseline H-bond counts differed across arms (heat120.5 vs pressure117.8/sham115.6) and n=4, SD large; exploratory only, not evidence of a mechanism. SASA/cavity/internal water changes negligible/noisy. No clean hydration/H-bond mechanism in 1AKI either.

## Per-residue hotspots vs baseline flexibility (4AKE discovery; `42_hotspots_flexibility.py`, `residue_late_norm_flexibility_summary.csv`)

- Spearman correlation across214 residues between mean late_norm (shared baseline) and baseline Cα RMSF: heat **rho=.026, p=.71** (no correlation); pressure rho=.318, p=2.1e-6; sham rho=.127, p=.063.
- Heat late_norm exceeds pressure at **197/214** residues and sham at **186/214**; top heat−pressure differences at residues196(6.22),105(5.98),107(5.95),212(5.89),137(5.67),3(5.65),214(5.35),63(5.23),13(5.16),64(5.00),134(4.99),1(4.99) (descriptor units; exploratory). No single localized hotspot/domain; heat increases residual broadly, including rigid residues, rather than only flexible loops. Pressure residual is more flexibility-correlated. This argues against a simple "heat just increases flexible-loop motion" and for a global/local-geometry broad shift; mechanism still unresolved.
- **Fresh validation replication of per-residue broadness:** validation seeds601–606 (n=6 heat/pressure, n=7 sham): heat>pressure at **196/214** residues, heat>sham at **191/214**. Mean late_norm heat9.768/pressure7.850/sham7.762. So the broad global elevation replicates.
- **Flexibility decoupling replicates in validation** (`43_hotspots_flexibility_validation.py`; seeds601–606): Spearman late_norm vs baseline Cα RMSF: heat **rho=.001, p=.986**; pressure rho=.168, p=.014; sham rho=.146, p=.033. Together with discovery (heat .026/p=.71; pressure .318/p=2e-6; sham .127/p=.063), heat residual is consistently uncorrelated with baseline residue flexibility, whereas pressure (and weakly sham) residual is positively associated with flexibility. This is a replicated exploratory pattern: heat produces a broad elevation not predicted by local flexibility; pressure residual concentrates more in flexible residues. Not a mechanistic proof (shared-baseline, noise floor per residue not removed).
- **Residue-specific hotspots do NOT replicate:** discovery vs validation heat−pressure per-residue difference Spearman rho=.16 (p=.0195), Pearson r=.113; heat−sham difference Spearman .059; overall heat pattern rho=.611 and pressure pattern r=.62 (reflecting common residue flexibility/amplitude baseline). Some discovery top residues remain high in validation (196:6.22→4.47; 107:5.95→3.05; 212:5.89→2.38; 63:5.23→3.42; 13:5.16→5.71) but others drop strongly (105:5.98→1.33; 137:5.67→0.89; 214:5.35→0.76). Files: `residue_late_norm_discovery_validation.csv`. Thus there is a robust **global broad elevation**, but **no stable residue-specific hotspot signature** at this n; per-residue heat−pressure differences are noisy. Still exploratory/shared-baseline; no per-residue noise-floor subtraction or multiple-testing correction.
