# -*- coding: utf-8 -*-
"""Exploratory data mining of existing 1UBQ AMBER descriptors/torsion (user instruction; written plan EXPLORATORY_MINING_PLAN_2026-12-30.md). Not confirmatory.
Assembles master trajectory and paired heat-sham tables, heterogeneity/variance/ICC summaries, cross-readout correlations with BH FDR, and baseline predictor associations. Outputs under confirm/exploratory_mining/."""
import os, numpy as np, pandas as pd
from scipy import stats
HERE=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(HERE,"panel_results"); M=os.path.join(HERE,"mechanism_explore"); OUT=os.path.join(HERE,"exploratory_mining"); os.makedirs(OUT,exist_ok=True)
desc=[]
def add_desc(file,platform,cohort):
    d=pd.read_csv(os.path.join(P,file)); d["platform"]=platform; d["cohort"]=cohort; d["source_file"]=file; desc.append(d); return d
add_desc("confirm_A_local_results.csv","local","confirm_A"); add_desc("confirm_A_remote_results.csv","remote","confirm_A")
add_desc("local_staged_all4_results.csv","local","staged_n3"); add_desc("staged_timing_results.csv","remote","staged_n3")
r=add_desc("nontarget_results.csv","remote","staged_n3"); r["condition"]="nontarget_region"
rr=add_desc("remote_repl_results.csv","remote","allstage_n3"); rr["condition"]=rr["condition"].map({"coil":"allstage_coil","helix":"allstage_helix"})
cr=pd.read_csv(os.path.join(P,"causal_restraint_actual.csv")); cr["source_file"]="causal_restraint_actual.csv"
cr["platform"]=np.where(cr["condition"]=="helix_remote","remote","local"); cr["cohort"]=np.where(cr["condition"]=="helix_remote","allstage_helix_remote_exploratory","allstage_local"); cr["condition"]=cr["condition"].map({"coil":"allstage_coil","helix_local":"allstage_helix","helix_remote":"allstage_helix"}); desc.append(cr)
dd=add_desc("dose_results.csv","remote","dose")
D=pd.concat(desc,ignore_index=True); D=D[["cohort","platform","condition","arm","seed","init_norm_split","late_norm_split","late_norm_shared","retention_split","retention_shared","source_file"]]
D=D.drop_duplicates(subset=["cohort","platform","condition","seed","arm"]); D["seed"]=D["seed"].astype(int); D.to_csv(os.path.join(OUT,"master_descriptors.csv"),index=False)
print("MASTER descriptor rows",len(D)); print(D.groupby(["cohort","platform","condition"]).size().to_string())
# torsion maps
T=[]
def add_tor(file,mapfn):
    p=os.path.join(M,file)
    if not os.path.exists(p): return
    t=pd.read_csv(p); m=t["cohort"].map(mapfn); t=t[m.notna()].copy(); a=m.dropna(); t["raw_cohort"]=t["cohort"].copy(); t["platform"]=[v[0] for v in a]; t["cohort"]=[v[1] for v in a]; t["condition"]=[v[2] for v in a]; t["source_file"]=file; T.append(t)
add_tor("confirm_A_torsion_per_trajectory.csv",lambda c:{"local_coil":("local","confirm_A","recovery_coil"),"local_helix":("local","confirm_A","recovery_helix"),"remote_coil":("remote","confirm_A","recovery_coil"),"remote_helix":("remote","confirm_A","recovery_helix")}.get(c))
add_tor("local_staged_all4_torsion_per_trajectory.csv",lambda c:(("local","staged_n3",c) if c in ["recovery_coil","recovery_helix","perturb_coil","nontarget_region"] else None))
add_tor("staged_timing_torsion_per_trajectory.csv",lambda c:(("remote","staged_n3",c) if c in ["recovery_coil","recovery_helix","perturb_coil"] else None))
add_tor("nontarget_torsion_per_trajectory.csv",lambda c:(("remote","staged_n3","nontarget_region") if c in ["nontarget_region","region"] else None))
add_tor("remote_repl_torsion_per_trajectory.csv",lambda c:{"remote_coil":("remote","allstage_n3","allstage_coil"),"remote_helix":("remote","allstage_n3","allstage_helix")}.get(c))
add_tor("causal_torsion_per_trajectory.csv",lambda c:{"coil":("local","allstage_local","allstage_coil"),"helix_local":("local","allstage_local","allstage_helix"),"helix_remote":("remote","allstage_helix_remote_exploratory","allstage_helix")}.get(c))
add_tor("dose_torsion_per_trajectory.csv",lambda c:(("remote","dose",c) if c in ["k100","k600"] else None))
if T:
    T=pd.concat(T,ignore_index=True); T=T[["platform","cohort","condition","arm","seed","mean_shift","mean_JS","mean_basinTV","frac_basinTV_gt010","frac_shift_gt010","Rbase","Rlate","delta_R","entropy_base","entropy_late","delta_entropy","occ_alphaR_base","occ_PPII_base","source_file","raw_cohort"]].drop_duplicates(subset=["platform","cohort","condition","seed","arm"]); T["seed"]=T["seed"].astype(int); T.to_csv(os.path.join(OUT,"master_torsion.csv"),index=False); print("\nMASTER torsion rows",len(T)); print(T.groupby(["cohort","platform","condition"]).size().to_string()); master=D.merge(T.drop(columns=["raw_cohort"]),on=["cohort","platform","condition","seed","arm"],how="left"); print("merged descriptor+torsion",len(master),"matched torsion",master.mean_shift.notna().sum())
else: master=D.copy()
master.to_csv(os.path.join(OUT,"master_trajectory_with_torsion.csv"),index=False)
# paired heat-sham table
num=[c for c in ["init_norm_split","late_norm_split","late_norm_shared","retention_split","retention_shared","mean_shift","mean_JS","mean_basinTV","frac_basinTV_gt010","frac_shift_gt010","Rbase","Rlate","delta_R","entropy_base","entropy_late","delta_entropy","occ_alphaR_base","occ_PPII_base"] if c in master.columns]
idx=["cohort","platform","condition","seed"]
h=master[master.arm=="heat"].set_index(idx)[num].add_prefix("heat_")
s=master[master.arm=="sham"].set_index(idx)[num].add_prefix("sham_")
pair=h.join(s,how="outer").reset_index()
for c in num:
    if f"heat_{c}" in pair.columns and f"sham_{c}" in pair.columns:
        pair[f"diff_{c}"]=pair[f"heat_{c}"]-pair[f"sham_{c}"]
pair=pair.dropna(subset=["cohort"]); pair.to_csv(os.path.join(OUT,"master_paired_diffs.csv"),index=False); print("paired rows",len(pair),"complete late_norm pairs",pair.diff_late_norm_split.notna().sum())
# M1 heterogeneity tables
rows=[]
for (coh,plat,cond),g in pair.groupby(["cohort","platform","condition"]):
    for ep in ["late_norm_split","late_norm_shared","retention_split","mean_shift","mean_JS","mean_basinTV"]:
        if f"diff_{ep}" not in g: continue
        x=g[f"diff_{ep}"].dropna(); 
        if len(x)==0: continue
        rows.append(dict(cohort=coh,platform=plat,condition=cond,metric=ep,n=len(x),mean=float(x.mean()),sd=float(x.std(ddof=1)) if len(x)>1 else np.nan,median=float(x.median()),min=float(x.min()),max=float(x.max()),sem=float(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>1 else np.nan))
het=pd.DataFrame(rows); het.to_csv(os.path.join(OUT,"heterogeneity_group_summary.csv"),index=False)
print("\nM1 heterogeneity late_norm_split:"); print(het[het.metric=="late_norm_split"][["cohort","platform","condition","n","mean","sd","median","min","max"]].round(3).to_string(index=False))
# variance components/ICC for selected condition pools
def icc(x,groups):
    x=np.asarray(x,float); df=pd.DataFrame({"x":x,"g":groups}); agg=df.groupby("g").x.agg(["mean","count","var"]); N=len(df); G=len(agg)
    if G<2 or N<=G: return np.nan,np.nan,np.nan
    grand=df.x.mean(); ssb=float((agg["count"]*(agg["mean"]-grand)**2).sum()); ssw=float(sum(((z.x-z.x.mean())**2).sum() for _,z in df.groupby("g"))); msb=ssb/(G-1); msw=ssw/(N-G); n0=(N-(agg["count"]**2).sum()/N)/(G-1); var_b=max(0,(msb-msw)/n0); var_w=msw; iccval=var_b/(var_b+var_w) if (var_b+var_w)>0 else np.nan; return iccval,var_b,var_w
vr=[]
for label,mask in [("recovery_coil_all",(pair.condition=="recovery_coil")),("recovery_helix_all",(pair.condition=="recovery_helix")),("confirm_A_all",(pair.cohort=="confirm_A")),("all_paired_non_dose",~pair.cohort.isin(["dose"]))]:
    x=pair.loc[mask,"diff_late_norm_split"].dropna(); gr=pair.loc[x.index].apply(lambda r:f"{r.platform}|{r.cohort}|{r.condition}",axis=1)
    ic,vb,vw=icc(x.values,gr.values); vr.append(dict(pool=label,n_pairs=len(x),mean=float(x.mean()),sd=float(x.std(ddof=1)),groups=int(gr.nunique()),icc_cohort_condition=float(ic),between_var=float(vb),within_var=float(vw)))
vr=pd.DataFrame(vr); vr.to_csv(os.path.join(OUT,"variance_components_late_norm.csv"),index=False); print("\nM1 variance pools"); print(vr.round(4).to_string(index=False))
# M2 correlations paired diffs & trajectory levels
def corr_table(df,cols,label):
    out=[]
    for i,a in enumerate(cols):
        for b in cols[i+1:]:
            z=df[[a,b]].dropna();
            if len(z)<5 or z[a].std()==0 or z[b].std()==0: continue
            pear=stats.pearsonr(z[a],z[b]); spear=stats.spearmanr(z[a],z[b]); out.append(dict(level=label,x=a,y=b,n=len(z),pearson_r=float(pear.statistic),pearson_p=float(pear.pvalue),spearman_rho=float(spear.statistic),spearman_p=float(spear.pvalue)))
    r=pd.DataFrame(out)
    if len(r):
        m=len(r); order=np.argsort(r.pearson_p.values); q=np.empty(m); prev=1.0
        for rank,idx in enumerate(order[::-1]): prev=min(prev,r.pearson_p.values[idx]*m/(rank+1)); q[idx]=prev
        r["pearson_fdr_bh"]=q
    return r
dcols=["diff_late_norm_split","diff_late_norm_shared","diff_retention_split","diff_mean_shift","diff_mean_JS","diff_mean_basinTV","diff_delta_entropy","diff_Rbase","diff_Rlate","diff_occ_alphaR_base","diff_occ_PPII_base"]
c1=corr_table(pair,dcols,"paired_heat_minus_sham"); 
tcols=["late_norm_split","late_norm_shared","retention_split","mean_shift","mean_JS","mean_basinTV","Rbase","Rlate","delta_R","entropy_base","entropy_late","occ_alphaR_base","occ_PPII_base"]
c2=corr_table(master[tcols],tcols,"trajectory_all_arms"); c3=corr_table(master[master.arm=="heat"][tcols],tcols,"trajectory_heat_only"); c4=corr_table(master[(master.arm=="heat")&(master.cohort=="confirm_A")][tcols],tcols,"confirm_A_heat_only"); cor=pd.concat([c1,c2,c3,c4],ignore_index=True); cor.to_csv(os.path.join(OUT,"cross_readout_correlations.csv"),index=False); print("\nM2 top paired correlations (|r|>=.3, p<.05):"); print(c1[(c1.pearson_p<.05)&(c1.pearson_r.abs()>=.3)].sort_values("pearson_r",key=lambda s:s.abs(),ascending=False).round(3).to_string(index=False))
# M4 baseline predictors: sham/baseline features vs heat response/diff
basecols=["sham_init_norm_split","sham_late_norm_split","sham_retention_split","sham_Rbase","sham_Rlate","sham_entropy_base","sham_occ_alphaR_base","sham_occ_PPII_base","sham_mean_basinTV","sham_mean_shift"]
resp=["diff_late_norm_split","diff_mean_JS","diff_mean_basinTV","diff_retention_split"]
out=[]
for b in basecols:
    if b not in pair: continue
    for y in resp:
        if y not in pair: continue
        z=pair[[b,y]].dropna();
        if len(z)<8 or z[b].std()==0 or z[y].std()==0: continue
        pear=stats.pearsonr(z[b],z[y]); spear=stats.spearmanr(z[b],z[y]); out.append(dict(predictor=b,response=y,n=len(z),pearson_r=float(pear.statistic),pearson_p=float(pear.pvalue),spearman_rho=float(spear.statistic),spearman_p=float(spear.pvalue)))
bp=pd.DataFrame(out)
if len(bp):
    m=len(bp); order=np.argsort(bp.pearson_p.values); q=np.empty(m); prev=1.0
    for rank,idx in enumerate(order[::-1]): prev=min(prev,bp.pearson_p.values[idx]*m/(rank+1)); q[idx]=prev
    bp["pearson_fdr_bh"]=q
bp.to_csv(os.path.join(OUT,"baseline_predictors_exploratory.csv"),index=False); print("\nM4 baseline predictor correlations (p<.05, n>=8):"); print(bp[bp.pearson_p<.05].round(3).to_string(index=False) if len(bp) else "none")
print("\nOutputs written to",OUT)
