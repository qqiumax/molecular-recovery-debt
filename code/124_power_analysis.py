# -*- coding: utf-8 -*-
"""Future replication power planning (two-sample t noncentral approximation); CPU only; no new experiments."""
import numpy as np
from scipy.stats import nct, t
def power(d,n,alpha=.05):
    df=2*n-2; nc=d*np.sqrt(n/2); crit=t.ppf(1-alpha/2,df)
    return float(1-nct.cdf(crit,df,nc)+nct.cdf(-crit,df,nc))
for d in [.2,.3,.4,.5,.6,.8,1.0,1.5,2.0]:
    vals=[]
    for n in [3,6,12,18,24,32,48,64]:
        try: vals.append(f'{power(d,n):.3f}')
        except ValueError: vals.append('nan')
    print(f'd={d}: '+' '.join(f'n{n}={v}' for n,v in zip([3,6,12,18,24,32,48,64],vals)))
for d in [.2,.3,.4,.5,.6,.8,1.0,1.5,2.0]:
    n=3
    while n<3000 and power(d,n)<.80: n+=1
    print(f'd={d}: n/group80%={n}')
obs=[('local_primary_allstage',-.395,.979,1.329),('remote_allstage',-2.107,.447,1.545),('remote_recovery_coil_vs_helix',-2.116,.6215,1.689),('local_recovery_coil_vs_helix',-1.606,3.439,1.565)]
for name,dd,s1,s2 in obs:
    sp=np.sqrt((s1*s1+s2*s2)/2); d=dd/sp; n=3
    while n<5000 and power(abs(d),n)<.80: n+=1
    print(name,'d',round(float(d),3),'n/group80%',n,'pooledSD',round(float(sp),3))
