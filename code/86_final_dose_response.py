# -*- coding: utf-8 -*-
"""Final 1PGB dose-response model comparison on complete data (remote old+new +380 etc); sensitivity with local400. Outputs stats_results/final_pgb_dose_response_*."""
import os,numpy as np,pandas as pd
from scipy.optimize import curve_fit
from scipy.stats import spearmanr,f_oneway
HERE=os.path.dirname(os.path.abspath(__file__)); P=os.path.join(HERE,"panel_results"); OUT=os.path.join(HERE,"stats_results"); os.makedirs(OUT,exist_ok=True)
rows=[]
d=pd.read_csv(os.path.join(P,"panel_1pgb_combined.csv")); d=d[d.arm=="heat"]
for _,r in d.iterrows(): rows.append(dict(T=380.0,late=r.late_norm_split,R=r.retention_split,cohort="380combined"))
for fn in ["pgb_energy_gradient_actual.csv","pgb_grid_final_actual.csv"]:
 d=pd.read_csv(os.path.join(P,fn))
 for _,r in d.iterrows():
  cond=str(r.condition)
  if not cond.startswith("heat"): continue
  T=float(cond.replace("heat","")); rows.append(dict(T=T,late=r.late_norm_split,R=r.retention_split,cohort=fn.replace("_actual.csv","")))
df=pd.DataFrame(rows); df.to_csv(os.path.join(OUT,"final_pgb_dose_response_input_remote.csv"),index=False); print("remote rows",len(df)); print(df.groupby("T").agg(n=("late","count"),late_mean=("late","mean"),late_sd=("late","std"),R_mean=("R","mean"),R_sd=("R","std")).round(3).to_string())
# local400 sensitivity
loc=pd.read_csv(os.path.join(P,"pgb_heat400_local_actual.csv")); dfl=pd.concat([df,pd.DataFrame(dict(T=400.0,late=loc.late_norm_split,R=loc.retention_split,cohort="local400"))],ignore_index=True)
def ic(rss,n,k): return n*np.log(rss/n+1e-15)+2*k,n*np.log(rss/n+1e-15)+k*np.log(n)
def fits(dat,ycol):
 T=dat["T"].to_numpy(); y=dat[ycol].to_numpy(); n=len(y); out={}
 def add(name,k,pred,params):
  rss=float(((y-pred)**2).sum()); a,b=ic(rss,n,k); out[name]=dict(rss=rss,k=k,aicc=a,bic=b,rmse=float(np.sqrt(rss/n)),params=params)
 p=np.polyfit(T,y,1); add("linear",2,np.polyval(p,T),dict(slope=float(p[0]),intercept=float(p[1])))
 p=np.polyfit(T,y,2); add("quadratic",3,np.polyval(p,T),dict(c2=float(p[0]),c1=float(p[1]),c0=float(p[2])))
 try:
  def logi(t,bot,top,t50,s): return bot+(top-bot)/(1+np.exp(-(t-t50)/s))
  popt,_=curve_fit(logi,T,y,p0=[y.min(),y.max(),405,8],bounds=([-np.inf,-np.inf,350,.5],[np.inf,np.inf,450,50]),maxfev=30000); add("logistic4",4,logi(T,*popt),dict(bottom=float(popt[0]),top=float(popt[1]),T50=float(popt[2]),scale=float(popt[3])))
 except Exception as e: out["logistic4"]=dict(error=str(e))
 best=None
 for t0 in np.arange(360,425.001,.25):
  X=np.c_[np.ones(n),T,np.maximum(0,T-t0)]; beta=np.linalg.lstsq(X,y,rcond=None)[0]; pred=X@beta; rss=float(((y-pred)**2).sum()); a,b=ic(rss,n,4); m=dict(rss=rss,k=4,aicc=a,bic=b,rmse=float(np.sqrt(rss/n)),params=dict(a=float(beta[0]),slope_before=float(beta[1]),delta_slope_after=float(beta[2]),T_change=float(t0)))
  if best is None or a<best["aicc"]: best=m
 out["changepoint_continuous"]=best
 best=None
 for t0 in np.arange(360,425.001,.25):
  X=np.c_[np.ones(n),np.maximum(0,T-t0)]; beta=np.linalg.lstsq(X,y,rcond=None)[0]; pred=X@beta; rss=float(((y-pred)**2).sum()); a,b=ic(rss,n,3); m=dict(rss=rss,k=3,aicc=a,bic=b,rmse=float(np.sqrt(rss/n)),params=dict(flat_a=float(beta[0]),slope_after=float(beta[1]),T_onset=float(t0)))
  if best is None or a<best["aicc"]: best=m
 out["threshold_flat_linear"]=best
 return out
for label,dat in [("remote",df),("remote_plus_local400",dfl)]:
 for y in ["late","R"]:
  print("\n===",label,y,"==="); res=fits(dat,y); tab=[]
  for k,m in res.items():
   if "error" in m: print(k,"ERROR",m["error"]); continue
   tab.append(dict(dataset=label,outcome=y,model=k,rss=m["rss"],k=m["k"],aicc=m["aicc"],bic=m["bic"],rmse=m["rmse"],params=str(m["params"]))); print(f"{k:24s} AICc={m['aicc']:8.2f} BIC={m['bic']:8.2f} RMSE={m['rmse']:.4f} params={m['params']}")
  pd.concat([pd.DataFrame(tab)]).to_csv(os.path.join(OUT,f"final_pgb_dose_response_{label}_{y}.csv"),index=False)
# group tests remote
print("\n=== group tests remote ===")
for y in ["late","R"]:
 gs=[g[y].to_numpy() for _,g in df.groupby("T")]; F,p=f_oneway(*gs); print(y,"ANOVA F",round(float(F),3),"p",round(float(p),4))
 hi=df[df["T"]>=380]; rho,pv=spearmanr(hi["T"],hi[y]); print(y,"high-dose T>=380 Spearman rho",round(float(rho),3),"p",round(float(pv),3),"n",len(hi)); rho,pv=spearmanr(df["T"],df[y]); print(y,"all T Spearman rho",round(float(rho),3),"p",round(float(pv),3))
# new420 only vs380 etc included in separate final result doc
