# Exploratory domain localization of late residual (4AKE actual descriptor)

**Date:** 2026-12-27 ~21:00. **Exploratory, shared-baseline** `delta_late` per residue (ENSEMBITS actual 256-D), discovery24 + validation18/19. Domain definitions (E. coli Adk): CORE residues1–29,60–117,168–214 (134 aa); LID 118–167 (50 aa); NMP-binding 30–59 (30 aa). File `domain_residual_exploratory.csv`.

| Dataset | Domain | heat late_norm | pressure late_norm | sham late_norm | heat−pressure |
|---|---|---:|---:|---:|---:|
| discovery | CORE | 9.826 | 7.320 | 7.915 | +2.506 |
| discovery | LID | 8.989 | 7.658 | 7.372 | +1.331 |
| discovery | NMP | 10.324 | 7.952 | 8.536 | +2.372 |
| validation | CORE | 9.920 | 7.563 | 7.973 | +2.357 |
| validation | LID | 8.963 | 7.933 | 7.007 | +1.030 |
| validation | NMP | 10.429 | 8.992 | 8.081 | +1.437 |

- Heat residual is broadly distributed across all three domains; highest absolute residual in NMP-binding and CORE, smaller heat−pressure contrast in LID.
- No evidence for a single localized hinge/domain origin; this argues against a simple LID-only mechanism but is not a mechanistic proof.
- Caveats: shared-baseline phase means; finite-sampling noise floor large and not subtracted per domain; descriptor RMS mixes amplitude/variance; domain boundaries approximate; no hydrogen-bond/contact/cavity/water analysis yet.
