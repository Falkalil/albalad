import json
from core import *
import mods
OUT='../b5/t/';P={}
for st in 'ABC':
    L=[mods.module(st,k) for k in range(8)];mods.atlas(L,4,3.6,'m'+st)
    for k,m in enumerate(L):P[st+str(k)]=pack(smooth(bake(m,.9,40,1.3,False),30),0,(0,0),.42)
L=[mods.ground(k) for k in range(4)];mods.atlas(L,4,4.2,'mG')
for k,m in enumerate(L):P['G'+str(k)]=pack(smooth(bake(m,.9,40,1.3,False),30),0,(0,0),.42)
json.dump(P,open(OUT+'mods.json','w'),separators=(',',':'));print({k:sum(len(g['i']) for g in v['g'])//8 for k,v in P.items()},len(json.dumps(P))//1024,'KB')
