# Local perturb-only coil n3 complete10:03:59 — partial timing replication, but local perturb-only differs from remote (2026-12-30 ~10:10)

Local RTX3060 staged runner99; perturb_only coil k300 coil34, restraint only during150ps perturb (baseline/recovery k=0); trace heat1701 baselineE0/force0, perturb meanE93.794 kJ/mol/max153.7, meanforce2.796; recoveryE0/force0 (verified). All6 done10:03:59 (`ALL DONE wall_s7200.7`); n3 pairs seeds1701–1703. Non-target region started10:04:04 (52torsions k392.3077 mode all) expected~12:04; remote all complete/idle. Outputs `panel_results/local_staged_timing_full.csv` (recovery_coil/recovery_helix/perturb_coil), `mechanism_explore/local_staged_timing_torsion_per_trajectory.csv` (script127). Exploratory n3; exact p floors; posthoc; freeze pending nontarget.

## Local perturb-only coil ENSEMBITS
| arm | seed1701 | seed1702 | seed1703 | mean±SD |
|---|---:|---:|---:|---:|
|heat late_norm|11.512|8.914|11.720|10.715±1.563|
|sham late_norm|11.442|9.366|10.892|10.567±1.075|
|paired heat−sham|+.070|−.452|+.828|**+.149±.644**|
R heat−sham+.146,−.142,+.283 mean+.096.
Local comparison: recovery-only coil**+.005±3.439** (R+.243; torsion≈0); recovery-only helix**+1.611±1.565** (R+.414; torsion all3 positive); perturb-only coil**+.149±.644** (R+.096). Perturb−coil vs recovery−coil ΔΔ+.144 exact p=.90; perturb−coil vs recovery−helix ΔΔ−1.462 exact p=.30. So perturb-only coil amplitude heat−sham is low/intermediate (not high like recovery-only helix), and not significantly different from either.

## Local perturb-only torsion
heat−sham shift+.0133,−.0302,+.0382 → mean**+.0071**; JS+.0125,−.0151,+.0101 →mean**+.0025**; TV+.0197,−.0432,−.0042 →mean**−.0092**. Thus local perturb-only coil torsion excess≈0/mixed (not clearly positive), unlike recovery-only helix all3 positive. Perturb-only−recovery-helix interactions: shift DD−.0400 p=.20; JS−.0265 p=.10; TV−.0440 p=.20 (n3vs3).

## Local vs remote staging profile (paired heat−sham means)
| mode | local late | remote late | local torsion JS/TV | remote torsion JS/TV |
|---|---:|---:|---|---|
|all-stage coil (local n6/remote n3)|+1.007 (primary)|−.441|local torsion ΔΔ secondaries ns|≈0/negative|
|recovery-only coil|+.005|−.069|−.0039/−.0113≈0|+.0004/−.0040≈0|
|recovery-only helix|+1.611|+2.047|+.0290/+.0347 (all3+)|+.0227/+.0114 positive|
|perturb-only coil|+.149|+.671|+.0025/−.0092≈0/mixed|+.0276/+ .0220 positive|
|non-target region|pending|+.901|pending|+.0178/+ .0111 positive|

## Interpretation (calibrated; weaker than earlier timing narrative)
- Cross-platform robust part: recovery-only coil mean heat−sham amplitude/torsion excess≈0 on both platforms; recovery-only helix preserves strong positive amplitude/R/torsion on both. Local/remote group means replicate this contrast.
- **However local perturb-only coil does NOT replicate remote perturb-only positive torsion excess**: remote perturb-only JS+.0276/TV+.0220 positive with amplitude+.671; local perturb-only JS+.0025/TV−.0092≈0 and amplitude+.149 low/intermediate, closer to local recovery-only coil (~0) than local recovery-only helix (+1.611/+.029/+.035). Local perturb-only−helix interactions direction negative (JS p=.10; TV p=.20) though ns.
- Therefore the stricter claim "only recovery-stage coil restraint eliminates excess; perturb-only preserves it" holds directionally on remote n3 but is **not robust locally**: on local, coil stiffening during perturbation-only also yields near-zero/mixed torsion excess and low amplitude heat−sham (though n3/high variance/no significance). Possibilities: carryover/state dependence from perturb-only coil (k=0 released but ensemble changed), nonspecific coil stiffening effect regardless of stage, platform/seed heterogeneity, or underpowered null. Cannot use local perturb-only as positive H2 timing specificity; it weakens cross-platform H2 timing specificity. Region specificity still to be tested by local non-target (~12:04) and remote already positive (n3).
- Overall H2 remains exploratory/underpowered and now has a cross-platform inconsistency in perturb-only arm; primary local all-stage weak; max claim unchanged: no causal establishment. Freeze after local nontarget; report all results.
