# -*- coding: utf-8 -*-
"""Preregistered primary causal analysis: same-platform local coil vs helix_local heat−sham differences and difference-in-differences for 1UBQ seeds1701–1703; exact randomization p (all C(6,3) assignments), plus absolute means and ratios for nonspecific-dampening check."""
import os,itertools,numpy as np,pandas as pd
from scipy.stats import pearsonr
HERE=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(HERE,"panel_results"); M=os.path.join(HERE,"mechanism_explore"); S=os.path.join(HERE,"stats_results")
d=pd.read_csv(os.path.join(P,"causal_restraint_actual.csv")); d=d[d.condition.isin(["coil","helix_local"])]; t=pd.read_csv(os.path.join(M,"causal_torsion_per_trajectory.csv")); t=t[t.cohort.isin(["coil","helix_local"])]; pm=pd.read_csv(os.path.join(S,"causal_restraint_physical_metrics.csv")); pm=pm[pm.cohort.isin(["coil","helix_local"])]
df=d.merge(t[["cohort","arm","seed","mean_shift","mean_JS","mean_basinTV","Rbase","Rlate","delta_R","delta_entropy"]],left_on=["condition","arm","seed"],right_on=["cohort","arm","seed"],how="inner").merge(pm[["cohort","arm","seed","ca_rmsd_late_mean_A","ca_rmsd_late_own_A"]],on=["cohort","arm","seed"],how="inner"); print("merged",len(df),"cohorts",df.groupby(["condition","arm"]).size().to_dict())
if "helix_local" not in set(df.condition) or df[(df.condition=="helix_local")].arm.nunique()<2:
 print("helix_local data incomplete; available rows:"); print(df[["condition","arm","seed","late_norm_split"]].to_string(index=False)); raise SystemExit
endpoints=["late_norm_split","retention_split","ca_rmsd_late_mean_A","mean_shift","mean_JS","mean_basinTV","late_norm_shared"]
rows=[]; pair_rows=[]
for ep in endpoints:
 # paired heat-sham differences per seed/condition
 diffs={}
 for cond in ["coil","helix_local"]:
  for seed in sorted(df[(df.condition==cond)&(df.arm=="heat")].seed.unique()):
   try:
    h=df[(df.condition==cond)&(df.arm=="heat")&(df.seed==seed)][ep].iloc[0]; sh=df[(df.condition==cond)&(df.arm=="sham")&(df.seed==seed)][ep].iloc[0]; diffs[(cond,seed)]=float(h-sh); pair_rows.append(dict(endpoint=ep,condition=cond,seed=int(seed),heat=h,sham=sh,heat_minus_sham=h-sh))
   except Exception: pass
 coil=np.array([v for (c,s),v in diffs.items() if c=="coil"]); hel=np.array([v for (c,s),v in diffs.items() if c=="helix_local"])
 if len(coil)==0 or len(hel)==0: continue
 dd=float(coil.mean()-hel.mean()); pool=np.r_[coil,hel]; n=len(coil); nitems_total=C(0,0) if False else len(list(itertools.combinations(range(len(pool)),n))); vals=[]
 for comb in itertools.combinations(range(len(pool)),n):
  m=np.zeros(len(pool),bool); m[list(comb)]=True; vals.append(pool[m].mean()-pool[~m].mean())
 vals=np.array(vals); p_two=float(np.mean(np.abs(vals)>=abs(dd)-1e-12)); p_pred=float(np.mean(vals<=dd+1e-12)) # one-sided in observed direction (for H1 prediction dd<0, p_pred is prob of <=observed under randomization)
 absmeans={f"{cond}_{arm}":float(df[(df.condition==cond)&(df.arm==arm)][ep].mean()) for cond in ["coil","helix_local"] for arm in ["heat","sham"]}
 rows.append(dict(endpoint=ep,n_coil_pairs=len(coil),n_helix_pairs=len(hel),coil_heat_minus_sham=float(coil.mean()),coil_sd=float(coil.std(ddof=1)) if len(coil)>1 else np.nan,helix_heat_minus_sham=float(hel.mean()),helix_sd=float(hel.std(ddof=1)) if len(hel)>1 else np.nan,delta_delta=dd,exact_randomization_p_two_sided=p_two,exact_randomization_p_observed_direction=p_pred,n_assignments=len(vals),**absmeans,ratio_coil_heat_over_sham=absmeans['coil_heat']/absmeans['coil_sham'] if absmeans['coil_sham']!=0 else np.nan,ratio_helix_heat_over_sham=absmeans['helix_local_heat']/absmeans['helix_local_sham'] if absmeans['helix_local_sham']!=0 else np.nan))
r=pd.DataFrame(rows); r.to_csv(os.path.join(S,"causal_final_prereg_analysis.csv"),index=False); pd.DataFrame(pair_rows).to_csv(os.path.join(S,"causal_final_paired_differences.csv"),index=False); print(r[["endpoint","n_coil_pairs","n_helix_pairs","coil_heat_minus_sham","helix_heat_minus_sham","delta_delta","exact_randomization_p_two_sided","ratio_coil_heat_over_sham","ratio_helix_heat_over_sham"]].round(4).to_string(index=False)); print("\nabsolute means"); print(r[["endpoint","coil_heat","coil_sham","helix_local_heat","helix_local_sham"]].round(4).to_string(index=False))
# manipulation check
mc=pd.read_csv(os.path.join(M,"causal_manipulation_check_R.csv")); mc=mc[mc.condition.isin(["coil","helix_local"])]; print("\nmanipulation check"); print(mc.groupby(["condition","arm"])[["target_coil_Rbase","target_helix_Rbase","target_coil_Rlate","target_helix_Rlate"]].agg(["mean","std"]).round(4).to_string())
