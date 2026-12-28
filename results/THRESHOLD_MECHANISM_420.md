# Threshold heterogeneity mechanism: 420 K reveals hidden torsional responsiveness in 1PGB

**Date:** 2026-12-28 ~23:50. Combining new4090 dose gradients with existing short-panel cohorts; CPU mechanism extraction script65 (now includes heat420 trajectories of1PGB/1UBQ); energy from state logs; no new claim beyond exploratory n3 at420.

## Dose–response phenotype
| Protein | heat310 late | heat320 late | heat380 late | heat420 late | 380 conclusion | 420 conclusion |
|---|---:|---:|---:|---:|---|---|
|1UBQ (energy/atom +.325/.643/+2.476/+3.667)|10.82|8.95|11.69 (n8)|**12.33±1.37 (n3)**|positive|strong positive|
|1PGB (energy/atom +.304/.645/+2.469/+3.663)|6.09|8.73|**8.18±2.06 (n8 combined)**|**12.04±1.67 (n3)**|negative/no excess|**strong positive**|

- At380 K1PGB combined old+new8 seeds/arm: late8.183 heat vs8.127 pressure/8.492 sham, AUC.469; no residual.1UBQ robust positive at380.
- At420 K, both1PGB and1UBQ show strong residual (late12.04/R.602 vs12.33/R.484), with essentially identical deposited energy/atom (~3.66–3.67 kJ/mol;4AKE420 also late11.84/R.598 at3.68). So1PGB is not intrinsically incapable—its threshold is higher; by420 all three tested proteins respond comparably.

## Mechanism signature at threshold crossing (Ramachandran substate redistribution; script65)
| Protein/condition | mean torsion shift (rad) | mean JS (bits²) | mean basin TV | frac residues TV>0.1 | R_base→R_late | Δentropy |
|---|---:|---:|---:|---:|---|---:|
|1PGB heat380 (n4)|.0743|.0598|.0501|.162|.9792→.9794|−.0033|
|1PGB pressure380 (n4)|.1115|.0815|.0740|.199|.9782→.9792|+.0081|
|1PGB sham380 (n4)|.0841|.0592|.0620|.190|.9796→.9775|+.0082|
|**1PGB heat420 (n3)**|**.1539**|**.1216**|**.1120**|**.259**|**.9773→.9790**|**−.0044**|
|1UBQ heat380 remote (n4)|.1308|.1013|.1092|.321|.9768→.9779|−.0035|
|**1UBQ heat420 (n3)**|**.1489**|**.1082**|**.0950**|**.275**|**.9752→.9773**|**+.0016**|

- At380 K1PGB heat had mean torsion shift.074/basinTV.050 no greater than sham (.084/.062) or pressure(.112/.074), matching its absent residual.
- **At420 K1PGB heat switches to shift.154 rad/JS.122/basinTV.112**, essentially the same magnitude as1UBQ heat380–420 (.131–.149/.095–.109); fraction residues TV>0.1 rises to.259; yet R~.977→.979 and entropy change−.004 (no broadening/disorder). Its basin occupancy shifts from β.410→.425(+.015), other presumably decreases; similar magnitude to heat effects in responders.
- Thus the same protein shows a **dose-dependent onset of the torsional redistribution signature coinciding with onset of the late residual**: 380 K no residual/no shift; 420 K strong residual/strong shift. This is stronger mechanistic correspondence than cross-protein correlation alone because it is a within-protein dose response crossing the threshold (though n3 at each new dose, exploratory).

## Mechanistic interpretation
1. **Susceptibility is threshold heterogeneity, not responder/nonresponder identity.** Proteins differ in how much effective perturbation energy/temperature is required to push their Ramachandran/packing landscape into a persistently shifted substate mixture; 1PGB's threshold lies between380 and420 K, 1UBQ/4AKE at or below380 K.
2. The threshold likely reflects local plastic network (coil/strand, low-packing) stability/coupling; once exceeded, similar collective torsional/packing redistribution occurs in both proteins (supported by heavy-contact/Hbond turnover higher in resistant? At420 not yet measured for1PGB contacts/Hbond—next quick CPU check possible).
3. No new deep minimum/entropy rise: even at420 R/entropy unchanged; same equilibrium-like reversible redistribution mechanism.
4. This provides a falsifiable general hypothesis: **each protein has a heat-energy threshold for persistent torsional/packing residual; below threshold no redistribution, above threshold magnitude rises steeply and mechanism signature appears; pressure at tested doses fails to reach threshold because deposited mechanical/compression work is lower.** Test:420 K on1VII/1CRN/borderline and intermediate T for1PGB/1UBQ; already queued pressure gradients; 50ns directional persistence separate.

## Caveats
- 420 K n=3 per protein; significant seed variance at320; single short recovery window; 1PGB420 three trajectories could be inhomogeneous (need inspect individual R/late); no pressure curve complete for1PGB yet; energy/atom same but temperature/energy deposition pathway differs; not causal proof; no held-out protein prediction; no external validation. No git push.

## Independent network signatures also switch on at 420 K in 1PGB (CPU scripts66/70 extended)
**H-bond pair rewiring (heat/sham; sampled baseline20/late25 frames):**
| Protein/condition | n | normalized Hbond occupancy TV | Jaccard pairs occ≥.2 | fraction strong Hbonds lost | mean abs per-res Hbond change |
|---|---:|---:|---:|---:|---:|
|1PGB heat380|4|.0632|.813|.032|.245|
|1PGB sham380|4|.0575|.873|.029|.220|
|**1PGB heat420**|3|**.0848**|.796|**.104**|**.347**|
|1UBQ heat380 remote|4|.1027|.722|.079|.366|
|1UBQ sham380 remote|4|.0740|.803|.055|.274|
|1UBQ heat420|3|.1010|.759|.078|.331|

**Heavy-atom native contact network turnover:**
| Protein/condition | n | normalized contact TV | mean abs per-res occupancy change | native lost fraction | gained mass | mean contact occ base→late |
|---|---:|---:|---:|---:|---:|---|
|1PGB heat380|4|.0280|.200|.0265|4.76|.797→.801|
|1PGB pressure380|4|.0265|.184|.0265|4.16|.782→.781|
|1PGB sham380|4|.0290|.190|.0256|4.95|.790→.793|
|**1PGB heat420**|3|**.0499**|**.400**|**.0683**|6.17|**.782→.756 (−.025)**|
|1UBQ heat380 remote|4|.0480|.356|.0486|12.13|.729→.734|
|1UBQ sham380 remote|4|.0331|.272|.0368|7.88|.740→.740|
|1UBQ heat420|3|.0398|.308|.0383|10.10|.730→.735|

- At380 K1PGB heat matches sham/pressure on Hbond occupancy turnover/strong-bond loss and heavy-contact turnover/native loss; at420 K **all three channels jump**: Hbond TV.063→.085, strong Hbond loss.032→.104, per-res change.245→.347; heavy-contact TV.028→.050, per-res change.200→.400, native lost.027→.068, mean heavy contact occupancy decreases−.025. These values approach or exceed1UBQ heat380/420 levels (1PGB420 heavy-contact TV.050 >1UBQ420.040).
- This triple convergence across independent representations (backbone torsion basin distribution, H-bond pair occupancy, heavy-atom packing contacts) plus phenotype (late_norm/R_split) at the same within-protein threshold crossing is the strongest mechanistic evidence so far for **threshold-gated collective torsional/packing redistribution**; it is still n3 at420, short-window, correlational (not causal) and requires independent replication/perturbation to confirm. No git push.

## Same structural localization at threshold: 1PGB420 jump is carried by coil/strand, not helix (script71 extended)
Per-residue mean torsion shift/TV/JS by predefined DSSP category:
| Protein/condition | coil mean shift / TV / JS | strand mean shift / TV / JS | helix mean shift / TV / JS |
|---|---:|---:|---:|
|1PGB heat380 remote|.102 / .084 / .071|.084 / .056 / .071|.027 / .0025 / .024|
|1PGB sham380|.113 / .102 / .076|.093 / .071 / .067|.036 / .0003 / .029|
|**1PGB heat420**|**.247 / .214 / .203**|**.146 / .103 / .114**|.052 / .0010 / .036|
|1UBQ heat380 remote|.171 / .135 / .115|.117 / .116 / .099|.063 / .038 / .054|
|**1UBQ heat420**|**.204 / .115 / .125**|.119 / .108 / .112|.058 / .017 / .043|

- At380K1PGB heat coil/strand shifts are at/below sham/pressure; at420K they jump to coil shift.247 (largest among the four heat conditions), TV.214, JS.203, strand shift.146/TV.103; **helix remains essentially inert (~.052/TV.001)**. Thus 1PGB's threshold crossing recruits the **same structural class—coils/loops and β-strands—rather than helices/core**. This structural localization is preserved across proteins and across the within-protein dose jump, strengthening the mechanistic principle: heat threshold gates torsional/packing redistribution in low-packing plastic segments; helices stay rigid regardless.
- At420K n3 per protein; no packing-class labels for420 yet (script71 packing map built from standard residue table); caveat; still exploratory. No git push.

## Threshold windows refined by independent local replication and borderline420 tests (2026-12-28 ~23:15)
- **1UBQ:** independent local RTX3060 CUDA heat320 seeds1301–1304 (n4) late9.030±.818/R.218; remote heat320 n3 late8.949±1.389/R.044; combined n7 late≈9.0/R≈.14 ≈ sham(9.25)/pressure5000(9.65)/pressureR(.116). Thus heat320 is genuinely sub-threshold/no clear residual; heat380/420 strong (11.69/12.33). Threshold for1UBQ lies between320 and380 K (energy/atom.64–2.48). Remote heat310 n3 high late10.82/R.187 is likely small-sample noise at sub-threshold dose; do not claim heat310>320 biology without local310 replication.
- **1PGB:** heat3106.09, heat3208.73 (≈sham8.81), pressure2500(6.98)/pressure380(8.13)/sham380(8.49) all low; heat42012.04 strong. Threshold lies between380 and420 K for1PGB (2.47–3.66 kJ/mol/atom).
- **4AKE:** heat3108.69/heat3208.85≈sham8.87; heat3509.62>sham; heat38010.19, heat42011.84; threshold appears between320 and380 K (likely~350). Pressure2500–8000 low.
- **1VII heat420 (new threshold test, n3):** late13.838±4.549 (individual18.499,13.607,9.409), R_split.435±.189; energy/atom3.67; vs heat380 pooled12.62/R.538. Phenotype does not jump cleanly—still highly variable/overlapping; however Ramachandran mechanism at420 is stronger: mean shift.1437±.0581, JS.1170, basinTV.0972 vs heat380 remote.1322/.0965/.0774 and local.0871/.0674/.0658; R~.981 unchanged; Δentropy+.0105 noisy. Interpretation:1VII likely already near/above threshold at380 in some seeds;420 increases mechanism signature modestly but seed variance large;1VII remains heterogeneous/borderline, not clean threshold confirmation. n3 only.
- **1CRN heat420:** running/not yet analyzed at this snapshot.

## 1CRN420 completed (seeds911–913 n3; early23:40)
- energy/atom3.66; init7.674±1.109; late7.351±2.145 (4.876,8.664,8.512); R_split.295±.303 (−.055,.471,.468). Compare1CRN heat380 pooled n8: late7.330±2.157/R.256; pressure3806.101/R.024; sham3806.234/R.197. **No off→on jump at420**;1CRN remains weak/inconclusive. Therefore clean 380→420 switch is demonstrated in1PGB only;1VII420 heterogeneous;1UBQ/4AKE already positive at380. General “420 threshold for all” hypothesis not supported; threshold-like transition is protein-specific with potential thresholds >420 or amplitude/scale differences. Raw cross-protein late_norm comparisons are not physically normalized. Need dense1PGB grid (running) and protein-normalized/CA RMSD metrics.

## Basal kinetics and directional flux at 420 K (script67 extended to heat420; n3 each)
| Protein/cohort | arm | switch rate base→late | Δ rate | late β→PPII / PPII→β counts (mean) | late αR→other / other→αR | fraction residues visiting>1 basin late |
|---|---|---:|---:|---:|---:|---:|
|**1PGB heat420**|heat|.0933→.0961|+.0028|**215.7 / 217.3**|52.0 / 51.3|.481|
|1PGB heat380|heat|.1063→.1020|−.0043|226.0 / 226.8|65.8 / 65.8|.477|
|1PGB sham380|sham|.1058→.1068|+.0010|226.3 / 223.5|69.5 / 69.5|.486|
|1PGB pressure380|pressure|.0962→.1076|+.0113|229.3 / 227.0|61.3 / 60.8|.481|
|**1UBQ heat420**|heat|.1342→.1322|−.0020|**393.0 / 397.0**|98.0 / 98.7|.649|
|1UBQ heat380 remote|heat|.1448→.1373|−.0074|417.0 / 414.0|100.3 / 100.3|.679|
|1UBQ sham380 remote|sham|.1383→.1368|−.0015|403.5 / 405.8|100.3 / 100.8|.655|

- At420 K both1PGB and1UBQ retain high per-residue switching (~.096/.132 per frame), similar to baseline/380; **no heat-specific slowing/kinetic trapping at420**. Forward/reverse transition counts are nearly equal (1PGB420 β↔PPII215.7/217.3; αR↔other52.0/51.3; individual seeds911–913 all balanced).1PGB420 phenotype/basin shift therefore coexists with fast reversible exchange, not frozen conformers or directed flux. Supports “shifted substate population over sampled window”; still not proof of thermodynamic equilibrium/detailed balance.1VII/1CRN420 kinetics not computed. No git push yet.
