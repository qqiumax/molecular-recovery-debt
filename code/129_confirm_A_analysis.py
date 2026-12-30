# -*- coding: utf-8 -*-
"""Frozen primary/secondary analysis for user-directed Confirmation A (see CONFIRM_A_PROTOCOL.md).
Reads local/remote descriptor CSVs produced by script88 (confirm_A_local_results.csv / confirm_A_remote_results.csv) and optional confirm_A_torsion_per_trajectory.csv (script130). Computes seed-paired coil-minus-helix interaction on heat-sham differences: exact sign-flip enumeration for n<=24, bootstrap CI, per-platform sensitivity; writes CSV/TXT. No outcome-dependent analysis choices."""
import os, numpy as np, pandas as pd
from scipy import stats
HERE=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(HERE,"panel_results"); M=os.path.join(HERE,"mechanism_explore"); S=os.path.join(HERE,"stats_results"); os.makedirs(S,exist_ok=True)
local=pd.read_csv(os.path.join(P,"confirm_A_local_results.csv")); remote=pd.read_csv(os.path.join(P,"confirm_A_remote_results.csv")); local["platform"]="local"; remote["platform"]="remote"; d=pd.concat([local,remote],ignore_index=True)
print("descriptor rows",len(d),d.groupby(["platform","condition","arm"]).size().to_dict())
def signflip_exact(D):
    D=np.asarray(D,float); n=len(D); obs=D.mean(); total=1<<n; chunk=1<<20; cnt_ext=0; cnt_le=0; bits=np.arange(n,dtype=np.int64)
    for start in range(0,total,chunk):
        idx=np.arange(start,min(start+chunk,total),dtype=np.int64)[:,None]
        sg=(((idx>>bits)&1)*2-1).astype(np.int8)
        vals=(sg@D)/n
        cnt_ext+=int(np.count_nonzero(np.abs(vals)>=abs(obs)-1e-12)); cnt_le+=int(np.count_nonzero(vals<=obs+1e-12))
    return cnt_ext/total,cnt_le/total
def boot_ci(D,nb=20000,seed=20261230):
    rng=np.random.default_rng(seed); D=np.asarray(D,float); vals=np.array([rng.choice(D,len(D),replace=True).mean() for _ in range(nb)]); return float(np.percentile(vals,2.5)),float(np.percentile(vals,97.5))
def analyze(ep,dd,kind="descriptor"):
    out=[]
    # dd: long frame platform condition seed diff
    for subset in ["all","remote","local"]:
        x=dd if subset=="all" else dd[dd.platform==subset]
        piv=x.pivot_table(index="seed",columns="condition",values="diff")
        if not {"recovery_coil","recovery_helix"}.issubset(piv.columns): continue
        z=piv.dropna(subset=["recovery_coil","recovery_helix"]); D=(z["recovery_coil"]-z["recovery_helix"]).values; n=len(D)
        if n==0: continue
        mean=float(D.mean()); sd=float(D.std(ddof=1)) if n>1 else float("nan"); se=sd/np.sqrt(n) if n>1 else float("nan")
        p2,pdir=signflip_exact(D) if n<=24 else (float("nan"),float("nan"))
        lo,hi=boot_ci(D)
        tcrit=stats.t.ppf(.975,n-1) if n>1 else float("nan"); tlo=mean-tcrit*se; thi=mean+tcrit*se
        out.append(dict(endpoint=ep,kind=kind,subset=subset,n=n,coil_heat_minus_sham_mean=float(z["recovery_coil"].mean()),helix_heat_minus_sham_mean=float(z["recovery_helix"].mean()),delta_delta_coil_minus_helix=mean,sd_D=sd,sem_D=se,ci95_bootstrap_low=lo,ci95_bootstrap_high=hi,ci95_t_low=float(tlo),ci95_t_high=float(thi),standardized_d=mean/sd if sd>0 else float("nan"),exact_signflip_two_sided_p=p2,exact_signflip_observed_direction_p=pdir,median_D=float(np.median(D)),D_values=";".join(f"{v:.6f}" for v in D),seeds=";".join(str(s) for s in z.index)))
    return out
allrows=[]
for ep in ["late_norm_split","late_norm_shared","retention_split"]:
    # get heat and sham per platform/condition/seed
    x=d[d.endpoint_col(ep)] if False else None
    piv=d.pivot_table(index=["platform","condition","seed"],columns="arm",values=ep).reset_index(); piv["diff"]=piv["heat"]-piv["sham"]; allrows+=analyze(ep,piv[["platform","condition","seed","diff"]])
res=pd.DataFrame(allrows); res.to_csv(os.path.join(S,"confirm_A_primary_results.csv"),index=False)
print("\nDESCRIPTOR RESULTS"); print(res[res.endpoint.isin(["late_norm_split","late_norm_shared","retention_split"])][["endpoint","subset","n","coil_heat_minus_sham_mean","helix_heat_minus_sham_mean","delta_delta_coil_minus_helix","sd_D","ci95_bootstrap_low","ci95_bootstrap_high","exact_signflip_two_sided_p","exact_signflip_observed_direction_p","standardized_d"]].round(4).to_string(index=False))
# torsion secondary
pt=os.path.join(M,"confirm_A_torsion_per_trajectory.csv")
if os.path.exists(pt):
    t=pd.read_csv(pt); mp={"local_coil":("local","recovery_coil"),"local_helix":("local","recovery_helix"),"remote_coil":("remote","recovery_coil"),"remote_helix":("remote","recovery_helix")}; t["platform"]=t["cohort"].map(lambda c:mp[c][0]); t["condition"]=t["cohort"].map(lambda c:mp[c][1]); trows=[]
    for met in ["mean_shift","mean_JS","mean_basinTV"]:
        piv=t.pivot_table(index=["platform","condition","seed"],columns="arm",values=met).reset_index(); piv["diff"]=piv["heat"]-piv["sham"]; trows+=analyze(met,piv[["platform","condition","seed","diff"]],"torsion")
    tr=pd.DataFrame(trows); tr.to_csv(os.path.join(S,"confirm_A_secondary_torsion.csv"),index=False); print("\nTORSION RESULTS"); print(tr[["endpoint","subset","n","coil_heat_minus_sham_mean","helix_heat_minus_sham_mean","delta_delta_coil_minus_helix","sd_D","ci95_bootstrap_low","ci95_bootstrap_high","exact_signflip_two_sided_p","standardized_d"]].round(4).to_string(index=False))
else:
    print("torsion file not found yet:",pt)
    tr=pd.DataFrame()
# arm means table
arm=d.groupby(["platform","condition","arm"])[["late_norm_split","late_norm_shared","retention_split"]].agg(["mean","std","count"]).round(4); arm.to_csv(os.path.join(S,"confirm_A_arm_means.csv")); print("\nARM MEANS"); print(arm.round(3).to_string())
# report text
lines=["CONFIRMATION A FROZEN ANALYSIS REPORT (script129)","generated by running on available complete trajectories; n per protocol =24 paired seeds total (remote18, local6)","",
"PRIMARY late_norm_split: mean seed-paired interaction D_s = [coil heat-sham] - [helix heat-sham]; predicted<0; two-sided alpha.05"]; lines+=res.round(4).to_csv(index=False).splitlines(); 
if len(tr): lines+=["","SECONDARY TORSION"]+tr.round(4).to_csv(index=False).splitlines()
open(os.path.join(S,"confirm_A_analysis_report.txt"),"w",encoding="utf8").write("\n".join(lines))
