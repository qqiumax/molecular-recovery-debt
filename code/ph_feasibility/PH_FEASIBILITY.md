# pH feasibility on 4AKE chain A (PROPKA 3.5.1; 2026-12-27)

Input: cleaned 4AKE chain A protein-only PDB (`4AKE_chainA_clean.pdb`), PROPKA default parameters, run with `python -m propka -o 7.0`. Output `4AKE_chainA_clean.pka` (PROPKA predicts intrinsic pKa with given reference pH).

## Predicted pKa values relevant near neutral pH
| Residue | pKa |
|---|---:|
| HIS 126 | 6.40 |
| HIS 134 | 6.06 |
| HIS 172 | 7.02 |
| GLU 70 | 5.12 |
| ASP 110 | 4.76 |
| GLU 98 | 4.76 |
| GLU 143 | 4.82 |
| CYS 77 | 10.79 |
| ASP 84 | 4.34 |
| other Asp/Glu | mostly 3.0–4.7 |

Three histidines (126, 134, 172) span pKa ~6.1–7.0, with GLU70/Asp110 near5. This makes pH 5–7.5 the useful window: at pH 5 His are mostly protonated (positive), at pH 7–7.5 partially deprotonated; Glu/Asp mostly deprotonated except high-pKa outliers.

## Method recommendation
- Fixed-protonation feasibility: use PROPKA/PDB2PQR assignments at pH 5, 7, 9 and compare separate equilibrium MD ensembles; not a true reversible pH pulse.
- True pH-pulse/recovery needs constant-pH MD (λ-dynamics) or discrete alchemical protonation switching; OpenMM has no built-in CpHMD and no pip `openmm-cph` package was found. Start with a small titration-site model to validate pKa/energy; then select His126/134/172 (± GLU70) for 4AKE pH-pulse pilot.
- Cautions: changing net charge needs counterion neutralization/finite-size correction; His tautomer choices (HID/HIE/HIP); explicit-solvent protonation free energies expensive; pH perturbation may affect electrostatics globally and is not directly analogous to T/P pulses.
