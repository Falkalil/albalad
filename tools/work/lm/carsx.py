"""خبز التظليل وتصدير السيارات للعبة"""
import json,base64,sys
from core import *;import core
from cars import *
def go(k,lod):
    bb=car(k,lod);m=M();W=np.array([f[3] for f in bb.F]);C=np.array([f[1] for f in bb.F])
    for P,mi,c,w in bb.F:m.F.append((P,0,lin(c),[(0,0,0)]*len(P),None))
    d=smooth(bake(m,1.1,72 if lod==0 else 32,9,True),38);co,n=d['co'],d['n'];fid=d['fid'];w=W[fid];cl=C[fid];ao=np.clip(d['ao'],0,1)
    whl=w>0;ao=np.where(whl,.35+.65*ao,ao);inn=(cl==12)|(cl==13);ao=np.where(inn,np.clip(.30+.62*(d['co'][:,2]-T[k]['sill']-.3)/(T[k]['H']-T[k]['sill']-.3),.25,1),ao);pt=(cl==0)&(d['co'][:,2]>.42)&(n[:,2]>-.35);ao=np.where(pt,np.maximum(ao,.80),ao);c=np.sqrt(np.clip(d['col'],0,1));P=np.stack([co[:,0],co[:,2],-co[:,1]],1);N=np.stack([n[:,0],n[:,2],-n[:,1]],1)
    raw=np.concatenate([np.round(P*8000),np.round(N*127),np.round(c*255),np.round(np.sqrt(ao)*255)[:,None],cl[:,None],w[:,None]],1).astype('i8');u,i=np.unique(raw,axis=0,return_inverse=True);i=i.ravel().reshape(-1,3);ok=(i[:,0]!=i[:,1])&(i[:,1]!=i[:,2])&(i[:,0]!=i[:,2]);i=i[ok]
    # ترتيب حسب الظهور
    _,f=np.unique(i.ravel(),return_index=True);o=i.ravel()[np.sort(f)];inv=np.empty(len(u),int);inv[o]=np.arange(len(o));u=u[o];i=inv[i];assert len(u)<65536;b6=lambda a:base64.b64encode(a.tobytes()).decode();print(k,lod,len(u),len(i),flush=True)
    # فروق متتالية كي ينضغط أكثر
    p=np.diff(u[:,:3],axis=0,prepend=0).astype('<i2').T.copy();x=np.diff(i.ravel(),prepend=0).astype('<i2')
    return dict(N=len(u),p=b6(p),n=b6(u[:,3:6].astype('i1').T.copy()),c=b6(u[:,6:10].astype('u1').T.copy()),m=b6(u[:,10:12].astype('u1').T.copy()),i=b6(x))
if __name__=='__main__':
    O={};ks=sys.argv[1:] or list(T)
    for k in ks:t=T[k];O[k]=dict(ax=list(t['ax']),R=t['R'],L=t['L'],W=t['W'],hi=go(k,0),lo=go(k,1))
    json.dump(O,open('/home/claude/work/b6/t/cars.json','w'));import gzip;print(len(gzip.compress(open('/home/claude/work/b6/t/cars.json','rb').read()))/1e6)
