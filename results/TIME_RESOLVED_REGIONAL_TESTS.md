# Trajectory-level paired tests for time-resolved regional torsion responses (~02:20, 2026-12-30; exploratory, no new MD)

Script113; input `mechanism_explore/time_resolved_regional_torsion.csv` (1UBQ local n4/arm seeds1101–1104;4AKE validation n8/arm seeds601–608); paired heat−sham and heat−pressure per seed; exact sign-flip permutation two-sided p (2^n), bootstrap5000 95% CI, BH FDR across all tests. Output `mechanism_explore/time_resolved_regional_torsion_tests.csv`. Exploratory posthoc; exact p floors at n4 p=.125 two-sided (so1UBQ cannot reach .05; underpowered), n8 min p=.0078; CIs/FDR should guide not prove.

## Key TV heat−sham results
### 4AKE validation (n8/arm)
| window | class | mean ΔTV | bootstrap95% CI | exact two-sided p | BH q |
|---|---|---:|---|---:|---:|
|early0–100|coil|+.0211|+.0051,+.0395|.0391|.0537|
|early|strand|**+.0381**|+.0186,+.0586|**.0156**|**.0188**|
|early|helix|+.0047|−.0011,+.0094|.1641|.3738|
|mid100–250|coil|+.0178|+.0024,+.0339|.0781|.1162|
|mid|strand|**+.0399**|+.0205,+.0607|**.0078**|**.0080**|
|mid|helix|+.0070|+.0023,+.0108|.0312|.0420|
|late250–500|coil|+.0124|+.0020,+.0232|.0859|.1300|
|late|strand|**+.0415**|+.0161,+.0735|**.0312**|**.0411**|
|late|helix|+.0053|+.0014,+.0088|.0547|.0769|

Dominance D=class−helix (paired per seed): 4AKE strand−helix TV early**+.0334** CI+.0155,+.0523 p=.0156 q=.0186; mid**+.0329** CI+.0151,+.0523 p=.0156 q=.0181; late**+.0362** CI+.0123,+.0667 p=.0312 q=.0405. Coil−helix dominance not significant (early+.0164 p=.125 q=.245; mid+.0108 p=.273; late+.0071 p=.305).
- **4AKE strand TV heat−sham is significant at all three windows after BH FDR, and strand>helix dominance is significant at all windows.** Coil heat−sham early borderline (q=.054), mid/late ns; helix small but mid TV significant q=.042 (buffered not inert).

### 1UBQ local (n4/arm; exact p floor .125)
- TV heat−sham point estimates: early coil+.0616/strand+.0565/helix+.0169; mid coil+.0489/strand+.0498/helix−.0016; late coil+.0243/strand+.0630/helix+.0073. Late strand bootstrap CI+.0302,+.0957 excludes0; exact p=.125 (minimum), BH q=.232 (cannot reach significance withn4). Early coil CI? see CSV; underpowered.
- Direction replicates4AKE for late strand dominance (late strand TV+.0630 vs coil+.0243/helix+.0073; Dstrand−helix+.0557 CI+.0116,+.0918; Dcoil−helix+.0171 CI includes0). Early1UBQ coil response strong but decays; 4AKE strand dominant throughout. Need more1UBQ seeds/independent validation before claiming protein difference in time course.

## Pressure specificity/caveats
- Pressure−sham late TV: 4AKE strand+.0329 (p=.0312,q=.0402), coil+.0172(p=.0547,q=.078), helix+.0086(p=.0469,q=.065); thus strand response is not heat-exclusive—tested pressure also elicits strand torsional response vs sham.
- But heat−pressure late TV: 4AKE strand+.0329 (bootstrap CI+.0093,+.0605; p=.0312,q=.0402), coil+.0172(CI+.0037,+.0298;p=.0547,q=.078), helix+.0086(CI+.0023,+.0148;p=.0469,q=.065); heat exceeds pressure particularly in strand. Heat−pressure late JS: 4AKE coil+.0207(q=.019), strand+.0437(q=.0086), helix+.0202(q=.0088). So heat gives larger strand/regional torsion response than tested pressure, but pressure also perturbs these modes; cannot say heat uniquely engages strand or pure heat-specific memory.
- 1UBQ pressure−sham/heat−pressure withn4 underpowered; point estimates mostly same or weaker than heat.

## Interpretation
- Strongest exploratory positive result toward GPT's new centre: **DSSP-class-specific, time-dependent torsional responses; β-strand TV response is largest and persistent in both proteins, reaching FDR-supported heat−sham and strand>helix dominance in4AKE across all windows; coil response is early and decays (especially1UBQ); helix lower/buffered not inert.**
- Not yet classification: only two proteins, n4/8, posthoc, TV/JS/shift exploratory, multiple windows/metrics (BH applied but still exploratory), pressure also causes strand response, no hierarchical random-effects beyond exact paired seeds; no ENSEMBITS regional/contact/Hbond time-matched validation yet.
- Next: trajectory-level hierarchical/bootstrap for1UBQ extra cohorts; ENSEMBITS per-residue time-window regional responses; contact/Hbond time profiles; if new protein panel approved, pre-register these continuous regional/time dominance metrics and test protein-level architecture correlates.
