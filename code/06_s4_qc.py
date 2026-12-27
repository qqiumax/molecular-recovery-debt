# -*- coding: utf-8 -*-
"""Pre-registered S4 technical QC for the 24-trajectory 4AKE batch."""
import glob, json, os
import numpy as np, pandas as pd
HERE=os.path.dirname(os.path.abspath(__file__))
FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); BATCH=os.environ.get("RCP_BATCH",os.path.join(FEAS,"out_confirm_4ake"))
OUT=os.environ.get("RCP_RESULTS",os.path.join(HERE,"results")); os.makedirs(OUT,exist_ok=True)
rows=[]; details=[]
for d in sorted(glob.glob(os.path.join(BATCH,"*_seed*"))):
    if not os.path.isdir(d): continue
    name=os.path.basename(d); arm,seed=name.rsplit("_seed",1)
    done=os.path.join(d,"done.json"); stcsv=os.path.join(d,"state.csv"); dcd=os.path.join(d,"traj.dcd")
    rec=dict(traj=name,arm=arm,seed=int(seed),has_done=os.path.exists(done),state_rows=0,
             dcd_bytes=os.path.getsize(dcd) if os.path.exists(dcd) else 0)
    reasons=[]
    if not rec["has_done"]: reasons.append("missing_done")
    else:
        dj=json.load(open(done)); rec.update(atoms=dj.get("atoms"),wall_s=dj.get("wall_s"),residues=dj.get("residues"))
        st={x["stage"]:x for x in dj.get("stages",[])}
        rec["vol_base"]=st["baseline"]["volume_nm3"]; rec["vol_pert"]=st["perturb"]["volume_nm3"]; rec["vol_rec"]=st["recovery"]["volume_nm3"]
    if os.path.exists(stcsv):
        # columns start with '#' maybe; use pandas comment? read manually
        df=pd.read_csv(stcsv)
        df.columns=[c.strip().lstrip("#").strip('"') for c in df.columns]
        rec["state_rows"]=len(df)
        if len(df)!=850: reasons.append(f"state_rows_{len(df)}_not_850")
        if len(df)>=850:
            T=df["Temperature (K)"].to_numpy(); dens=df["Density (g/mL)"].to_numpy()
            # rows every 1 ps: baseline 0:200, perturb 200:350, recovery 350:850
            rec["T_base_mean"]=float(T[:200].mean()); rec["T_pert_mean"]=float(T[200:350].mean()); rec["T_rec_mean"]=float(T[350:850].mean())
            rec["dens_base_mean"]=float(dens[:200].mean()); rec["dens_pert_mean"]=float(dens[200:350].mean()); rec["dens_rec_mean"]=float(dens[350:850].mean())
            if arm=="heat" and rec["T_pert_mean"]<360.0: reasons.append(f"actuator_heat_T_{rec['T_pert_mean']:.1f}")
            if arm=="pressure" and rec["dens_pert_mean"]<rec["dens_base_mean"]*1.03: reasons.append(f"actuator_pressure_density_ratio_{rec['dens_pert_mean']/rec['dens_base_mean']:.3f}")
    else:
        reasons.append("missing_state_csv")
    if rec["dcd_bytes"]<=0: reasons.append("empty_or_missing_dcd")
    rec["pass_technical_qc"]=len(reasons)==0; rec["exclusion_reasons"]=";".join(reasons)
    rows.append(rec)
df=pd.DataFrame(rows).sort_values(["arm","seed"])
df.to_csv(os.path.join(OUT,"qc_summary.csv"),index=False)
report=dict(n_dirs=len(df),n_done=int(df.has_done.sum()),n_pass_qc=int(df.pass_technical_qc.sum()),
            excluded=df.loc[~df.pass_technical_qc,["traj","exclusion_reasons"]].to_dict("records"),
            total_wall_s=float(df.wall_s.sum()) if "wall_s" in df else None,
            wall_minutes_mean_by_arm=df.groupby("arm")["wall_s"].mean().div(60).round(2).to_dict(),
            state_rows_min=int(df.state_rows.min()),state_rows_max=int(df.state_rows.max()),
            atoms_min=int(df.atoms.min()),atoms_max=int(df.atoms.max()),
            T_pert_mean_by_arm=df.groupby("arm")["T_pert_mean"].mean().round(2).to_dict(),
            density_pert_over_base_by_arm=(df.assign(ratio=df.dens_pert_mean/df.dens_base_mean).groupby("arm")["ratio"].mean().round(4).to_dict()),
            vol_base_mean_by_arm=df.groupby("arm")["vol_base"].mean().round(1).to_dict(),
            vol_pert_mean_by_arm=df.groupby("arm")["vol_pert"].mean().round(1).to_dict(),
            vol_rec_mean_by_arm=df.groupby("arm")["vol_rec"].mean().round(1).to_dict())
json.dump(report,open(os.path.join(OUT,"qc_report.json"),"w"),indent=2)
print(json.dumps(report,indent=2))
