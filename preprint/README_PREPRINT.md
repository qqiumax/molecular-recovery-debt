# Thermal residual preprint package — positive main text with separate appendices

**Status.** Completed preprint draft, revised 30 December 2026. Not yet submitted or uploaded. The manuscript follows the layout and section order of the previous InhA and cysteine–electrophile preprints and uses the author's plain first-person voice. The Background has been replaced by a full targeted literature synthesis (35 verified references). All main figures are now inserted inline at the relevant Results locations.

## Current structure

- **Background:** seven targeted subsections on conformational substates and timescales, rapid T-jump experiments, pressure perturbation, thermal stability/flexibility, memory and hysteresis, learned structure tokens, and the open gap. Only works directly relevant to these points are cited.
- **Main text: confirmed positive phenotype only.** Title: *A robust late conformational residual after transient heat in two small proteins*. The main text reports the validation cohorts of 4AKE and 1UBQ, initial-displacement adjustment, late-window sensitivity, folded-state SASA/DSSP controls, the matched strong quench and total-system energy/temperature audit, directional CHARMM36 replication for ENSEMBITS and torsion, and the accompanying torsional redistribution and trajectory-level coupling. It makes no causal coil claim.
- **Appendix A:** causal torsion-restraint experiments. Prespecified local all-stage test, independent-protein 4AKE reversal, remote replication, stiffness dose, staged controls and the fixed-$n$ Confirmation A negative result. Fig. A.1 and Fig. A.2 are here.
- **Appendix B:** boundary proteins, $\mathrm{C}_\alpha$ readout sensitivity, dose and energy-severity exploration, failed baseline-only residue prediction, withdrawn claims and the stopped unrestrained negative control.
- **Appendix C:** post hoc exploratory mining of existing 1UBQ AMBER records, variance components, PCA/amplitude–torsion axis, time-resolved decomposition and baseline-coupling caution. Fig. C.1 is here.

## Deliverables

| File | Purpose |
|---|---|
| `manuscript.pdf` | Final compiled 25-page preprint |
| `manuscript.tex` | Self-contained LaTeX source (plain article, mathptmx, natbib) |
| `refs.bib` | 35 cited references, all verified with the reference checker |
| `figures/Figure1_validation_and_quench.pdf` / `.png` | Main Fig. 1: validation phenotype and matched strong quench |
| `figures/Figure5_CHARMM36_positive_replication.pdf` / `.png` | Main Fig. 2: CHARMM36 directional replication for ENSEMBITS and torsion |
| `figures/Figure6_energy_audit_timecourse.pdf` / `.png` | Main Fig. 3: total-system temperature, potential energy and density time courses |
| `figures/Figure7_CHARMM36_torsion_residual_coupling.pdf` / `.png` | Main Fig. 4: trajectory-level torsion–ENSEMBITS coupling in CHARMM36 |
| `figures/Figure2_confirmation_and_causal_forest.pdf` / `.png` | Appendix Fig. A.1: fixed-$n$ Confirmation A seed effects and causal forest |
| `figures/Figure4_staged_controls_and_variance.pdf` / `.png` | Appendix Fig. A.2: staged controls and variance components |
| `figures/Figure3_exploratory_coupling_PCA_and_time.pdf` / `.png` | Appendix Fig. C.1: exploratory amplitude–torsion coupling, PCA and time decomposition |
| `make_figures.py` | Rebuilds all seven figures from stored project CSV files (matplotlib, 600 dpi PNG plus vector PDF) |
| `METADATA_AND_STYLE_SOURCES.md` | Exact source paths and fields copied from previous manuscripts |

## Format, voice and metadata

- Plain letter-size one-column `article`, 11pt, 1-inch margins, Times (`mathptmx`), 1.06 line stretch.
- Title block extracted from previous manuscripts: **Zichun Qiu**, Shanghai Starriver Bilingual School, `maxqqqq@hotmail.com`, ORCID `0009-0006-9571-9641`, date 30 December 2026.
- Author contributions, generative-AI declaration, competing interests, funding and acknowledgements use the previous manuscript wording, adapted only to this project.
- Section order: Introduction → Background and prior work → Methods → Results → Discussion → Conclusion → Data and code availability → Author contributions → Declaration of generative AI use → Competing interests → Funding → Acknowledgements → References → Appendices A–C (main figures inline in Results).
- Small table captions. Main figures are embedded inline in the Results at the matching result paragraphs (Figs. 1–4). Appendix figures are Fig. A.1, A.2 and C.1.
- Voice follows the previous manuscripts: plain words, direct statements, active first person, short declarative subsection headings, no em dashes or semicolons in main prose. Semicolons remain only in the keyword list.

## Checks completed

- `pdflatex` → `bibtex` → `pdflatex` ×2 completed with exit code 0. **25 pages, 620 KB.** No undefined citations or references and no multiply-defined labels. Two tiny overfull boxes (4.2 pt and 1.5 pt) remain in ordinary text lines.
- **Main-text audit:** all negative, null, failed, withdrawn, causal and exploratory results are confined to Appendices A–C. The main text contains only the positive phenotype, its positive controls and necessary scope statements.
- **Figures:** all seven figures generated from stored project CSV tables. Error definitions are stated in each legend (SD across seeds in Figs. 1, 2, 3; Pearson correlation and OLS fit in Fig. 4; bootstrap CI in Fig. A.1; SD in Fig. A.2a; ±1.96 SE in Fig. C.1c). All figure PNGs and rendered PDF figure pages were inspected.
- **Numbers:** taken from frozen project reports and stored CSV outputs. The fixed-$n$ negative result remains exact in Appendix A: ΔΔ +0.4447, SD 2.4269, exact p=.3775, bootstrap 95% CI −.4971 to +1.3969, d=.183.
- **References:** 35/35 verified with the reference checker; see `refs.bib`. Only works used in the Background synthesis or the core Methods are cited.
- **Scope:** computational MD only. No wet-lab experiments. The planned unrestrained negative-control batch was stopped with zero completed trajectories and is not used.

## Rebuild

```powershell
cd preprint
pdflatex manuscript.tex
bibtex manuscript
pdflatex manuscript.tex
pdflatex manuscript.tex
```

Figure rebuild from project root: `python preprint/make_figures.py`.

## Metadata provenance

See `METADATA_AND_STYLE_SOURCES.md`. The public repository URL is https://github.com/qqiumax/molecular-recovery-debt. Raw trajectories remain private because of size and are available from the corresponding author on reasonable request.
