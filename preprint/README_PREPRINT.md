# Thermal residual and negative coil-torsion confirmation — preprint package

**Status.** Completed preprint draft, prepared 30 December 2026. Not yet submitted or uploaded. The manuscript is written in the author's plain first-person voice and follows the layout and section order of the previous InhA and cysteine–electrophile preprints. Author, affiliation, correspondence, ORCID, contributions, competing interests, funding and generative-AI declaration were extracted from those previous manuscripts rather than invented.

## Deliverables

| File | Purpose |
|---|---|
| `manuscript.pdf` | Final compiled 21-page preprint |
| `manuscript.tex` | Self-contained LaTeX source (plain article, mathptmx, natbib) |
| `refs.bib` | Seven cited references, all verified with the paper reference checker |
| `figures/Figure1_validation_and_quench.pdf` / `.png` | Validation phenotype and matched strong quench |
| `figures/Figure2_confirmation_and_causal_forest.pdf` / `.png` | Fixed-n confirmation seed effects and causal forest |
| `figures/Figure3_exploratory_coupling_PCA_and_time.pdf` / `.png` | Post hoc amplitude–torsion coupling, PCA and time decomposition |
| `figures/Figure4_staged_controls_and_variance.pdf` / `.png` | Exploratory staged controls and variance components |
| `make_figures.py` | Rebuilds all figures from stored project CSV files (matplotlib, 600 dpi PNG + vector PDF) |
| `METADATA_AND_STYLE_SOURCES.md` | Exact source paths and fields copied from previous manuscripts |

## Layout and structure copied from previous manuscripts

- Letter-size, one-column `article`, 11pt, 1-inch margins, Times (`mathptmx`).
- Plain title block with title, author, affiliation, correspondence email, ORCID and date. No coloured header, no "Preprint. Not peer reviewed" line.
- Unstructured prose abstract with concrete numbers, followed by `Keywords`.
- Section order: Introduction → Background and prior work → Methods → Results → Discussion → Conclusion → Data and code availability → Author contributions → Declaration of generative AI use → Competing interests → Funding → Acknowledgements → References → Figures after the references.
- Declaratory, active-voice subsection headings. Plain first-person plural in main text and first-person singular in the declaration.
- Small table captions; tables kept in the main text. Figures placed after references, one per page, with bold `Fig. N.` legends.
- Previous-manuscript prose rules applied: plain words, direct statements, active first-person, varied sentence length, no em dashes or semicolons in main prose. Semicolons remain only in the keyword list.

## Evidence and checks

- **LaTeX:** `pdflatex` → `bibtex` → `pdflatex` ×2 completed with exit code 0. 21 pages, 343 KB. No undefined citations or references. Two small overfull boxes remain (4.2 pt and 1.5 pt) in ordinary text lines; both are visually negligible.
- **Figures:** generated from stored CSV tables only. Raw trajectories were not altered. Individual values and error definitions are given in the legends (SD across seeds in Fig. 1; t-based CI for exploratory/prespecified rows and bootstrap CI for confirmation A in Fig. 2b; ±1.96 SE in Fig. 3c; SD in Fig. 4a). All rendered figure PNGs and all PDF pages were inspected.
- **Numbers:** all results were taken from frozen project reports and stored CSV outputs. The final confirmation A values are unchanged: ΔΔ +0.4447, SD 2.4269, exact p=.3775, bootstrap 95% CI −.4971 to +1.3969, d=.183. The negative causal verdict is preserved throughout.
- **References:** 7/7 verified by the Crossref/arXiv reference checker; see `refs.bib`.
- **Scope:** computational MD only. No wet-lab experiments. The planned local unrestrained negative-control batch was stopped after 9 min 48 s with zero completed trajectories and is not used.

## Rebuild

```powershell
cd preprint
pdflatex manuscript.tex
bibtex manuscript
pdflatex manuscript.tex
pdflatex manuscript.tex
```

Figure rebuild (from project root): `python preprint/make_figures.py`.

## Metadata provenance

See `METADATA_AND_STYLE_SOURCES.md` for the exact previous manuscripts and fields. The public repository URL in the manuscript is the project repository. Raw trajectories remain private because of size and are available from the corresponding author on reasonable request.
