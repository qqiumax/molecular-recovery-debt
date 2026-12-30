# Coil-restraint causal arm complete n=3 pairs + same-platform unquenched local control (~19:35)

Data: `feasibility/out_causal_torsion/coil` heat/sham seeds1701–1703 all done (last sham1703 done19:21); scripts88/89/90/95 outputs. Local RTX3060 CUDA; same platform as standard local1UBQ controls `out_panel_local/1UBQ` seeds1101–1104 n4/arm (unquenched; standard protocol). Helix_local same-platform control started19:21:28; all6 due~21:25.

## Coil arm (heat/sham seeds1701–1703)
| arm | n | init | late_norm_split | R_split | CA RMSD late Å | torsion mean shift | JS | basinTV | target coil Rbase | target helix Rbase |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|heat|3|8.307±.295|**9.093±1.058**|**.316±.047**|**.732±.142**|**.0519±.0093**|**.0453±.0080**|**.0413±.0089**|.9944±.0003|.9856±.0009|
|sham|3|7.117±.724|**8.323±2.016**|**−.099±.064**|**.709±.176**|**.0399±.0029**|**.0326±.0026**|**.0366±.0029**|.9948±.0004|.9857±.0004|

Individual: heat late8.438/8.527/10.314; sham late7.376/6.956/**10.639(seed1703 high)**; heat R.267/.360/.321; sham R−.155/−.113/−.030; heat CA.684/.620/.892; sham.575/.643/.909; heat torsion shift.0444/.0489/.0623; sham.0380/.0386/.0432; JS heat.0387/.0430/.0543 vs sham.0296/.0339/.0343; TV heat.0316/.0490/.0434 vs sham.0334/.0376/.0389. Target coil baseline R .9942–.9952 all6; target helix R .9845–.9864; manipulation check passes.

Paired heat−sham seed differences:
| endpoint | 1701 | 1702 | 1703 | mean±SD |
|---|---:|---:|---:|---:|
|late_norm_split|+1.062|+1.572|−.324|**+.770±.957**|
|R_split|+.422|+.473|+.351|**+.415±.061**|
|CA RMSD Å|+.109|−.023|−.017|**+.023±.074**|
|torsion shift|+.0064|+.0103|+.0191|+.0119±.0065|
|torsion JS|+.0091|+.0091|+.0200|+.0127±.0063|
|basinTV|−.0018|+.0114|+.0045|+.0047±.0068|

## Same-platform unquenched standard local1UBQ vs coil
Standard local n4/arm: heat late11.372±.703/R.559±.068/init8.760; sham late8.810±.964/R.143±.094/init8.153; heat−sham late+2.562,R+.416. CA heat1.517±.564 vs sham.837±.130 diff+.680. Torsion heat shift.1248±.0223/JS.1022±.0098/TV.1158±.0191 vs sham.0972±.0154/.0727±.0087/.0817±.0106 → heat−sham excess .0276/.0295/.0341.
| endpoint | standard local heat−sham | coil heat−sham | difference (coil−std) | % change |
|---|---:|---:|---:|---:|
|late_norm_split|+2.562|+.770|−1.792|−70%|
|R_split|+.416|+.415|−.001|~0%|
|CA RMSD Å|+.680|+.023|−.657|−97%|
|torsion shift|+.0276|+.0119|−.0157|−57%|
|torsion JS|+.0295|+.0127|−.0168|−57%|
|basinTV|+.0341|+.0047|−.0294|−86%|

**Current interpretation:** vs same-platform unquenched local, coil restraint substantially reduces heat−sham excess in amplitude (late_norm/CA) and torsion redistribution (shift/JS/TV), while leaving directional retention R_split heat−sham difference intact (~.415 both). It also lowers absolute sham late8.81→8.32 and heat11.37→9.09, so part is a general amplitude damping; but the reduction is larger in heat (difference-in-differences −1.79 late, −.66Å CA, −.029 TV). n=3 coil; standard local n=4 independent; unquenched standard is different seed set/cohort, not same intervention control. Region-specific causality depends on helix_local same-platform: if helix_local also lowers heat−sham excess similarly, then effect is nonspecific global stiffening, not coil-specific; if helix_local preserves heat−sham excess while coil suppresses it, coil torsional plasticity causal contribution supported. Remote partial helix1701 heat−sham late+.750,R+.145,CA+.226,shift+.0108/JS+.0151/TV+.0309 (remote GPU; n1 pair; heat1702 late8.705 no sham) suggests helix may suppress torsion TV excess less than coil and CA excess more—need local data. Primary prereg endpoint remains ΔΔ late_norm coil−helix_local; report all.
