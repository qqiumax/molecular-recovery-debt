# -*- coding: utf-8 -*-
"""Draft figures for confirm 24 (will be updated/extended with fresh validation batch)."""
import os, numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch
HERE=os.path.dirname(os.path.abspath(__file__)); CONF=os.path.abspath(os.path.join(HERE,"..","confirm")); OUT=HERE
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9,"axes.spines.top":False,"axes.spines.right":False,"axes.linewidth":0.8,"figure.dpi":150,"savefig.dpi":300})
COL={"sham":"#7F7F7F","heat":"#D55E00","pressure":"#0072B2"}; ARMS=["sham","heat","pressure"]; LAB={"sham":"Sham","heat":"Heat (380 K)","pressure":"Pressure (5,000 bar)"}
# ---------- Fig 1 retention across representations ----------
files={
 "ENSEMBITS actual 256-D":(os.path.join(CONF,"results","actual_descriptor","actual_descriptor_direction_summary.csv"),"actual_retention"),
 "ENSEMBITS decoded tokens":(os.path.join(CONF,"trackD_results","trackD_dose_control_summary.csv"),"retention"),
 "Foldseek 3Di alphabet":(os.path.join(CONF,"results","foldseek3di","foldseek3di_direction_summary.csv"),"retention"),
 "Backbone dihedral (phi/psi)":(os.path.join(CONF,"results","dihedral_control","dihedral_direction_summary.csv"),"retention"),
 "pydssp 3-state":(os.path.join(CONF,"results","pydssp","pydssp_direction_summary.csv"),"retention"),
}
fig,axes=plt.subplots(1,len(files),figsize=(13.2,3.3),sharey=True)
rng=np.random.default_rng(1)
for ax,(title,(path,col)) in zip(axes,files.items()):
    df=pd.read_csv(path); df["arm"]=pd.Categorical(df["arm"],categories=ARMS,ordered=True); df=df.sort_values(["arm","seed"])
    for i,a in enumerate(ARMS):
        vals=df[df.arm==a][col].to_numpy(); jitter=rng.uniform(-0.12,0.12,size=len(vals))
        ax.scatter(np.full(len(vals),i)+jitter,vals,color=COL[a],s=22,alpha=.85,edgecolor="none",zorder=3)
        mean=vals.mean(); sd=vals.std(ddof=1); ax.errorbar(i,mean,yerr=sd,fmt="_",color="black",markersize=0,capsize=5,lw=1.5,zorder=4)
        ax.plot([i-0.23,i+0.23],[mean,mean],color="black",lw=1.8,zorder=4)
    ax.set_xticks(range(3)); ax.set_xticklabels(["Sham","Heat","Pressure"]); ax.set_title(title,fontsize=9.5)
    ax.axhline(0,color="0.8",lw=.6)
axes[0].set_ylabel("Directional retention")
fig.suptitle("Heat leaves a directional residual; pressure recovers faster (4AKE, n=8 seeds/arm)",fontsize=11,y=1.02)
fig.text(0.01,-0.06,"Source: self-run S4 confirm batch, 24 trajectories (seeds 501–508 × sham/heat/pressure), 2026-12-26/27. Retention = projection of late residual on initial perturbation direction / initial norm. Points=trajectories; error bars=mean±SD. Exploratory/post-hoc; raw token JSD primary was negative.",fontsize=6.5,color="0.35")
plt.tight_layout(); fig.savefig(os.path.join(OUT,"fig1_retention_by_representation.png"),bbox_inches="tight"); plt.close(fig)
# ---------- Fig 2 classifier BA across tracks and predictor families ----------
obs=pd.read_json(os.path.join(CONF,"all_tracks_results","all_tracks_observed.json"),typ="series").apply(pd.Series)
extra=pd.read_csv(os.path.join(CONF,"all_tracks_results","extra_predictors_BA.csv")); sens=pd.read_csv(os.path.join(CONF,"all_tracks_results","sensitivity_classifier_BA.csv"))
labels={"P":"P\nraw token+microenv","G":"G\ngeometry baseline","D_hi":"D_hi\ndecoded residue-level","D_lo":"D_lo\ndecoded 4 scalars","A_lo":"A_lo\nactual 5 scalars","A_lo+D_lo":"A_lo+D_lo\nlow-dim fusion"}
order=["P","G","D_hi","D_lo","A_lo","A_lo+D_lo"]
fig,ax=plt.subplots(figsize=(7.6,3.5))
for i,m in enumerate(order):
    vals=[obs.loc[m,"observed_BA"]]
    if m in set(extra["mode"]): vals+=extra[extra["mode"]==m]["observed_BA"].dropna().tolist()
    if m in set(sens["mode"]): vals+=sens[sens["mode"]==m]["observed_BA"].dropna().tolist()
    vals=np.array(vals); jit=rng.uniform(-.08,.08,len(vals))
    ax.scatter(np.full(len(vals),i)+jit,vals,color="#56B4E9",s=18,alpha=.8,zorder=3)
    ax.plot([i-.25,i+.25],[obs.loc[m,"observed_BA"]]*2,color="black",lw=2,zorder=4)
    ax.plot([i,i],[vals.min(),vals.max()],color="0.4",lw=1,zorder=2)
ax.axhline(1/3,ls=":",color="0.5",lw=1); ax.text(5.45,1/3+.01,"chance",fontsize=7,color="0.4")
ax.axhline(.8,ls="--",color="#D55E00",lw=1); ax.text(5.45,.81,"SESOI 0.80",fontsize=7,color="#D55E00")
ax.set_xticks(range(len(order))); ax.set_xticklabels([labels[m] for m in order],fontsize=6.8); ax.set_ylabel("Leave-one-seed-out balanced accuracy"); ax.set_ylim(0.1,1.02)
ax.set_title("Low-dimensional ENSEMBITS descriptor scalars separate perturbation history across predictor families")
fig.text(0.01,-0.06,"Source: 24 trajectories seeds501–508. Black bar=locked L2 logistic estimate; blue dots=alternative predictors (up to 18 model families; some post-hoc untuned). Track A_lo is the pre-quantization ENSEMBITS descriptor control; Track P is the G2-locked primary.",fontsize=6.5,color="0.35")
plt.tight_layout(); fig.savefig(os.path.join(OUT,"fig2_track_predictor_BA.png"),bbox_inches="tight"); plt.close(fig)
# ---------- Fig 3 early vs late retention ----------
df=pd.read_csv(os.path.join(CONF,"trackD_results","actual_early_late_retention.csv")); fig,ax=plt.subplots(figsize=(4.6,3.1))
for i,a in enumerate(ARMS):
    s=df[df.arm==a].sort_values("seed"); xs=[i-0.14,i+0.14]
    ax.plot(xs,[s.retention_early.mean(),s.retention_late.mean()],color=COL[a],marker="o",lw=2,label=LAB[a])
    ax.errorbar(xs,[s.retention_early.mean(),s.retention_late.mean()],yerr=[s.retention_early.std(ddof=1),s.retention_late.std(ddof=1)],color=COL[a],capsize=4,lw=1)
ax.set_xticks(range(3)); ax.set_xticklabels(["Sham","Heat","Pressure"]); ax.set_xlabel("Points: early (0–250 ps) → late (250–500 ps) recovery"); ax.set_ylabel("Directional retention (actual 256-D descriptor)"); ax.set_title("Heat residual persists into late recovery; all arms still decay"); ax.legend(frameon=False,fontsize=7,loc="upper right")
fig.text(0.01,-0.05,"Source: 24 trajectories; mean±SD across 8 seeds/arm. Exploratory; early vs late Wilcoxon p=.016 heat, .016 pressure, .008 sham.",fontsize=6.5,color="0.35")
plt.tight_layout(); fig.savefig(os.path.join(OUT,"fig3_early_late_retention.png"),bbox_inches="tight"); plt.close(fig)
# ---------- Fig 4 residue heat-vs-nonheat projection ----------
r=pd.read_csv(os.path.join(CONF,"results","residue_group_stats_all_tracks.csv")); s=r[(r.metric=="proj_actual")&(r.contrast=="heat_vs_nonheat")].sort_values("residue")
fig,ax=plt.subplots(figsize=(9.2,2.8)); cols=["#D55E00" if q<.05 else "0.65" for q in s.q_BH]
ax.vlines(s.residue,0,s["diff"],color=cols,lw=1); ax.scatter(s.residue,s["diff"],color=cols,s=6)
ax.axhline(0,color="0.3",lw=.7); ax.set_xlabel("4AKE chain A residue index"); ax.set_ylabel("Heat − non-heat\nprojection difference (descriptor units)"); ax.set_title("Residues with heat-specific directional residual (actual ENSEMBITS descriptor; exploratory)")
ax.legend(handles=[Patch(color="#D55E00",label="BH q < 0.05 (32 residues)"),Patch(color="0.65",label="not significant")],frameon=False,fontsize=7,loc="upper right")
fig.text(0.01,-0.06,"Source: 24 trajectories, seeds501–508; two-sided exact Mann–Whitney heat (n=8) vs non-heat (n=16) per residue, BH FDR across 214 residues; post-hoc exploratory, not independently validated.",fontsize=6.5,color="0.35")
plt.tight_layout(); fig.savefig(os.path.join(OUT,"fig4_residue_heat_map.png"),bbox_inches="tight"); plt.close(fig)
print("figures written")
