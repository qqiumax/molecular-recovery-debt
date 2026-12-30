# CPU mechanism exploration — recorded findings, issues, and remaining queue (2026-12-28 ~23:20)

## Recorded provenance issues/corrections (keep transparent)
- **Local water topology index mismatch (found during script72):** short-panel trajectories saved only `traj.dcd/state.csv/done.json`, no per-run solvated topology. Rebuilding the solvated system with `pm.build` gives a random water count (e.g. topology16226 atoms vs DCD16199), so topology-derived water atom indices exceed the DCD and caused an IndexError. The DCD ordering is deterministic: protein atoms first (`NP`), then water molecules as O,H1,H2 triplets, then ions at the end. DCD water-oxygen indices were therefore taken as `np.arange(NP, DCD_n_atoms − n_ions, 3)` using the fixed ion count from topology (28 for 1UBQ example). This **only affects local-water analysis**, not any previous protein-only analysis (all canonical protein frames select first NP atoms, verified). Re-ran script72 with corrected indexing; report actual results only if it completes.
- Earlier issues already documented: Å/nm bugs in panel/energy/token scripts fixed+rerun; old quench logging bug fixed+rerun; remote rental expiry lost old1CRN partial (later replaced by new remote+local cohorts); local OpenCL replaced by CUDA venv; one scp truncated by VPN drop retried with size/tar verification; topology mismatch for1UBQ heat310 initially used4AKE topology then corrected1UBQ-specific script. No numbers from invalid runs are used in conclusions.

## CPU mechanism findings so far (short-panel trajectories; exploratory, not causal)
1. **Ramachandran substate redistribution (script65):** heat increases basin occupancy total variation and φ/ψ distribution JS vs sham/pressure in1UBQ both cohorts; weaker remote1CRN/1VII; absent in1PGB. No increase in resultant R or basin entropy: deterministic population shift, not broadening. `RAMACHANDRAN_MECHANISM_EXPLORATORY.md`.
2. **Structural localization + effective free energies (script71):** shifts/TV concentrated in coil/loop and β-strand, low baseline packing-density residues; α-helices and high-contact core inert across all proteins. Heat excess in responsive proteins sits in coils/strands/low-contact;1PGB heat ≤sham in all categories. Inferred basin ΔG shifts mostly≤0.1–0.3 kJ/mol≪RT=2.48; rare-basin estimates noisy. `BASIN_STRUCTURAL_CATEGORIES_EXPLORATORY.md`.
3. **H-bond pair rewiring (script66):** heat increases occupancy turnover and lowers Jaccard in1UBQ both cohorts; weaker1CRN/1VII; minimal occupancy redistribution/strong-bond loss in1PGB. Correlates trajectory-level with basin TV (rho~.657) but not residue-localized (per-residue Hbond change vs torsion shift near0/negative). `HBOND_REWIRING_EXPLORATORY.md`.
4. **Heavy-atom contact network (script70):** heat increases normalized contact TV and per-residue occupancy change in1UBQ both cohorts (p=.0286), remote1CRN direction (p~.03–.06 native loss), weak1VII; 1PGB heat≈sham. Correlates with basin TV rho~.802 and mean shift.683; residue-local co-localization variable. `HEAVY_ATOM_CONTACT_EXPLORATORY.md`.
5. **Basin kinetics (script67):** switching remains frequent in all arms; no responder-specific kinetic trapping; mild heat slowing also in1PGB; residual is shifted population mixture, not frozen states. `BASIN_KINETICS_EXPLORATORY.md`.
6. **DCCM/collective coupling (script69):** no consistent heat-specific change in coupling/participation ratio; per-residue coupling change not co-localized with torsion shift. Largely negative. `DCCM_COUPLING_EXPLORATORY.md`.
7. Earlier negatives/controls: residue torsion hotspots do not replicate remote↔local (1UBQ r−.22,1VII−.02); baseline PCA slow modes not heat-specific; baseline token entropy/purity no predictor; static features/baseline RMSF no predictor; Hbond/total SASA/cavity/hydration counts no clean heat-specific signal (earlier coarse counts).

## Still runnable on CPU with existing data (not yet done)
### Mechanism exploration
- **Local hydration (script72, rerunning with corrected water indexing):** per-residue water-O coordination within4.5Å baseline vs late, heat vs sham, mapped to coil/strand/helix/low-contact and torsion shifts; did heat leave local hydration differences in plastic regions? Caveat sampled frames20/25, water count/ordering, no salt-bridge/water H-bond directionality.
- **Water residence/exchange lifetimes and protein-water H-bonds:** assign protein-water H-bonds by geometry (donor/acceptor), compute occupancy/persistence baseline vs late and near plastic segments; diffusive hydration around low-packing loops. More expensive CPU; exploratory.
- **Salt-bridge/charged interaction occupancy:** ASP/GLU–LYS/ARG heavy-atom contact/salt-bridge lifetimes baseline vs late; test whether ionic network remodeling accompanies loop shifts (especially1UBQ vs1PGB).
- **Backbone/dihedral transition flux direction:** build net basin-to-basin flux matrices (αR↔β↔PPII), not just occupancy TV; identify whether heat preferentially accumulates one direction and whether it is reversible on sub-ns timescale. Script65 saved aggregates only; can re-extract per-frame states (67 could output transition matrices).
- **Sidechain rotamer/hydrophobic packing changes:** compute chi1 rotamer occupancy and sidechain heavy-atom contact changes near low-contact loops; could couple to torsion redistribution; topology/protein-only data available; CPU feasible.
- **Sequence/structure determinants of plastic regions:** glycine/proline/charged fraction, loop length, DSSP; correlate with per-residue heat-specific torsion shift across cohorts (predefined categories, held-out remote/local); n modest, exploratory only. Also compare crystal B-factor per residue with shift (local flexibility control), using PDB B values.
- **Local stiffness/ANM response:** elastic network/ANM local force constant, predicted displacement under thermal/isotropic load vs observed torsion shift; baseline PCA already negative, but ENM is a different mechanical model; exploratory.
- **Collective normalized displacement / strain tensor:** local shear/volumetric strain from heavy-atom neighbors baseline→late around loops; relate to torsion basin shifts.

### Validation/rigor (CPU, existing data)
- **4AKE window sensitivity**: primary descriptor windows not yet re-extracted for4AKE (small-panel done); CPU re-extraction of24 validation trajectories feasible but heavy; local/remote GPU idle gap faster.
- **Multiplicity/FDR and pre-specified endpoint table:** collect all primary/secondary tests, report effect sizes/CIs, apply FDR; avoid new p-hunting.
- **Per-residue torsion/contact/Hbond maps in1PGB vs1UBQ matched structural categories:** test whether1PGB loops are equally mobile at baseline but simply relax reversibly; quantify baseline coil mobility and heat deltas side-by-side.
- **Leave-one-seed-out/jackknife sensitivity** for effect sizes; already have per-trajectory values.
- **Cross-representation consistency:** decoded token descriptors vs actual; raw dihedral geometric mean shifts; CA RMSD; already partly done; could compare per-trajectory rank concordance heat effect.
- **Parameter sensitivity of Ramachandran basin boundaries** (shift boundaries/toric hist bin number; alternate basin definitions) to ensure heat vs sham TV contrast not boundary artifact; CPU reanalysis of saved per-frame data only if saved; script65/71 aggregate only, need re-extract states once and re-bin quickly.

### Requires new GPU MD / external data (not CPU-only)
- Quench on1UBQ/1PGB (queued on new4090 after current lanes if time).
- 1PGB full heat/pressure gradient (running/queued; heat4203/3 downloaded pending analysis; pressure2500/8000 queued).
- Cross-force-field/water model/independent starting conformations; targeted torsion restraint/crosslinking causal intervention (e.g., low-contact loop segment vs helix control); additional held-out proteins/experimental NMR/HDX/smFRET—not possible from existing data alone.

## Current GPU state (for continuity)
- New RTX4090:1PGB independent replicas12/12 complete (download tar in progress/stalled; remote copy safe); 1PGB heat4203/3 complete (tar download background); pressure2500/8000 then quench1UBQ/1PGB queued automatically.
- Local RTX3060 CUDA:1UBQ heat320 seeds1301–1304:1/4 complete at last check.
- No git pushes since user instruction.
