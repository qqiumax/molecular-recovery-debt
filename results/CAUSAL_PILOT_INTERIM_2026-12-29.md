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
