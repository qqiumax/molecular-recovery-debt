# Metadata and style sources extracted from previous manuscripts

The molecular-recovery-debt project's own `results` and public repository contained no earlier manuscript, cover letter or title page with author metadata. The user then pointed to previous manuscripts elsewhere in `D:\workspace\research`. The following files were read and used as the source of author and declaration metadata and of the voice, format and structure.

## Previous manuscripts inspected

1. `D:\workspace\research\protein-drug\07-manuscript\preprint-v2-2026-12-26\main.tex` and `README_PREPRINT.md` (InhA reproducibility audit, 25-page preprint, 26 December 2026).
2. `D:\workspace\research\covalent-cys-selectivity\07-manuscript\preprint-2026-12-26\main.tex` and `README_PREPRINT.md` (cysteine–electrophile engagement, 30-page preprint, 26 December 2026).
3. `D:\workspace\research\covalent-cys-selectivity\07-manuscript\latex\title_page.tex` and `main.tex` (same author metadata and declarations in title-page form).

## Fields copied into the present manuscript

| Field | Value | Source |
|---|---|---|
| Author | Zichun Qiu | Both previous `main.tex` title blocks and `title_page.tex` |
| Affiliation | Shanghai Starriver Bilingual School | Both previous `main.tex` title blocks and `title_page.tex` |
| Correspondence | `maxqqqq@hotmail.com` | Both previous `main.tex` title blocks and `title_page.tex` |
| ORCID | `0009-0006-9571-9641` | Both previous `main.tex` title blocks and `title_page.tex` |
| Author contributions | Z.Q. conceived the study, designed and performed the computational analyses, prepared the figures and wrote the manuscript. | Adapted from the previous author-voice contribution statements (protein-drug: first-person statement; cysteine: `Z.Q. conceived the study, performed all analyses, and wrote the manuscript.`) |
| Declaration of generative AI use | During the preparation of this work the author used DeepSeek for code generation, language curation, and generation of data visualization figures from real, original data. The author reviewed and verified all generated code, all figures, all numerical outputs and all edited text, and takes full responsibility for the content of the publication. | Cysteine preprint `main.tex`, unchanged in substance |
| Competing interests | The author declares no competing interests. | Both previous preprints |
| Funding | This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors. | Protein-drug preprint, same wording as previous declaration |
| Acknowledgements | Personal wording adapted to this project's software and hardware. | Following the style of both previous acknowledgements; no invented funder or personal acknowledgment |

## Format and structure copied

- `\documentclass[11pt]{article}` with `margin=1in`, `T1` font encoding, UTF-8 input, `mathptmx` Times font, `natbib`, `hyperref`, `booktabs`, `float`, `caption`, `setspace`.
- Plain title/author/date block. No coloured headings, running fancy header or "Preprint. Not peer reviewed" line.
- Unstructured abstract in short paragraphs ending with concrete results, followed by a keywords line.
- Order: Introduction → Background and prior work → Methods → Results → Discussion → Conclusion → Data and code availability → Author contributions → Declaration of generative AI use → Competing interests → Funding → Acknowledgements → References → Figures.
- Table captions in small type under the tabular. Figures collected after references, each on its own page, with bold `Fig. N.` captions.
- Compilation with `pdflatex` and BibTeX using `unsrtnat`.
- Voice: plain words, direct statements, active first-person plural in main text, first-person singular in the declarations, short declarative subsection headings, varied sentence lengths, no em dashes or semicolons in main prose. The previous protein-drug README describes the author's voice as based on three humanities essays and states that the final PDF contains no semicolons or em dashes. The cysteine preprint README states that its plain article layout matches the final InhA preprint and that figures are placed after references.

## What was not copied

No numerical results, scientific claims, references, software descriptions or data-availability statements were copied from the InhA or cysteine papers. All numbers and conclusions in this manuscript come from the molecular-recovery-debt project records. The author should still read the final PDF and confirm that the affiliation, email, ORCID, contribution statement and AI-use declaration are current and accurate for this submission.
