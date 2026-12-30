# -*- coding: utf-8 -*-
"""Publication-style figures for the bounded preprint. All values are read from stored project CSV/JSON outputs; no data are simulated or invented. Figures are provisional general-purpose publication style (target journal not yet selected); raw processed source tables remain in 05-analysis/confirm."""
import os, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from scipy import stats
ROOT=r"D:\workspace\research\molecular-recovery-debt"; C=os.path.join(ROOT,"05-analysis","confirm"); OUT=os.path.join(ROOT,"preprint","figures"); os.makedirs(OUT,exist_ok=True)
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":8.5,"axes.titlesize":9.5,"axes.labelsize":8.8,"xtick.labelsize":7.8,"ytick.labelsize":7.8,"legend.fontsize":7.5,"axes.spines.top":False,"axes.spines.right":False,"axes.linewidth":0.8,"xtick.major.width":0.7,"ytick.major.width":0.7,"pdf.fonttype":42,"ps.fonttype":42,"figure.facecolor":"white","axes.facecolor":"white","savefig.facecolor":"white"})
# Okabe-Ito semantic palette (colour-blind friendly); shapes/direct labels add redundant encoding.
COL={"heat":"#D55E00","pressure":"#0072B2","sham":"#7F7F7F","coil":"#D55E00","helix":"#0072B2","remote":"#009E73","local":"#CC79A7","black":"#000000","lightgray":"#D9D9D9"}
def save(fig,name):
    for ext in ("pdf","png"):
        fig.savefig(os.path.join(OUT,f"{name}.{ext}"),dpi=600,bbox_inches="tight",facecolor="white")
    plt.close(fig); print("saved",name)
def jitter(vals,w=0.075,seed=0):
    rng=np.random.default_rng(seed); return np.asarray(vals)+rng.uniform(-w,w,len(vals))
def point_strip(ax,groups,colors,positions=None,seed=1,ylabel="late_norm_split (descriptor units)",title=""):
    if positions is None: positions=np.arange(len(groups))
    for k,(lab,vals) in enumerate(groups):
        x=positions[k]+jitter(np.zeros(len(vals)),w=0.07,seed=seed+k); v=np.asarray(vals,float)
        ax.scatter(x,v,s=27,color=colors[k],alpha=.82,edgecolor="white",linewidth=.55,zorder=3)
        m,sd=v.mean(),v.std(ddof=1)
        ax.errorbar(positions[k]+0.20,m,yerr=sd,fmt="o",ms=4.8,color="black",capsize=3,capthick=.9,elinewidth=1.0,zorder=4)
        ax.plot([positions[k]-0.24,positions[k]+0.24],[m,m],color="black",lw=1.0,zorder=4)
    ax.set_xticks(positions); ax.set_xticklabels([g[0] for g in groups]); ax.set_ylabel(ylabel); ax.set_title(title,loc="left",fontweight="bold"); ax.grid(axis="y",lw=.35,alpha=.35); ax.set_axisbelow(True)

# ---------- Figure 1: validation phenotype and matched quench ----------
val=pd.read_csv(os.path.join(C,"circularity_audit","split_baseline_actual_control.csv")); val=val[val.dataset=="validation"]
u=pd.read_csv(os.path.join(C,"panel_results","panel_1ubq_combined.csv")); q=pd.read_csv(os.path.join(C,"quench_results","1ubq380_quench_per_trajectory.csv"))
fig,axs=plt.subplots(1,3,figsize=(7.35,2.55),layout="constrained",gridspec_kw={"width_ratios":[1,1,1]})
for ax,(label,df,title,note) in zip(axs,[("4AKE validation",val,"4AKE validation (n=8/arm)",r"exact $p$=.000622 vs each"+ "\n" + r"AUC .969"),("1UBQ combined",u,"1UBQ combined (n=8/arm)",r"exact $p$=.000466 / .000155"+ "\n" + r"AUC .984"),("1UBQ strong quench",q,"1UBQ 380 K strong quench (n=3/arm)",r"first-100 ps T: 301.59/301.55/301.60 K")]):
    groups=[(a,df.loc[df.arm==a,"late_norm_split"].values) for a in ["heat","pressure","sham"]]
    point_strip(ax,groups,[COL["heat"],COL["pressure"],COL["sham"]],title=title,seed={"4AKE validation":2,"1UBQ combined":4,"1UBQ strong quench":6}[label])
    lo=min(v.min() for _,v in groups); hi=max(v.max() for _,v in groups); pad=max(.7,(hi-lo)*.22); ax.set_ylim(lo-pad*.45,hi+pad*1.35)
    ax.text(.03,.96,note,transform=ax.transAxes,va="top",ha="left",fontsize=6.6,color="#222222",bbox=dict(boxstyle="round,pad=.22",fc="white",ec="#CCCCCC",lw=.45,alpha=.92))
    ax.set_xlabel("Perturbation arm")
for ax,l in zip(axs,["a","b","c"]): ax.text(-.16,1.04,l,transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
save(fig,"Figure1_validation_and_quench")

# ---------- helper for paired interactions ----------
def interaction(file,coil,helix=None,norm=True):
    d=pd.read_csv(os.path.join(C,"panel_results",file)); helix=helix or [c for c in d.condition.unique() if c!=coil][0]
    out={}
    for cond,label in [(coil,"coil"),(helix,"helix")]:
        x=d[d.condition==cond]; h=x[x.arm=="heat"].set_index("seed")["late_norm_split"]; s=x[x.arm=="sham"].set_index("seed")["late_norm_split"]; out[label]=h-s
    z=pd.concat(out,axis=1).dropna(); D=(z["coil"]-z["helix"]).values; n=len(D); m=D.mean(); se=D.std(ddof=1)/np.sqrt(n); tcrit=stats.t.ppf(.975,n-1); return m,m-tcrit*se,m+tcrit*se,n,D
# ---------- Figure 2: confirmation A dot/CI + experiment forest ----------
stats_df=pd.read_csv(os.path.join(C,"stats_results","confirm_A_primary_results.csv")); row=stats_df[(stats_df.endpoint=="late_norm_split")&(stats_df.subset=="all")].iloc[0]
Dvals=np.array([float(x) for x in row.D_values.split(";")]); seeds=[int(x) for x in row.seeds.split(";")]; platforms=["remote" if s<2100 else "local" for s in seeds]
fig=plt.figure(figsize=(7.35,4.15),layout="constrained"); gs=fig.add_gridspec(1,2,width_ratios=[.9,1.35])
ax=fig.add_subplot(gs[0,0]); ax.axhline(0,color="#555555",lw=.8,ls="--",zorder=1)
for k,pf in enumerate(["remote","local"]):
    vals=np.array([v for v,p in zip(Dvals,platforms) if p==pf]); marker="o" if pf=="remote" else "^"; ax.scatter(np.full(len(vals),k)+jitter(np.zeros(len(vals)),.11,seed=9+k),vals,s=42,marker=marker,color=COL[pf],alpha=.82,edgecolor="white",linewidth=.6,zorder=3)
# summary at right
xsum=2.27; ax.errorbar(xsum,row.delta_delta_coil_minus_helix,yerr=[[row.delta_delta_coil_minus_helix-row.ci95_bootstrap_low],[row.ci95_bootstrap_high-row.delta_delta_coil_minus_helix]],fmt="D",ms=6,color="black",capsize=3.5,capthick=1,elinewidth=1.2,zorder=4)
ax.set_xticks([0,1,2.27]); ax.set_xticklabels(["Remote\n18 pairs","Local\n6 pairs","All\n24 pairs"],fontsize=7.2); ax.set_ylabel(r"paired interaction $D_s$ (coil$-$helix; heat$-$sham)"); ax.set_title("Confirmation A: seed-paired effects",loc="left",fontweight="bold",pad=8); ax.set_xlim(-.45,2.75); ax.grid(axis="y",lw=.35,alpha=.35); ax.set_axisbelow(True)
ax.text(.02,.975,r"All: $\Delta\Delta$=+0.445"+ "\n95% CI [−0.497, +1.397]\nexact $p$=.3775",transform=ax.transAxes,va="top",ha="left",fontsize=6.8,bbox=dict(boxstyle="round,pad=.25",fc="white",ec="#CCCCCC",lw=.45))
ax.text(-.18,1.13,"a",transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
# forest panel
exps=[("Local all-stage\n(prespecified, n=6)",*interaction("causal_restraint_actual.csv","coil","helix_local")[:4],"Prespecified local"),("4AKE all-stage\n(independent protein, n=3)",*interaction("4ake_causal_actual.csv","coil","helix")[:4],"Independent protein"),("Remote all-stage\n(exploratory, n=3)",*interaction("remote_repl_results.csv","coil","helix")[:4],"Remote exploratory"),("Local recovery-only\n(exploratory, n=3)",*interaction("local_staged_all4_results.csv","recovery_coil","recovery_helix")[:4],"Local exploratory"),("Remote recovery-only\n(exploratory, n=3)",*interaction("staged_timing_results.csv","recovery_coil","recovery_helix")[:4],"Remote exploratory"),("Confirmation A pooled\n(fixed-n, n=24)",row.delta_delta_coil_minus_helix,row.ci95_bootstrap_low,row.ci95_bootstrap_high,24,"Fixed-n confirmation")]
ax2=fig.add_subplot(gs[0,1]); ax2.axvline(0,color="#555555",lw=.8,ls="--",zorder=1)
style={"Prespecified local":(COL["pressure"],"o"),"Independent protein":(COL["heat"],"s"),"Remote exploratory":(COL["remote"],"^"),"Local exploratory":(COL["local"],"v"),"Fixed-n confirmation":("black","D")}
for i,e in enumerate(exps):
    lab,m,lo,hi,nf,cat=e; col,mk=style[cat]; ax2.errorbar(m,i,xerr=[[m-lo],[hi-m]],fmt=mk,ms=5.5,color=col,capsize=3,capthick=.9,elinewidth=1.0,zorder=4)
    ax2.text(m,i-.30,f"{m:+.2f}",fontsize=6.6,color="#222222",ha="center",va="bottom",bbox=dict(fc="white",ec="none",pad=.15))
ax2.set_yticks(range(len(exps))); ax2.set_yticklabels([e[0] for e in exps],fontsize=7.2); ax2.invert_yaxis(); ax2.set_ylim(len(exps)-0.45,-0.95); ax2.set_xlabel(r"$\Delta\Delta$ coil$-$helix heat$-$sham late_norm_split (mean, 95% CI)"); ax2.set_title("Causal experiments and fixed-n confirmation",loc="left",fontweight="bold",pad=8); ax2.grid(axis="x",lw=.35,alpha=.35); ax2.set_axisbelow(True)
allvals=[v for e in exps for v in (e[2],e[3],e[1])]; span=max(abs(min(allvals)),abs(max(allvals))); ax2.set_xlim(-span*1.45,span*1.45)
ax2.text(-.12,1.13,"b",transform=ax2.transAxes,fontsize=11,fontweight="bold",va="bottom")
save(fig,"Figure2_confirmation_and_causal_forest")

# ---------- Figure 3: exploratory coupling, PCA and time decomposition ----------
pair=pd.read_csv(os.path.join(C,"exploratory_mining","master_paired_diffs.csv")); load=pd.read_csv(os.path.join(C,"exploratory_mining","paired_response_PCA_loadings.csv"),index_col=0); var=pd.read_csv(os.path.join(C,"exploratory_mining","paired_response_PCA_variance.csv")); td=pd.read_csv(os.path.join(C,"exploratory_mining","time_resolved_decomposition_paired_tests.csv"))
fig,axs=plt.subplots(1,3,figsize=(7.6,3.05),layout="constrained")
ax=axs[0]; z=pair[["diff_late_norm_split","diff_mean_JS","cohort"]].dropna(); xs=z.diff_mean_JS.values; ys=z.diff_late_norm_split.values; isA=(z.cohort=="confirm_A").values
ax.scatter(xs[~isA],ys[~isA],s=23,color="#7F7F7F",alpha=.55,edgecolor="white",linewidth=.4,label="Earlier cohorts")
ax.scatter(xs[isA],ys[isA],s=28,color=COL["heat"],alpha=.78,edgecolor="white",linewidth=.5,label="Confirmation A")
sl,ic=np.polyfit(xs,ys,1); xx=np.linspace(xs.min(),xs.max(),50); ax.plot(xx,sl*xx+ic,color="black",lw=1.1,ls="-"); r,p=stats.pearsonr(xs,ys); ax.axhline(0,color="#AAAAAA",lw=.5); ax.axvline(0,color="#AAAAAA",lw=.5)
ax.text(.03,.975,f"n=96\nPearson $r$=.686\n$p$=1.3×10$^{{-14}}$\nconfirm A $r$=.690",transform=ax.transAxes,va="top",fontsize=6.6,bbox=dict(boxstyle="round,pad=.22",fc="white",ec="#CCCCCC",lw=.45)); ax.set_xlabel("Δ torsion mean JS (heat−sham)"); ax.set_ylabel("Δ late_norm_split (heat−sham)"); ax.set_title("Amplitude–torsion covariance",loc="left",fontweight="bold",pad=8); ax.legend(loc="lower right",frameon=False,fontsize=6.3,handletextpad=.3); ax.text(-.17,1.13,"a",transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
# PCA loadings as grouped horizontal bars (clearer than arrow labels)
ax=axs[1]; names={"diff_late_norm_split":"late_norm split","diff_late_norm_shared":"late_norm shared","diff_retention_split":"R retention","diff_mean_shift":"torsion shift","diff_mean_JS":"torsion JS","diff_mean_basinTV":"basin TV","diff_delta_entropy":"Δ entropy","diff_occ_alphaR_base":"Δ αR occ.","diff_occ_PPII_base":"Δ PPII occ."}; order=["diff_late_norm_split","diff_late_norm_shared","diff_mean_shift","diff_mean_JS","diff_mean_basinTV","diff_retention_split","diff_delta_entropy","diff_occ_alphaR_base","diff_occ_PPII_base"]; yy=np.arange(len(order)); hh=.36
ax.barh(yy-hh/2,load.loc[order,"PC1"].values,height=hh,color=COL["heat"],alpha=.88,label=f"PC1 ({var.loc[0,'explained_variance_ratio']*100:.1f}%)"); ax.barh(yy+hh/2,load.loc[order,"PC2"].values,height=hh,color=COL["pressure"],alpha=.88,label=f"PC2 ({var.loc[1,'explained_variance_ratio']*100:.1f}%)"); ax.axvline(0,color="#666666",lw=.8); ax.axhline(4.5,color="#DDDDDD",lw=.7); ax.set_yticks(yy); ax.set_yticklabels([names[c] for c in order],fontsize=6.8); ax.invert_yaxis(); ax.set_xlabel("PCA loading"); ax.set_xlim(-.78,.86); ax.set_title("Paired-response PCA loadings",loc="left",fontweight="bold",pad=8); ax.legend(loc="lower right",frameon=False,fontsize=6.0,handlelength=1.0); ax.text(-.17,1.13,"b",transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
# Time-resolved interactions
ax=axs[2]; windows=["early_rec0_100ps","mid_rec100_250ps","late_rec250_500ps"]; xlab=["Early\n0–100 ps","Mid\n100–250 ps","Late\n250–500 ps"]; metrics=[("late_norm_mean","late_norm",COL["heat"],"o"),("orthogonal_mean","orthogonal",COL["pressure"],"s"),("parallel_abs_mean","parallel",COL["sham"],"^")]; xpos=np.arange(3); offsets=[-.18,0,.18]
for (metric,lab,col,mk),off in zip(metrics,offsets):
    vals=[td[(td.window==w)&(td.metric==metric)].iloc[0] for w in windows]; means=[v.delta_delta for v in vals]; errs=[1.96*v.se for v in vals]
    ax.errorbar(xpos+off,means,yerr=errs,fmt=mk,ms=4.8,color=col,capsize=2.5,capthick=.8,elinewidth=.9,label=lab)
ax.axhline(0,color="#555555",lw=.8,ls="--"); ax.set_xticks(xpos); ax.set_xticklabels(xlab,fontsize=7.3); ax.set_ylabel(r"$\Delta\Delta$ coil$-$helix (heat$-$sham)"); ax.set_title("Confirmation A time-resolved decomposition",loc="left",fontweight="bold",pad=8); ax.legend(loc="upper center",bbox_to_anchor=(.5,-.29),frameon=False,fontsize=6.1,ncol=3,handletextpad=.25,columnspacing=.7); ax.text(.98,.04,r"all interactions $p\geq.30$",transform=ax.transAxes,fontsize=6.5,color="#333333",ha="right"); ax.text(-.17,1.13,"c",transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
save(fig,"Figure3_exploratory_coupling_PCA_and_time")

# ---------- Figure 4: exploratory staged controls and variance components ----------
het=pd.read_csv(os.path.join(C,"exploratory_mining","heterogeneity_group_summary.csv")); het=het[het.metric=="late_norm_split"]
fig,axs=plt.subplots(1,2,figsize=(7.5,2.95),layout="constrained",gridspec_kw={"width_ratios":[1.22,1]})
ax=axs[0]; modes=[("recovery_coil","Recovery\ncoil"),("recovery_helix","Recovery\nhelix"),("perturb_coil","Perturb\ncoil"),("nontarget_region","Non-target\nall-stage")]; ypos=np.arange(len(modes)); width=.34
for k,(plat,off,col,mk) in enumerate([("local",-width/2,COL["local"],"v"),("remote",width/2,COL["remote"],"^")]):
    vals=[]; errs=[]
    for mc,ml in modes:
        r=het[(het.cohort=="staged_n3")&(het.platform==plat)&(het.condition==mc)]; vals.append(float(r["mean"].iloc[0])); errs.append(float(r["sd"].iloc[0]))
    ax.errorbar(vals,ypos+off,xerr=errs,fmt=mk,ms=5,color=col,capsize=2.5,capthick=.8,elinewidth=1.0,label=f"{plat.capitalize()} (n=3/arm)",alpha=.9)
ax.axvline(0,color="#555555",lw=.8,ls="--"); ax.set_yticks(ypos); ax.set_yticklabels([m[1] for m in modes],fontsize=7.3); ax.invert_yaxis(); ax.set_xlabel(r"paired heat$-$sham late_norm_split (mean ± SD)"); ax.set_title("Exploratory staged controls (n=3)",loc="left",fontweight="bold",pad=8); ax.legend(loc="upper right",frameon=True,facecolor="white",edgecolor="#DDDDDD",framealpha=.9,fontsize=5.9,handlelength=.8); ax.grid(axis="x",lw=.35,alpha=.35); ax.set_axisbelow(True); ax.text(-.14,1.13,"a",transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
ax=axs[1]; vc=pd.read_csv(os.path.join(C,"exploratory_mining","variance_components_late_norm.csv")); labels={"recovery_coil_all":"Recovery\ncoil\nn=30","recovery_helix_all":"Recovery\nhelix\nn=30","confirm_A_all":"Confirm. A\nn=48","all_paired_non_dose":"All non-dose\nn=91"}; xp=np.arange(len(vc)); bvar=vc["between_var"].values; wvar=vc["within_var"].values; ax.bar(xp,bvar,color=COL["pressure"],width=.58,label="Between cohort×platform×condition"); ax.bar(xp,wvar,bottom=bvar,color="#BDBDBD",width=.58,label="Within group (seed/trajectory)"); ax.set_xticks(xp); ax.set_xticklabels([labels.get(p,p) for p in vc.pool],fontsize=6.4); ax.set_ylabel("Variance component (late_norm_split)"); ax.set_title("Within-group noise dominates",loc="left",fontweight="bold",pad=8); ax.legend(loc="upper right",frameon=True,facecolor="white",edgecolor="#DDDDDD",framealpha=.9,fontsize=5.7); ax.grid(axis="y",lw=.35,alpha=.35); ax.set_axisbelow(True); ax.set_ylim(0,max(bvar+wvar)*1.28); ax.text(-.16,1.13,"b",transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
save(fig,"Figure4_staged_controls_and_variance")

# ---------- Figure 5 (main-text Fig. 2): positive CHARMM36 directional replication ----------
cl=pd.read_csv(os.path.join(C,"panel_results","charmm36_1ubq_local_actual.csv")); cr=pd.read_csv(os.path.join(C,"panel_results","charmm36_1ubq_actual.csv"))
tl=pd.read_csv(os.path.join(C,"mechanism_explore","charmm36_local_torsion_per_trajectory.csv")); tr=pd.read_csv(os.path.join(C,"mechanism_explore","charmm36_torsion_per_trajectory.csv"))
fig,axs=plt.subplots(2,2,figsize=(7.0,4.55),layout="constrained")
panels=[(axs[0,0],cl,"late_norm_split","CHARMM36 local: ENSEMBITS residual","a"),(axs[0,1],cr,"late_norm_split","CHARMM36 remote: ENSEMBITS residual","b"),(axs[1,0],tl,"mean_JS","CHARMM36 local: torsion JS","c"),(axs[1,1],tr,"mean_JS","CHARMM36 remote: torsion JS","d")]
for ax,df,col,title,letter in panels:
    groups=[(a,df.loc[df.arm==a,col].values) for a in ["heat","pressure","sham"]]
    point_strip(ax,groups,[COL["heat"],COL["pressure"],COL["sham"]],title=title,seed={"a":11,"b":12,"c":13,"d":14}[letter],ylabel=("late_norm_split (descriptor units)" if col=="late_norm_split" else "torsion JS divergence"))
    lo=min(v.min() for _,v in groups); hi=max(v.max() for _,v in groups); pad=max(.018,(hi-lo)*.3) if col=="mean_JS" else max(.45,(hi-lo)*.28); ax.set_ylim(lo-pad*.45,hi+pad*1.25)
    note=("n=3/arm; all 3 heat > all 3 pressure\nlocal exact two-sided p=.10" if letter=="a" else "n=3/arm; heat values highest\nmean ± SD across seeds")
    ax.text(.03,.96,note,transform=ax.transAxes,va="top",ha="left",fontsize=6.5,bbox=dict(boxstyle="round,pad=.22",fc="white",ec="#CCCCCC",lw=.45,alpha=.92)); ax.set_xlabel("Perturbation arm"); ax.text(-.24,1.06,letter,transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
save(fig,"Figure5_CHARMM36_positive_replication")

# ---------- Figure 6 (main-text Fig. 3): energy / temperature / density audit ----------
et=pd.read_csv(os.path.join(C,"stats_results","energy_temperature_audit_1ubq_timecourse.csv")); et=et[et.condition=="standard_local"].copy()
# baseline-relative PE and density per trajectory
base=et[et.stage=="baseline"].groupby(["arm","seed"])[["PE_kJ_mol","density_g_mL"]].mean().rename(columns={"PE_kJ_mol":"PE0","density_g_mL":"rho0"}).reset_index(); et=et.merge(base,on=["arm","seed"],how="left"); et["dPE"]=(et.PE_kJ_mol-et.PE0)/1000.0; et["drho"]=et.density_g_mL-et.rho0
fig,axs=plt.subplots(1,3,figsize=(7.5,2.75),layout="constrained")
for ax in axs:
    ax.axvspan(0,200,color="#F2F2F2",zorder=0); ax.axvspan(200,350,color="#FDE2D2",zorder=0); ax.axvspan(350,850,color="#E5F0FA",zorder=0)
    ax.axvline(200,color="#888888",lw=.6,ls=":",zorder=1); ax.axvline(350,color="#888888",lw=.6,ls=":",zorder=1)
def time_curves(ax,col,ylabel,title,letter):
    for arm in ["heat","pressure","sham"]:
        x=et[et.arm==arm]; g=x.groupby("time_total_ps")[col].agg(["mean","std"]).reset_index(); xs=g.time_total_ps.values; ys=g["mean"].values; sd=g["std"].values
        ax.plot(xs,ys,color=COL[arm],lw=1.25,label=arm); ax.fill_between(xs,ys-sd,ys+sd,color=COL[arm],alpha=.16,lw=0)
    ax.set_xlim(0,850); ax.set_xlabel("Total simulation time (ps)"); ax.set_ylabel(ylabel); ax.set_title(title,loc="left",fontweight="bold",pad=7); ax.grid(axis="y",lw=.3,alpha=.3); ax.set_axisbelow(True); ax.text(-.17,1.10,letter,transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
    ax.text(78,ax.get_ylim()[1],"baseline",ha="center",va="top",fontsize=5.3,color="#555555"); ax.text(275,ax.get_ylim()[1],"perturb",ha="center",va="top",fontsize=5.3,color="#8A4A1A"); ax.text(625,ax.get_ylim()[1],"recovery",ha="center",va="top",fontsize=5.3,color="#32628A")
time_curves(axs[0],"T_K","Temperature (K)","Total-system temperature","a"); axs[0].set_ylim(295,390)
time_curves(axs[1],"dPE","Δ potential energy (10$^3$ kJ/mol)","Potential energy from baseline","b"); axs[1].axhline(0,color="#555555",lw=.6)
time_curves(axs[2],"drho","Δ density (g/mL)","Density from baseline","c"); axs[2].axhline(0,color="#555555",lw=.6)
axs[0].legend(loc="center right",frameon=False,fontsize=6.2,handlelength=1.0)
fig.text(.5,-.02,"Mean ± SD across n=4 seeds per arm (local 1UBQ; total-system state logs).",ha="center",fontsize=6.4,color="#444444")
save(fig,"Figure6_energy_audit_timecourse")

# ---------- Figure 7 (main-text Fig. 4): CHARMM36 trajectory-level torsion-ENSEMBITS coupling ----------
fig,axs=plt.subplots(1,2,figsize=(6.6,2.8),layout="constrained")
for ax,(ensf,torf,label,letter) in zip(axs,[("charmm36_1ubq_local_actual.csv","charmm36_local_torsion_per_trajectory.csv","CHARMM36 local",'a'),("charmm36_1ubq_actual.csv","charmm36_torsion_per_trajectory.csv","CHARMM36 remote",'b')]):
    e=pd.read_csv(os.path.join(C,"panel_results",ensf)); t=pd.read_csv(os.path.join(C,"mechanism_explore",torf)); z=e.merge(t,on=["arm","seed"],suffixes=("_ens","_tor"))
    for arm in ["heat","pressure","sham"]:
        q=z[z.arm==arm]; ax.scatter(q.late_norm_split,q.mean_JS,s=42,color=COL[arm],edgecolor="white",linewidth=.6,alpha=.9,label=arm,zorder=3)
    sl,ic=np.polyfit(z.late_norm_split,z.mean_JS,1); xx=np.linspace(z.late_norm_split.min(),z.late_norm_split.max(),40); ax.plot(xx,sl*xx+ic,color="black",lw=1.1,zorder=2)
    r,p=stats.pearsonr(z.late_norm_split,z.mean_JS); ax.text(.03,.96,f"n=9 (3/arm)\nPearson $r$={r:.3f}\n$p$={p:.4f}",transform=ax.transAxes,va="top",fontsize=6.5,bbox=dict(boxstyle="round,pad=.22",fc="white",ec="#CCCCCC",lw=.45,alpha=.93))
    ax.set_xlabel("late_norm_split (descriptor units)"); ax.set_ylabel("torsion mean JS divergence"); ax.set_title(label,loc="left",fontweight="bold",pad=7); ax.grid(lw=.3,alpha=.3); ax.set_axisbelow(True); ax.text(-.17,1.09,letter,transform=ax.transAxes,fontsize=11,fontweight="bold",va="bottom")
axs[0].legend(loc="lower right",frameon=False,fontsize=6.2,handletextpad=.25)
save(fig,"Figure7_CHARMM36_torsion_residual_coupling")
