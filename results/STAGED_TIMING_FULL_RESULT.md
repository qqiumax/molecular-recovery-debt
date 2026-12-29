# Remote staged timing controls — full perturb-only coil n3 + three-mode comparison (05:05, 2026-12-30)

Remote RTX4090 corrected runner99 staged queue; n3 pairs each seeds1701–1703 heat/sham. perturb_coil completed05:02:37 (6/6, `perturb_coil6.tar`497,827,840B), then non-target region started05:02:40 (52 torsions k392.3077 mode all; 27 residues outside coil/helix; total curvature20400) pending~05:45. Downloads all verified; outputs `panel_results/staged_timing_results.csv`; `mechanism_explore/staged_timing_torsion_per_trajectory.csv` (scripts88,122). Restraint trace perturb-only heat1701: baseline E=0/force0; perturb meanE92.609 kJ/mol/max131.4, force mean2.789; recovery E=0/force0 → only perturb stage active verified. Recovery-only traces verified similarly. Exploratory; remote platform; n3; do not pool with local primary; not final mechanism.

## ENSEMBITS late_norm_split / R_split (mean±SD)
| condition (mode) | heat | sham | paired heat−sham late | R heat−sham |
|---|---:|---:|---:|---:|
|all-stage coil (earlier remote replication)|8.891±.695|9.332±.463|−.441±.447 (−.349,−.927,−.047)|+.159|
|all-stage helix (earlier remote replication)|10.909±.351|9.243±1.422|+1.666±1.545 (+.412,+1.194,+3.392)|+.349|
|recovery-only coil|10.641±.730|10.710±1.165|**−.069±.622** (−.486,−.367,+.645)|+.182|
|recovery-only helix|11.253±1.415|9.206±.970|**+2.047±1.689** (+3.173,+2.862,+.105)|+.409|
|perturb-only coil|10.441±.919|9.770±.087|**+.671±.929** (+.542,+1.658,−.187)|+.067|

Pairwise ΔΔ late (recovery/perturb modes): recovery_coil−recovery_helix=−2.116 (p2=.20,p_dir=.10); recovery_coil−perturb_coil=−.740 (p2=.30,p_dir=.15); perturb_coil−recovery_helix=−1.376 (p2=.30,p_dir=.15). All n3vs3; hetero.
Torsion heat−sham means:
- recovery_coil: shift+.0099, JS+.0004, TV−.0040 ≈0.
- recovery_helix: +.0092/+.0227/+.0114 positive.
- perturb_coil: shift+.0284, JS+.0276, TV+.0220 positive (retains torsional redistribution response).
Absolute late residuals in recovery/perturb modes ~10–11 for heat; sham differs by mode (perturb-coil sham9.77 low variance; recovery-coil sham10.71 high; recovery-helix sham9.21); baseline/perturb free vs restrained changes ensemble; cross-mode absolute values not directly comparable; use paired heat−sham.

## Timing pattern (exploratory)
- **Recovery-only coil is uniquely associated with both amplitude heat−sham excess≈0 and torsion heat−sham excess≈0**, whereas recovery-only helix preserves amplitude(+2.047) and torsion excess(JS+.0227/TV+.0114).
- Perturb-only coil shows intermediate positive amplitude excess(+.671) and positive torsion heat−sham(+.028/+ .028/+ .022), i.e. releasing restraint during recovery does NOT reproduce recovery-only coil's near-zero torsion excess; partial amplitude attenuation maybe but n3/heterogeneous.
- All-stage remote coil (restraint throughout) gave negative amplitude heat−sham(−.441), R+.159; direction strong H1; recovery-only coil removes excess without overt negative; perturb-only retains positive torsion response; suggests timing matters and recovery-stage coil flexibility specifically maintains heat−sham amplitude/torsion excess (H2 timing support) on remote.
- **But** all remote staged data n3, remote platform (local primary weak; local recovery-only coil seed1701 preview heat−sham+3.094 vs remote−.486); mode changes baseline/perturb ensemble (absolute late differences); no local completion yet; non-target region pending; no formal multiplicity across many timing contrasts; exact p=.2–.3. This is exploratory timing signal, not established H2/causality. Local staged controls (recovery_coil running; recovery_helix/perturb/nontarget ~12:10) are decisive for platform robustness; do not headline remote timing before local data.
