# -*- coding: utf-8 -*-
"""Compare linear/quadratic/sigmoidal/change-point dose-response models for 1PGB late_norm_split and R_split vs heat temperature; trajectory-level resampling bootstrap for transition uncertainty."""
import os,glob,numpy as np,pandas as pd
from scipy.optimize import least_squares, curve_fit
ROOT=r"D:\workspace\research\molecular-recovery-debt"; HERE=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(HERE,"panel_results"); FEAS=os.path.abspath(os.path.join(HERE,"..","feasibility")); OUT=os.path.join(HERE,"stats_results"); os.makedirs(OUT,exist_ok=True)
rows=[]
# reference 380 heat combined n8
try:
 d=pd.read_csv(os.path.join(P,"panel_1pgb_combined.csv")); d=d[d.arm=="heat"]; 
 for _,r in d.iterrows(): rows.append(dict(T=380.0,late=float(r.late_norm_split),R=float(r.retention_split),source="combined380"))
except Exception as e: print("ref380 err",e)
# existing gradient 310/320/420
try:
 d=pd.read_csv(os.path.join(P,"pgb_energy_gradient_actual.csv")); 
 for _,r in d.iterrows():
  if str(r.condition).startswith("heat"):
   T=float(str(r.condition).replace("heat","")); rows.append(dict(T=T,late=float(r.late_norm_split),R=float(r.retention_split),source="grad"+str(r.condition)))
except Exception as e: print("grad err",e)
# new grid local files if downloaded: panel_results/pgb_grid_heat{T}_actual.csv
for T in [390,400,410,420]:
 for fn in [f"pgb_grid_heat{T}_actual.csv"]:
  p=os.path.join(P,fn)
  if os.path.exists(p):
   d=pd.read_csv(p); 
   for _,r in d.iterrows():
    # avoid duplicate420 old seeds911-913 if file includes only new921-926
    rows.append(dict(T=float(T),late=float(r.late_norm_split),R=float(r.retention_split),source=fn))
# local heat400 independent
for fn,T in [("pgb_heat400_local_actual.csv",400.0)]:
 p=os.path.join(P,fn)
 if os.path.exists(p):
  d=pd.read_csv(p); 
  for _,r in d.iterrows(): rows.append(dict(T=T,late=float(r.late_norm_split),R=float(r.retention_split),source=fn))
df=pd.DataFrame(rows); print("available rows",len(df),"by T",df.groupby(["T","source"]).size().to_dict()); df.to_csv(os.path.join(OUT,"pgb_dose_response_input.csv"),index=False)
if len(df)==0: raise SystemExit
res=[]; fits={}
def fit_models(y):
 # y aligned T
 out={}
 n=len(y); T=df["T"].to_numpy()
 def ic(rss,k): 
  a=n*np.log(rss/n+1e-15)+2*k; aicc=a+2*k*(k+1)/max(n-k-1,1); bic=n*np.log(rss/n+1e-15)+k*np.log(n); return aicc,bic
 # linear
 p=np.polyfit(T,y,1); pred=np.polyval(p,T); rss=((y-pred)**2).sum(); out["linear"]=dict(rss=rss,k=2,aicc=ic(rss,2)[0],bic=ic(rss,2)[1],params=dict(slope=p[0],intercept=p[1]),pred=pred)
 # quadratic
 p=np.polyfit(T,y,2); pred=np.polyval(p,T); rss=((y-pred)**2).sum(); out["quadratic"]=dict(rss=rss,k=3,aicc=ic(rss,3)[0],bic=ic(rss,3)[1],params=dict(c2=p[0],c1=p[1],c0=p[2]),pred=pred)
 # logistic 4-param
 try:
  def logi(t,bot,top,t50,s): return bot+(top-bot)/(1+np.exp(-(t-t50)/s))
  ymin,ymax=y.min(),y.max(); p0=[ymin,ymax,np.median(T),8.0]; bounds=([ -np.inf,-np.inf,350,0.5],[np.inf,np.inf,450,50]); popt,_=curve_fit(logi,T,y,p0=p0,bounds=bounds,maxfev=20000); pred=logi(T,*popt); rss=((y-pred)**2).sum(); out["logistic4"]=dict(rss=rss,k=4,aicc=ic(rss,4)[0],bic=ic(rss,4)[1],params=dict(bottom=popt[0],top=popt[1],T50=popt[2],scale=popt[3]),pred=pred)
 except Exception as e: out["logistic4"]=dict(error=str(e))
 # continuous two-slope change point (hinge with free post slope difference d)
 best=None
 for t0 in np.arange(360,425.01,.25):
  X=np.c_[np.ones(n),T,np.maximum(0,T-t0)]; beta=np.linalg.lstsq(X,y,rcond=None)[0]; pred=X@beta; rss=((y-pred)**2).sum(); k=4; crit=ic(rss,k)[0]
  if best is None or crit<best["aicc"]: best=dict(rss=rss,k=k,aicc=crit,bic=ic(rss,k)[1],params=dict(a=beta[0],slope_before=beta[1],delta_slope_after=beta[2],T_change=t0),pred=pred)
 out["changepoint_continuous"]=best
 # flat-before then linear-after hinge (a + b*max(0,T-T0))
 best=None
 for t0 in np.arange(360,425.01,.25):
  X=np.c_[np.ones(n),np.maximum(0,T-t0)]; beta=np.linalg.lstsq(X,y,rcond=None)[0]; pred=X@beta; rss=((y-pred)**2).sum(); k=3; crit=ic(rss,k)[0]
  if best is None or crit<best["aicc"]: best=dict(rss=rss,k=k,aicc=crit,bic=ic(rss,k)[1],params=dict(flat_a=beta[0],slope_after=beta[1],T_onset=t0),pred=pred)
 out["threshold_flat_linear"]=best
 return out
for outcome in ["late","R"]:
 y=df[outcome].to_numpy(); out=fit_models(y); fits[outcome]=out
 for name,m in out.items():
  if "error" in m: print(outcome,name,"ERROR",m["error"]); continue
  res.append(dict(outcome=outcome,model=name,rss=m["rss"],aicc=m["aicc"],bic=m["bic"],params=str(m["params"])))
 print("\n",outcome,"model comparison:"); print(pd.DataFrame([r for r in res if r["outcome"]==outcome]).round(3).to_string(index=False))
 # bootstrap transition params (resample within each temperature condition, 500 reps)
 rng=np.random.default_rng(12345); groups={T:g[outcome].to_numpy() for T,g in df.groupby("T")}; bs={"logistic_T50":[],"flat_onset":[],"changepoint":[]}
 for b in range(500):
  temp=[]; ys=[]
  for k in sorted(groups): temp += [k]*len(groups[k]); ys += rng.choice(groups[k],size=len(groups[k]),replace=True).tolist()
  temp=np.array(temp); ys=np.array(ys)
  # logistic
  try:
   def logi(t,bot,top,t50,s): return bot+(top-bot)/(1+np.exp(-(t-t50)/s))
   popt,_=curve_fit(logi,temp,ys,p0=[ys.min(),ys.max(),400,8],bounds=([-np.inf,-np.inf,350,.5],[np.inf,np.inf,450,50]),maxfev=5000); bs["logistic_T50"].append(popt[2])
  except Exception: pass
  # flat-linear
  bestc=None; bestm=None
  for t0 in np.arange(365,425.01,1.0):
   X=np.c_[np.ones(len(temp)),np.maximum(0,temp-t0)]; beta=np.linalg.lstsq(X,ys,rcond=None)[0]; rss=((ys-X@beta)**2).sum(); aicc=len(ys)*np.log(rss/len(ys)+1e-15)+2*3
   if bestm is None or aicc<bestm: bestm=aicc; bestc=t0
  bs["flat_onset"].append(bestc)
 print("bootstrap",outcome,{k:(round(float(np.median(v)),2),round(float(np.percentile(v,2.5)),2),round(float(np.percentile(v,97.5)),2)) if v else None for k,v in bs.items()})
 pd.DataFrame(res).to_csv(os.path.join(OUT,"pgb_dose_response_model_comparison.csv"),index=False)
