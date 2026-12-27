
import json
from rig import *;import sit,runk
def dijkd(s):
    w=s.J['wR'];u=s.J['tR']-w;u=u/np.linalg.norm(u);return (s.r-w)@u-.03
for k,v in(('red',0),('white',1),('bare',0),('old',1),('casual',2)):
    s,P=sit.sit(k,v);save(s,'s'+k,np.concatenate([P[:1],P]),[[1,1,1],[24,[10.5,12,9.5,13,11,12][['red','white','bare','old','casual','abaya'].index(k)],0]],hand=np.round((P[:,(s.W['fR']>.85)&(dijkd(s)>.02)]).mean(1),3).ravel().tolist())
for k in('boy','girl'):
    s,P,st=runk.run(k);n=sum(c[0] for c in s.d['ci'][:2]);save(s,k,np.concatenate([s.P[:n],P]),s.d['ci'][:2]+[[14,runk.c.T*runk.c.dt,st]])
