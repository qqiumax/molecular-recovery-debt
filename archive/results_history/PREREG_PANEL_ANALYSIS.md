# Pre-specified analysis plan for the queued multi-protein short-protocol panel (written before panel data existed)

**Date/time:** 2026-12-27 ~22:15 Asia/Shanghai. Data: remote queue `remote_panel_queue.sh` will run 1UBQ, 1PGB, 1CRN, 1VII (seeds1001–1004 × sham/heat380K150ps/pressure5000bar150ps; 500ps recovery; 2ps frames). No panel trajectory had completed at the time of writing. These definitions are frozen before inspecting panel outcomes.

## Questions
1. Do multiple unrelated proteins show a reproducible, interpretable relaxation pattern?
2. Is any pattern explained by deposited energy/perturbation severity rather than heat vs pressure label?
3. What mechanism/predictor (flexibility, local geometry, H-bond network) explains it?

## Primary outcome (direction-independent)
`late_norm_split` = mean per-residue norm of actual-ENSEMBITS descriptor late(0.6–0.85ns) minus independent baseline half B(0.1–0.2ns), using perturbation reference baseline half A for `init_norm_split`. Primary normalized amplitude: `A_norm = late_norm_split / init_norm_split`.
For each protein arm: mean±SD across seeds; report individual values. A **reproducible relaxation pattern** is pre-defined as the same directional ordering of `A_norm` in at least 3 of 4 new panel proteins plus the two existing proteins where estimable (sign-count; exact tests with n=4/arm have minimum two-sided p=.0286 for complete separation, so we report effect sizes/individual points, not just significance). Pre-specified secondary directional metric: `R_split` (self-aligned; descriptive only).

## Energy/severity controls (pre-specified)
- Per trajectory from `state.csv`: mean PE, T and density in baseline/perturb/late; derive ΔPE, ΔKE=1.5·N_atoms·R·ΔT, total ΔE=ΔPE+ΔKE; pressure compression work pΔV from first-frame box volume; normalize by number of atoms/residues: `e_dep = ΔE_total/N_atoms`.
- Test across panel +4AKE dose points: does `late_norm_split` (or A_norm) scale with `e_dep` across heat and pressure perturbations? Report Spearman/linear fit and leave-one-protein-out.
- Compare heat420 vs pressure5000 in4AKE (matched initial geometric norm) and queued quench control (first100ps recovery γ=10/ps) to separate initial displacement, residual temperature and deposited energy.
- If a mild-heat energy-matched batch is run (e.g. 4AKE heat320/330 seeds), it is a prospective comparison to pressure5000 compression-work scale; analysis frozen similarly.

## Mechanism outcomes (secondary/exploratory, frozen definitions)
- Per-residue actual late_norm; broadness = fraction of residues with heat>pressure. Flexibility decoupling = Spearman across residues of late_norm vs baseline Cα RMSF after alignment; expected exploratory pattern from4AKE: heat rho≈0, pressure rho>0.
- Local late flexibility: mean Cα RMSF late−baseline by arm (not arm-specific increase expected).
- H-bond and SASA: total H-bonds (Baker-Hubbard) and SASA baseline→late, by arm; if coarse counts null, do not claim mechanism.
- Token/hotspot: matched10ps-block L0 and (L0,L1,L2) families, frozen candidate set from4AKE (816,840,7,727,712,691; high-residual502/475); replication requires same token/family in different proteins or same residue-type/motif, not just same residue index; report overlap counts and mean late_norm; block duration matched.
- No outcome switching after inspecting panel; exploratory post-hoc findings must be labeled as such.
