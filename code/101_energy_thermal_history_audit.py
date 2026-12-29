# -*- coding: utf-8 -*-
"""Energy/thermal-history audit of existing 1UBQ local trajectories from state.csv (every1ps): total-system PE, thermostat kinetic T, density, volume proxy (mass/density).
Caveat: total-system potential energy includes protein+solvent and is NOT deposited heat; no separate protein/water energy groups were logged by runner87/standard runner. Pressure barostat work not directly logged; density shows box response. Reports trajectory-level stage summaries and all time points saved for plotting.
"""
import os,glob,numpy as np,pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__)); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); OUT=os.path.join(HERE,"stats_results"); os.makedirs(OUT,exist_ok=True)
sources=[]
# standard local1UBQ control
for arm in ["heat","pressure","sham"]:
 for d in sorted(glob.glob(os.path.join(FEAS,"out_panel_local","1UBQ",f"{arm}_seed*"))): sources.append(("standard_local",arm,d))
for cond in ["coil","helix_local"]:
 for d in sorted(glob.glob(os.path.join(FEAS,"out_causal_torsion",cond,"*_seed*"))):
  if os.path.exists(os.path.join(d,"done.json")): sources.append((cond,os.path.basename(d).split("_seed")[0],d))
rows=[]; allrows=[]
for cond,arm,d in sources:
 p=os.path.join(d,"state.csv")
 if not os.path.exists(p): continue
 x=pd.read_csv(p); x.columns=[c.strip().lstrip('#').strip('"') for c in x.columns]; n=len(x)
 if n!=850: continue
 seed=int(os.path.basename(d).split("_seed")[1]); T=x["Temperature (K)"].to_numpy(); PE=x["Potential Energy (kJ/mole)"].to_numpy(); rho=x["Density (g/mL)"].to_numpy()
 stages=[("baseline",0,200),("perturb",200,350),("recovery",350,850)]
 for st,a,b in stages:
  for k in range(a,b):
   allrows.append(dict(condition=cond,arm=arm,seed=seed,stage=st,time_in_stage_ps=(k-a),time_total_ps=k+1,T_K=float(T[k]),PE_kJ_mol=float(PE[k]),density_g_mL=float(rho[k])))
 rec=lambda a,b: slice(a,b)
 rows.append(dict(condition=cond,arm=arm,seed=seed,n_rows=n,
  T_base_mean=T[0:200].mean(),T_pert_mean=T[200:350].mean(),T_rec_first50ps_mean=T[350:400].mean(),T_rec_50_150ps_mean=T[400:500].mean(),T_rec_late150_500ps_mean=T[500:850].mean(),
  T_rec_max=T[350:].max(),T_rec_min=T[350:].min(),T_rec_std=T[350:].std(),
  PE_base_mean=PE[0:200].mean(),PE_pert_mean=PE[200:350].mean(),PE_rec_early_mean=PE[350:400].mean(),PE_rec_late_mean=PE[500:850].mean(),
  dPE_pert_minus_base=PE[200:350].mean()-PE[0:200].mean(),dPE_rec_late_minus_base=PE[500:850].mean()-PE[0:200].mean(),dPE_rec_late_minus_pert=PE[500:850].mean()-PE[200:350].mean(),
  density_base_mean=rho[0:200].mean(),density_pert_mean=rho[200:350].mean(),density_rec_late_mean=rho[500:850].mean(),dgmL_pert_minus_base=rho[200:350].mean()-rho[0:200].mean(),dgmL_rec_late_minus_base=rho[500:850].mean()-rho[0:200].mean()))
summ=pd.DataFrame(rows); summ.to_csv(os.path.join(OUT,"energy_temperature_audit_1ubq_per_trajectory.csv"),index=False); pd.DataFrame(allrows).to_csv(os.path.join(OUT,"energy_temperature_audit_1ubq_timecourse.csv"),index=False)
print(summ.groupby(["condition","arm"])[["T_base_mean","T_pert_mean","T_rec_first50ps_mean","T_rec_50_150ps_mean","T_rec_late150_500ps_mean","dPE_pert_minus_base","dPE_rec_late_minus_base","dPE_rec_late_minus_pert","dgmL_pert_minus_base","dgmL_rec_late_minus_base"]].agg(["mean","std"]).round(3).to_string())
print("n trajectories",len(summ),"saved",OUT)
