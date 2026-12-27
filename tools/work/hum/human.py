import numpy as np,math
from mh import *
BM,B=pack('base.pack');TM,TD=pack('targets.pack')
V0=B['positions'].reshape(-1,3).astype(float);FV=B['faceVerts'].reshape(-1,4);bones=BM['bones'];BI={b['name']:i for i,b in enumerate(bones)}
order=[];
def visit(i):
    if i in order:return
    p=bones[i]['parent']
    if p:visit(BI[p])
    order.append(i)
for i in range(len(bones)):visit(i)
dx=(TD['xlo'].astype(np.uint16)|(TD['xhi'].astype(np.uint16)<<8)).view(np.int16);dy=(TD['ylo'].astype(np.uint16)|(TD['yhi'].astype(np.uint16)<<8)).view(np.int16);dz=(TD['zlo'].astype(np.uint16)|(TD['zhi'].astype(np.uint16)<<8)).view(np.int16)
def tgt(V,n,w):
    s,c,k=TM['targets'][n];np.add.at(V,TD['idx'][s:s+c].astype(int),np.stack([dx[s:s+c],dy[s:s+c],dz[s:s+c]],1)*k*w)
W=np.zeros((len(V0),len(bones)),np.float32)
for v in range(len(V0)):
    a,b=B['wOff'][v],B['wOff'][v+1];np.add.at(W[v],B['wBone'][a:b],B['wVal'][a:b])
W/=np.maximum(W.sum(1,keepdims=True),1e-6)
def body(sex='male',age='young',eth='caucasian',weight=0,muscle='averagemuscle',height=0,extra=()):
    V=V0.copy();
    tgt(V,f'macrodetails/{eth}-{sex}-{age}',1)
    u=f'macrodetails/universal-{sex}-{age}-{muscle}-'
    ws=[('averageweight',1-abs(weight)),('maxweight' if weight>0 else 'minweight',abs(weight))]
    for k,w in ws:
        if w and u+k in TM['targets']:tgt(V,u+k,w)
        if height:
            n=f"macrodetails/height/{sex}-{age}-{muscle}-{k}-{'max' if height>0 else 'min'}height"
            if n in TM['targets'] and w:tgt(V,n,w*abs(height))
    for n,w in extra:tgt(V,n,w)
    V[1]=V[4865]+V0[1]-V0[4865]
    return V
def proxy(V,f):
    m,a=pack(f'proxies/{f}.pack');r=a['refs'].reshape(-1,3);w=a['weights'].reshape(-1,3);o=a['offsets'].reshape(-1,3)
    s=np.array([abs(V[p,i]-V[q,i])/d for i,(p,q,d) in enumerate([m['scale'][0],m['scale'][1],m['scale'][2]])]) if m.get('scale') else np.ones(3)
    P=(V[r]*w[:,:,None]).sum(1)+o*s;WW=(W[r]*w[:,:,None]).sum(1);WW/=np.maximum(WW.sum(1,keepdims=True),1e-6)
    return dict(P=P,W=WW,F=a['faceVerts'].reshape(-1,4) if (a['faceSizes']==4).all() else None,fs=a['faceSizes'],fv=a['faceVerts'],fu=a['faceUVs'],uv=a['uvs'].reshape(-1,2),m=m,dele=a['deleteVerts'])
def joints(V):return {k:V[v].mean(0) for k,v in BM['joints'].items()}
def rot(ax,deg):
    a=math.radians(deg);c,s=math.cos(a),math.sin(a);return np.array({'x':[[1,0,0],[0,c,-s],[0,s,c]],'y':[[c,0,s],[0,1,0],[-s,0,c]],'z':[[c,-s,0],[s,c,0],[0,0,1]]}[ax],float)
def pose(J,R,root=np.eye(4)):
    G=[None]*len(bones)
    for i in order:
        b=bones[i];h=J[b['head']];L=np.eye(4);r=R.get(b['name'])
        if r is not None:L[:3,:3]=r;L[:3,3]=h-r@h
        G[i]=(G[BI[b['parent']]] if b['parent'] else root)@L
    return np.array(G)
def skin(P,WW,G):
    H=np.c_[P,np.ones(len(P))];M=np.tensordot(WW,G,(1,0));return np.einsum('nij,nj->ni',M[:,:3,:],H)
def per(tab,p):
    xs=np.array([a for a,_ in tab]);ys=np.array([b for _,b in tab]);X=np.r_[xs-1,xs,xs+1];Y=np.r_[ys,ys,ys];p%=1;i=np.searchsorted(X,p)-1;x0,x1=X[i],X[i+1];t=(p-x0)/(x1-x0)
    m0=(Y[i+1]-Y[i-1])/(X[i+1]-X[i-1])*(x1-x0);m1=(Y[i+2]-Y[i])/(X[i+2]-X[i])*(x1-x0);return (2*t**3-3*t*t+1)*Y[i]+(t**3-2*t*t+t)*m0+(-2*t**3+3*t*t)*Y[i+1]+(t**3-t*t)*m1
HIP=[(0,24),(.12,20),(.3,4),(.5,-11),(.6,-6),(.72,14),(.85,27)];KNEE=[(0,4),(.13,17),(.3,7),(.42,6),(.52,20),(.62,42),(.72,60),(.84,36),(.94,6)];ANK=[(0,0),(.08,-7),(.3,6),(.45,11),(.6,-17),(.74,-2),(.88,2)]
def gait(J,p,walk=1.,sex='male',swing=1.):
    R={};run=walk>1.5;amp=1. if run else walk;hx=1.75 if run else 1.17;kx=1.55 if run else 1.
    arm=J['upperarm01.L____head']-J['lowerarm01.L____head'];out=math.degrees(math.atan2(abs(arm[0]),abs(arm[1])))
    side={'L':1,'R':-1}
    R['root']=rot('y',4*math.sin(2*math.pi*p)*amp)@rot('z',2.2*math.sin(2*math.pi*p)*amp)
    R['spine03']=rot('x',11 if run else 2)@rot('y',-5*math.sin(2*math.pi*p)*amp);R['neck01']=rot('x',2);R['head']=rot('y',2*math.sin(2*math.pi*p+1)*amp)@rot('x',-2)
    for s,o in(('L',0),('R',.5)):
        q=p+o;sg=side[s]
        h=per(HIP,q)*hx*amp+(6 if run else 0);k=per(KNEE,q)*kx*amp+(1-amp)*2+(6 if run else 0);a=per(ANK,q)*amp
        R[f'upperleg01.{s}']=rot('x',-h);R[f'lowerleg01.{s}']=rot('x',k);R[f'foot.{s}']=rot('x',-(a))@np.eye(3)
        # الذراع عكس الساق
        f=-(34 if run else 19)*math.cos(2*math.pi*q+.25)*amp*swing+3
        R[f'clavicle.{s}']=rot('z',0);R[f'upperarm01.{s}']=rot('x',-f)@rot('z',-sg*(out-9)*.0+sg*0)
        e=68 if run else (16+12*max(0,-math.cos(2*math.pi*q+.25)))*(.5+.5*amp)
        R[f'lowerarm01.{s}']=rot('x',-e);R[f'wrist.{s}']=rot('y',0)
        for f1 in range(2,6):
            for g in(1,2):R[f'finger{f1}-{g}.{s}']=rot('z',-sg*0)@rot('x',-20)
    return R
