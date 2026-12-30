# Exploratory time-resolved regional torsional response in existing 1UBQ and 4AKE validation trajectories (~02:15, 2026-12-30)

No new MD; script112 (CPU) analyzes existing standard local1UBQ heat/pressure/sham n=4/arm (seeds1101–1104) and4AKE final validation heat/pressure/sham n=8/arm (seeds601–608); trajectories425 frames×2ps; baseline frames0:100 (0–200ps); recovery windows early0–100ps (175:225), mid100–250ps (225:300), late250–500ps (300:425). Per residue per window vs baseline: circular mean shift, basin occupancy TV (5 Ramachandran basins), mean JS phi/psi (base2 squared, average). DSSP class map from existing baseline tables; residues2..n−1 only as in script89. Output `mechanism_explore/time_resolved_regional_torsion.csv`. **Exploratory posthoc; paired seed means only, no formal CIs/p-values yet; n4/1UBQ, n8/4AKE; not causal/classification claim.**

## Paired heat−sham means by recovery window and DSSP class
| protein | window | class | TV Δ | JS Δ | circular shift Δ | dominance D=class−helix (TV) |
|---|---|---|---:|---:|---:|---:|
|1UBQ|early0–100ps|coil|+.0616|+.0556|+.0664|+.0447|
|1UBQ|early|strand|+.0565|+.0618|+.0554|+.0396|
|1UBQ|early|helix|+.0169|+.0192|+.0207|—|
|1UBQ|mid100–250ps|coil|+.0489|+.0426|+.0469|+.0505|
|1UBQ|mid|strand|+.0498|+.0592|+.0584|+.0514|
|1UBQ|mid|helix|−.0016|+.0039|+.0072|—|
|1UBQ|late250–500ps|coil|+.0243|+.0182|+.0214|+.0171|
|1UBQ|late|strand|**+.0630**|**+.0610**|+.0486|**+.0557**|
|1UBQ|late|helix|+.0073|+.0017|+.0050|—|
|4AKE|early0–100ps|coil|+.0211|+.0278|+.0283|+.0164|
|4AKE|early|strand|**+.0381**|+.0459|+.0464|**+.0334**|
|4AKE|early|helix|+.0047|+.0188|+.0157|—|
|4AKE|mid100–250ps|coil|+.0178|+.0284|+.0267|+.0108|
|4AKE|mid|strand|**+.0399**|+.0434|+.0434|**+.0329**|
|4AKE|mid|helix|+.0070|+.0214|+.0188|—|
|4AKE|late250–500ps|coil|+.0124|+.0209|+.0198|+.0071|
|4AKE|late|strand|**+.0415**|+.0455|+.0449|**+.0362**|
|4AKE|late|helix|+.0053|+.0167|+.0137|—|

Arm means for context (TV, late): 1UBQ heat coil.1291/strand.1376/helix.0299; sham.1048/.0747/.0226; pressure coil.0973/strand.1111/helix.0295. 4AKE heat coil.0871/strand.1245/helix.0152; sham.0747/.0830/.0099; pressure.0699/.0917/.0066. Heat absolute changes largest in coil/strand in both proteins; helix lower but nonzero; heat−sham controls baseline drift.

## Patterns (hypothesis-generating)
1. **β-strand heat−sham torsional response is largest and persistent** in both proteins, especially late: 1UBQ strand TV+.0630 vs coil+.0243/helix+.0073; 4AKE strand+.0415 vs coil+.0124/helix+.0053. This matches earlier4AKE torsion localization (TV .1071 strand>.0854 coil>.0251 helix) but now with heat−sham paired/time-resolved and in1UBQ too.
2. **Coil response is early and decays strongly in1UBQ**: coil TV heat−sham+.0616 early→+.0489 mid→+.0243 late (parallel strand stays+.0565→+.0498→+.0630); dominance switches from coil≈strand early to strand≫coil late in1UBQ.
3. **4AKE is strand-dominant at all recovery windows** (early strand+.0381>coil+.0211; late+.0415>+.0124); coil decays from+.0211→+.0124; helix always small(+.005~+.007 TV).
4. Both proteins show helix lower amplitude but not inert (helix JS/shift heat−sham positive, 4AKE JS+.0188~+.0214~+.0167); earlier4AKE validation reported small significant helix shift/JS heat>sham. **Buffered, not absent.**
5. This is exactly the kind of protein-/SS-/time-dependent regime GPT suggested: shared ordering strand>coil>helix late, but early-time dominance differs (1UBQ coil early>strand;4AKE strand>coil throughout) and relaxation timescales differ. Could be central descriptive result for `protein-dependent secondary-structure thermal-response regimes`, but must be validated to avoid overfitting small n/two proteins; need formal trajectory-level permutation/CI, multiple-testing control, pressure/sham comparisons, additional proteins; no “helix-dominant vs coil-dominant class” claims yet.
6. Does not require new GPU; can extend to additional existing trajectories/proteins and to ENSEMBITS regional readouts/time windows. This is the most promising positive scientific direction currently.

## Next
- Add paired permutation/bootstrap CIs at trajectory level (n4/8; exact permutations feasible) and multiple testing correction (SS×window×metric); compare pressure vs sham (mechanical control) and heat−pressure; check whether heat−sham strand dominance survives trajectory-level hierarchical modeling.
- Analyze existing 1UBQ/4AKE ENSEMBITS per-residue regional/time responses similarly (heavy but CPU possible) and contact/Hbond regional times; connect to GPTStageC continuous dominance D_p.
- Do not launch new protein panel until budget/user approves; existing data first.
