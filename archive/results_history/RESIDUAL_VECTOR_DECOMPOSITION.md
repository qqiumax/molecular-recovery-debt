# Exploratory time-resolved ENSEMBITS residual-vector decomposition (~01:30, 2026-12-30)

Script108 (CPU) on completed local same-platform coil n6 + helix_local n6 trajectories; 24 trajectories×3 recovery windows=72 rows; output `mechanism_explore/causal_vector_decomposition_per_trajectory.csv`.

## IMPORTANT window/provenance correction
Primary `late_norm_split` and `R_split` from script88 use DCD frames indices `L=xyz[300:425]`, baseline `0:100`, perturb `100:175` (2ps frames; recovery is frames175:425=0–500ps after return to300K). Therefore frames300:425 correspond to **recovery250–500ps** (absolute600–850ps), **not** recovery300–500ps as loosely stated in earlier prose. Numeric values are unchanged. The re-run script108 uses the exactly aligned windows: early recovery0–100ps (frames175:225), mid100–250ps (frames225:300), late250–500ps (frames300:425). Validation against stored primary: late_norm_mean vs late_norm_split correlation1.00000, max abs diff1.8e-5; R_window vs retention_split correlation1.00000, max abs diff2.6e-5.

## Definitions
Per residue i: dp_i=P−B_A (early perturb change), dl_i=W−B_B (recovery-window change vs baseline halfB). signed projection `proj_i=dot(dp_i,dl_i)/||dp_i||`; parallel vector=(proj_i/||dp_i||)dp_i; orthogonal=dl_i−parallel; parallel_abs_mean/orthogonal_mean are per-residue vector-norm means; orthogonal_fraction=orthogonal_mean/late_norm_mean; R_window=mean(proj_i)/mean(||dp_i||) (same construction as script88). This is an exploratory decomposition in the ENSEMBITS descriptor space, not a physical force/energy decomposition.

## Arm means
| condition | arm | window | late_norm | parallel_abs | orthogonal | orth_fraction | R |
|---|---|---|---:|---:|---:|---:|---:|
|coil|heat|early0–100|9.764|4.242|8.352|.857|.390|
|coil|heat|mid100–250|9.379|4.098|8.029|.857|.332|
|coil|heat|late250–500|8.963|3.720|7.751|.865|.296|
|coil|sham|early|7.546|2.644|6.771|.897|.070|
|coil|sham|mid|7.746|2.894|6.828|.884|−.049|
|coil|sham|late|7.955|2.753|7.127|.896|.024|
|helix|heat|early|10.430|4.835|8.705|.835|.491|
|helix|heat|mid|10.210|4.322|8.776|.861|.387|
|helix|heat|late|10.051|4.048|8.767|.873|.377|
|helix|sham|early|8.820|3.076|7.936|.903|.134|
|helix|sham|mid|9.066|3.172|8.188|.902|.151|
|helix|sham|late|8.649|3.022|7.828|.905|.108|

## Paired heat−sham differences (coil vs helix; n6 each)
| window | endpoint | coil Δ mean (SD) | helix Δ mean (SD) | ΔΔ coil−helix | exact two-sided p |
|---|---|---:|---:|---:|---:|
|early0–100|late_norm|+2.218(1.61)|+1.610(1.27)|+.607|.476|
|early|parallel_abs|+1.597(1.18)|+1.759(1.45)|−.162|.851|
|early|orthogonal|+1.581(1.24)|+.769(.85)|+.812|.208|
|early|R|+.321(.16)|+.357(.17)|−.036|.701|
|mid100–250|late_norm|+1.632(.95)|+1.144(.96)|+.488|.381|
|mid|parallel_abs|+1.204(.92)|+1.150(1.02)|+.054|.903|
|mid|orthogonal|+1.201(.63)|+.589(.64)|+.612|.119|
|mid|R|+.382(.20)|+.237(.08)|+.145|.130|
|late250–500|late_norm|+1.007(.98)|+1.403(1.33)|**−.395**|.561|
|late|parallel_abs|+.967(.81)|+1.026(1.12)|−.059|.918|
|late|orthogonal|+.624(.77)|+.938(1.15)|−.314|.589|
|late|orth_fraction|−.031(.041)|−.032(.048)|+.001|.976|
|late|R|+.272(.24)|+.269(.17)|+.003|.981|

## Raw late-window correlations across24 trajectories
late_norm vs orthogonal_mean r=.969; vs parallel_abs .793; vs R .495. R vs parallel_abs .752; R vs orthogonal .348; orth_fraction vs parallel_abs −.760, vs R −.630. Total late norm≈dominated by orthogonal norm (orth fraction~.86–.90) in both conditions/arms.

## Honest exploratory conclusions (~n12 pairs/window)
1. **R null in ΔΔ is genuine scale/direction dissociation:** both coil and helix have heat−sham R~+.27 late; coil does not alter parallel projection/R relative helix. R tracks parallel coherence, not total amplitude.
2. **Coil late amplitude attenuation, though weak/uncertain (ΔΔ−.395, p=.561), is reflected more in orthogonal (−.314) than parallel (−.059) absolute components, but neither is significant and orth_fraction ΔΔ≈0** → no evidence of selective shape change; cannot claim coil selectively removes new-direction variance. Need larger n/independent validation.
3. **Time-resolved sign reversal is interesting but posthoc:** early/mid recovery coil actually shows *larger* heat−sham late_norm/orthogonal than helix (early ΔΔ+.607/.812; mid+.488/.612), while late(250–500ps) flips to −.395/−.314. This suggests delayed relaxation differences rather than uniform suppression; with wide SDs and n6 not established. If replicated, coil stiffening may accelerate/delay certain redistribution differently by window; a time-course phenomenon (GPT's suggestion) could be more informative than single late window.
4. **CA dissociation context (from previous analysis):** raw across trajectories CA_late correlates r=.54 with late_norm, but paired heat−sham changes correlate ≈−.03; CA own-mean/Torsion/entropy indicates CA includes drift/outlier noise; R/CA are distinct axes, not alternate confirmations.
5. All exploratory posthoc after primary completion; not preregistered; no new causal H2 claim. Next: independent time-resolved validation with physical torsions/CA decomposition and larger seeds; report provenance correction in report addendum.

## Next steps
- Add window-label correction to final report/addendum (numeric values unchanged).
- Analyze CA time course/decomposition (baseline noise floor, drift, own-mean, collective modes) with existing scripts; compare within-seed changes vs ENSEMBITS/torsion.
- If pursuing GPT's new program, use multi-axis profiles (amplitude parallel/orthogonal, R, CA own/global, torsion JS/TV) by SS class and time; trajectory-level hierarchical stats; no premature classification.
