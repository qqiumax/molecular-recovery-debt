# Regional response normalization sensitivity (~02:35, 2026-12-30; exploratory)
Script115; output `mechanism_explore/regional_normalization_sensitivity.csv`. 4AKE validation n8/arm;1UBQ local n4/arm; late250–500ps torsion TV/JS vs regional ENSEMBITS late_norm. Raw Δ, relative Δ/sham, standardized d=(heat−sham)/pooled SD; exact sign-flip p and bootstrap CI in CSV.

## Ordinal ordering by metric (descending)
| readout | protein | raw Δ | relative Δ/sham | Cohen's d |
|---|---|---|---|---|
|torsion TV|4AKE|strand>coil>helix|helix>strand>coil|strand>coil>helix|
|torsion TV|1UBQ|strand>coil>helix|strand>helix>coil|strand>coil>helix|
|torsion JS|4AKE|strand>coil>helix|strand>helix>coil|helix>coil>strand|
|torsion JS|1UBQ|strand>coil>helix|strand>coil>helix|strand>coil>helix|
|ENSEMBITS late_norm|4AKE|strand>helix>coil|strand>helix>coil|helix>strand>coil|
|ENSEMBITS late_norm|1UBQ|coil>strand>helix|coil>strand>helix|coil>strand>helix|

Examples: 4AKE torsion TV raw Δ coil+.0124/strand+.0415/helix+.0053, relative21%/58%/65%, d.88/1.29/.85; 4AKE ENSEMBITS raw+1.673/+2.222/+2.079, relative21%/33%/26%, d1.45/1.51/1.64; 1UBQ torsion TV relative25%/101%/74%; ENSEMBITS relative37%/29%/6%.
## Conclusion
- **Region ranking depends on readout AND normalization.** Torsion TV/JS raw and most d rank strand highest; ENSEMBITS raw/relative ranks coil highest in1UBQ and strand highest in4AKE but never clearly separates from helix; relative normalization makes4AKE helix TV highest; JS d ranks helix highest in4AKE.
- Therefore cannot claim one universal "strand-dominant" structural law yet. Region differences exist, but robust claims must specify prespecified primary metric/scale and report raw + relative + standardized sensitivity across readout/perturbation; hierarchical modeling/independent proteins needed. This is a crucial methodological result for the pivoted programme.
- No new MD; exploratory posthoc; n4/n8.
