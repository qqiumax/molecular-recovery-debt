# Causal torsion-restraint pilot interim (~18:30): coil stiffening strongly lowers absolute late amplitude but H1 heat-specific ΔΔ is NOT yet supported on primary late_norm; need matched controls

**Data available at snapshot:** local coil CUDA: heat1701, heat1702, sham1701 done (sham1702 running); remote helix4090: heat1701, sham1701 done (heat1702/sham1702 running; remote stops~18:43). All outputs from scripts88/89/90/95; prereg `PREREG_CAUSAL_MECHANISM_2026-12-29.md`; 1701 planned pilot with timing caveat.

## Descriptors / physical metrics
| condition | arm | seed | init_norm_split | late_norm_split | R_split | CA RMSD late Å | coil-target Rbase | helix-target Rbase |
|---|---|---:|---:|---:|---:|---:|---:|---:|
|coil|heat|1701|8.145|8.438|.267|.684|.9942|.9864|
|coil|heat|1702|8.647|8.527|.360|.620|.9947|.9860|
|coil|sham|1701|7.118|7.376|−.155|.575|.9945|.9861|
|helix|heat|1701|8.898|11.523|.583|1.543|.9790|.9970|
|helix|sham|1701|8.807|10.773|.438|1.317|.9795|.9970|

Manipulation check: coil-target baseline R .9942–.9947 in coil condition vs .9790/.9795 in helix condition; helix-target R .9970 in helix condition vs .9860–.9864 in coil condition → **bidirectional target stiffening works**.

## Torsion mechanism
| condition | arm | seed | mean_shift | mean_JS | mean_basinTV | Rbase→Rlate | Δentropy |
|---|---|---:|---:|---:|---:|---|---:|
|coil|heat|1701|.0444|.0387|.0316|.9889→.9892|−.0018|
|coil|heat|1702|.0489|.0430|.0490|.9893→.9886|+.0072|
|coil|sham|1701|.0380|.0296|.0334|.9883→.9888|−.0092|
|helix|heat|1701|.0999|.0805|.1043|.9830→.9721|+.0075|
|helix|sham|1701|.0891|.0654|.0734|.9840→.9811|+.0202|

## Paired primary H1 test on seed1701 (exploratory planned pilot pair)
| endpoint | coil heat−sham (1701) | helix heat−sham (1701) | ΔΔ = coil−helix | predicted H1 | result |
|---|---:|---:|---:|---|---|
|late_norm_split|+1.062|+.750|**+.312**|ΔΔ<0|**opposite/not supported**|
|CA RMSD late|+.109|+.226|−.117|ΔΔ<0|modest consistent|
|R_split|+.422|+.145|+.277|secondary|opposite/not reduced|
|torsion mean shift|+.0064|+.0108|−.0044|ΔΔ<0|slightly consistent|
|torsion JS|+.0091|+.0151|−.0060|ΔΔ<0|slightly consistent|
|torsion basin TV|−.0018|+.0309|−.0327|ΔΔ<0|consistent (coil heat−sham excess~0 vs helix+.031)|

Using coil heat mean n2 vs coil sham1701 gives late heat−sham ≈+1.107, R≈+.469, CA≈+.077; similar conclusion: coil restraint lowers **both** heat and sham late amplitude dramatically (coil heat~8.48/CA.65 vs helix heat11.52/CA1.54; coil sham7.38/.575 vs helix sham10.77/1.317) rather than selectively removing heat-specific excess. Torsion amplitude is also suppressed in both heat and sham coil arms (~.03–.05 vs helix~.07–.10), consistent with generic stiffening/dampening of late conformational change. Torsion basin TV heat−sham excess reduced specifically in coil (pilot), but primary late_norm ΔΔ not in predicted direction.

## Honest interpretation
- **Simple causal H1 as pre-specified (coil torsional plasticity causally drives heat-specific late residual excess relative to helix) is NOT supported by current pilot on primary phenotype.** Coil stiffening produces a large **absolute suppression of late structural/torsional deviation in both heat and sham**, and R_split heat−sham difference is preserved/enhanced; helix restraint does not suppress to same degree (helix sham/heat values high), but coil vs helix absolute comparison is **platform-confounded** (coil local3060 vs helix remote4090) and n=1 pair/n2 heat. Could be:
  (a) nonspecific global stabilization/dampening of late mobility by coil stiffening rather than heat-specific mechanism;
  (b) platform difference contributing to absolute coil vs helix; need same-platform local helix;
  (c) insufficient n; prospective coil sham1702/1703 and helix1702/1703 may change heat−sham estimates; do not finalize yet.
- **What survives as causal-ish pilot:** manipulation check passes; coil stiffening reduces absolute torsion fluctuation/redistribution and late amplitude (including sham), with heat−sham directionality R_split still present; basin-TV excess may be partially reduced. This challenges the causal interpretation derived from posthoc coupling; does not support declaring “coil plasticity causes heat residual” yet.
- **Next mandatory:** complete coil n3 pairs (local~19:23); remote helix pair1702 if before stop (~18:36); matched same-platform local helix full6 after coil (~21:25); calculate preregistered ΔΔ with n3 pairs/matched platform; if primary ΔΔ remains opposite/null in matched local data, honestly refute H1 causal version and reframe torsion coupling as generic association/possible nonspecific global stiffening effect. Do not change primary endpoint to torsion TV posthoc; report both.

## Remote GPU shutdown update (~18:35): data secured before host became unreachable
- All quench1UBQ3809/9 were already downloaded/analyzed before shutdown.
- Remote helix control completed heat1701/sham1701 and heat1702; **heat1702 descriptor: init9.342, late_norm8.705, R_split.406, late CA? (run90 updated), torsion? (run89 helix_remote partial not in summary because89 BATCHES changed to helix_local; TBD).** Remote heat1702 is much lower than heat1701(11.523/.583) → large seed heterogeneity, reinforcing that n1/2 pairs cannot establish causal effect. Remote sham1702 was running and was not finished/downloaded when SSH timed out at18:33; no partial trajectory used. Remote host became unreachable (connection timed out) around18:33, earlier than the nominal~18:43, so CHARMM36 never started and no remote second-forcefield data exist. Remote completion data saved locally: quench9 tar(s), helix_remote heat/sham1701 pair tar165,539,840B, heat1702 tar82,933,760B. All primary causal inference will use local same-platform RTX3060 coil vs helix_local complete6; remote helix_remote only exploratory pilot/reference.

## COMPLETE coil arm n=3 pairs (done19:21) and same-platform unquenched local control (~19:30)
### Coil restraint (local RTX3060; heat/sham seeds1701–1703)
| arm | n | init | late_norm_split | R_split | CA RMSD late Å | torsion shift | JS | basinTV |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|heat|3|8.307±.295|**9.093±1.058**|**.316±.047**|**.732±.142**|**.0519±.0093**|**.0453±.0080**|**.0413±.0089**|
|sham|3|7.117±.724|**8.323±2.016**|**−.099±.064**|**.709±.176**|**.0399±.0029**|**.0326±.0026**|**.0366±.0029**|

Paired heat−sham: late_norm **1701 +1.062,1702 +1.572,1703 −0.324 → mean +.770** (SD~.96); R_split +.422,+.473,+.351 → mean+.415; CA +.109,−.023,−.017→mean+.023; torsion shift diffs.0064,.0103,.0191 mean.0119; JS diffs.0091,.0091,.0200 mean.0127; TV diffs−.0018,.0114,.0045 mean.0047. **sham1703 is high10.639, not low**; coil heat1703=10.314. Manipulation check: coil-target Rbase .9942–.9952 across all6; helix-target .9845–.9864 (heatsham both) → passes.

### Same-platform unquenched standard1UBQ local (out_panel_local, seeds1101–1104; n4/arm) vs coil restraint
| endpoint | standard local heat−sham | coil heat−sham | change | note |
|---|---:|---:|---:|---|
|late_norm_split|heat11.372±.703 − sham8.810±.964 =**+2.562**|**+.770**|−1.79 (~−70%)|amplitude excess strongly reduced; coil heat absolute−2.28, sham−0.49 vs standard|
|R_split|.559±.068 − .143±.094 =**+.416**|**+.415**|~unchanged|directionality preserved despite amplitude suppression|
|CA RMSD late Å|1.517±.564 − .837±.130=**+.680**|**+.023**|−.657 (~−97%)|physical amplitude heat excess nearly abolished; coil heat.732 vs sham.709|
|torsion mean shift|.1248±.0223 − .0972±.0154=**+.0276**|**+.0119**|−.0157 (~−57%)|baseline mean also lower|
|torsion JS|.1022±.0098 − .0727±.0087=**+.0295**|**+.0127**|−.0168 (~−57%)| |
|basin TV|.1158±.0191 − .0817±.0106=**+.0341**|**+.0047**|−.0294 (~−86%)|nearly abolished excess|

**Interpretation update:** against same-platform unquenched local control, coil restraint has a large effect on **heat−sham excess in amplitude/CA/torsion JS/TV/shift**, despite also lowering sham absolute amplitude (8.81→8.32; heat11.37→9.09). R_split heat−sham difference remains intact (.416 vs.415) → restraint appears to suppress redistributive amplitude but not directional persistence. Still cannot assign region-specific causality without matched helix_local: remote helix1701 pair showed late diff+.750, R+.145, CA+.226, torsion shift+.0108/JS+.0151/TV+.0309 (platform remote4090; heat1702 partial late8.705 low). If local helix_local (running19:21→~21:25) shows similar suppression to coil, effect is nonspecific stiffening; if helix_local preserves heat−sham excess while coil suppresses it (especially CA/TV), torsional coil plasticity causal contribution is supported. Primary prereg endpoint remains ΔΔ late_norm coil−helix_local; report all endpoints without switching.

## Update ~20:05: first same-platform helix_local pair (seed1701) is in — direction supports H1, but n_helix=1 pair only
helix_local heat1701 done19:40:35 (wall1150.7s), sham1701 done19:59:50 (wall1154.7s); same local RTX3060 as coil. Descriptors: heat init9.547/late**10.772**/R**.540**; sham init6.528/late**8.221**/R**.0127**; heat−sham late**+2.551**, R+.528. Torsion heat shift.0923/JS.0793/TV.0919 vs sham.0563/.0442/.0532 → heat−sham excess .0360/.0351/.0387. CA late heat.887/sham.933 (−.046 noisy/odd). Manipulation: helix condition target coil R.9777/.9777, target helix R.9967/.9970 (vs coil condition coil.9944–.9948, helix.9856–.9857) → bidirectional target stiffening passes; helix sham late8.221 close to coil sham mean8.323 (so early remote “helix sham10.77” did not replicate locally; platform/seed).
Script96 provisional (coil n3 pairs vs helix n1 pair1701): late_norm coil heat−sham+.770 vs helix+2.551 → **ΔΔ−1.782** (predicted<0, direction supports H1; helix close to unquenched local standard+2.562); torsion shift ΔΔ−.0241, JS−.0225, TV−.0340 all direction consistent; R_split ΔΔ−.112; CA ΔΔ+.069 opposite/noisy. **n_helix=1 cannot estimate variance/exact p; no causal claim yet.** helix heat1702 running19:59:53; remaining sham1702/heat1703/sham1703 expected20:40/21:00/21:20; full ΔΔ then; CHARMM36 queued after.

## COMPLETE local same-platform helix_local n=3 pairs (sham1703 done~21:20) — directionally supportive pilot on primary late_norm and torsion JS/TV; underpowered n6 pending
Helix_local individual: heat1701 late10.772/R.540/CA.887; heat1702 9.653/.390/1.116; heat1703 **12.015/.456/1.167**; sham1701 8.221/.013/.933; sham1702 9.386/.192/1.027; sham1703 **9.040/.123/CA?**. Paired heat−sham late: +2.551,+.267,+2.975 → mean+1.931±1.48; R+.528,.198,.333→mean+.353; torsion shift heat.0923/.0933/.1164 vs sham.0563/.1056/.0768 → diffs+.0360,−.0123,+.0396 mean+.0211; JS+.0351,+.0047,+.0292 mean+.0230; TV+.0387,+.0031,+.0155 mean+.0191. Manipulation passes across all6: helix target R.9967–.9970, coil target R.9770–.9778; coil arm coil.9944–.9952/helix.9856–.9864.
Coil n3 pairs: late heat−sham mean+.770±.957 (1.062,1.572,−.324); R+.415±.061; CA+.023±.074; torsion shift+.0119/JS+.0127/TV+.0047.
| endpoint | coil mean h−s (n3) | helix_local mean h−s (n3) | ΔΔ | H1 predicted | exact randomization two-sided p (n=6,20 splits) |
|---|---:|---:|---:|---|---:|
|late_norm_split|+.7697|+1.9310|**−1.1612**|ΔΔ<0; direction supports|.30|
|R_split|+.4154|+.3530|+.0624|≈0/null|.60|
|CA RMSD late Å|+.0229|−.1744|+.1974|opposite/noisy|.40|
|torsion mean shift|+.0120|+.0211|−.0091|direction supports|.70|
|torsion JS|+.0127|+.0230|−.0103|direction supports|.40|
|basinTV|+.0047|+.0191|−.0144|direction supports|.30|
|late_norm_shared|+1.3458|+1.9887|−.6430|direction supports|.50|
Absolute means coil heat9.093/sham8.323; helix heat10.813/sham8.882; coil heat/sham ratio1.0925 vs helix1.2174 (log interaction direction same as additive suppression; sensitivity only, not primary). With n=6 pairs exact randomization minimum two-sided p=.10; observed .30 for primary is underpowered, not null. **Status: directionally supportive pilot on preregistered primary (late amplitude) and torsion JS/TV; R null, CA opposite/noisy; cannot call causal established. Expansion n6 (coil/helix seeds1704–1706) auto-started on local RTX3060 ~21:20 after helix_local done; n=6 total pairs target; no platform pooling.**

## Update 00:00-00:16 (2026-12-30): coil n6 complete; helix_local n4 complete (1704 pair added); provisional coil n6 vs helix n4
- coil n6 heat9.093? wait actual: see local CSV; late_norm heat8.963±.832, sham7.955±1.458, paired heat−sham mean+1.007±.979 (4/6 positive: +1.062,+1.572,−.324,+1.316,+.087,+2.332); R mean heat.296/sham.024 diff+.272; torsion shift/JS/TV heat.0501/.0443/.0425 vs sham.0405/.0337/.0350; CA heat.878/sham.667.
- helix_local n4: pairs +2.551,+.267,+2.974,+.695 (1704 heat8.985/sham8.290) mean+1.622. Provisional ΔΔ coil−helix = **−.615** (late_norm primary), exact two-sided p=.4095 (one-sided .214; n6 vsn4,210 allocations); JS ΔΔ−.0187 exact p=.0476 two-sided (nominal secondary uncorrected), TV−.0152 p=.0857, shift−.0189 p=.133; R−.060 p=.714; CA+.269 opposite p=.271; late_shared−.572 p=.557. All secondary uncorrected; final n6/n6 pending helix1705/1706 (~00:17/00:37/00:57/01:17). Do not claim established.
