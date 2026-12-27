from human import *
from PIL import Image,ImageDraw,ImageFilter
import sys
T=A+'textures/';rng=np.random.default_rng(5)
SPX=(.5,.16,1.,1.)   # قصّ خامة الجلد (الرأس واليدان والقدمان)
def smooth(P,F,n,k=.5,fix=None):
    N=len(P);e=np.concatenate([F[:,[i,(i+1)%F.shape[1]]] for i in range(F.shape[1])]);e=np.unique(np.sort(e,1),axis=0);d=np.bincount(e.ravel(),minlength=N).clip(1)
    for _ in range(n):
        S=np.zeros_like(P)
        for c in range(P.shape[1]):S[:,c]=np.bincount(e[:,0],P[e[:,1],c],N)+np.bincount(e[:,1],P[e[:,0],c],N)
        Q=P+(S/d[:,None]-P)*k
        P=Q if fix is None else np.where(fix[:,None],P,Q)
    return P
def normals(P,F):
    n=np.zeros_like(P);a,b,c=P[F[:,0]],P[F[:,1]],P[F[:,2]];m=np.cross(b-a,c-a)
    if F.shape[1]==4:m=m+np.cross(c-a,P[F[:,3]]-a)
    for i in range(F.shape[1]):
        for k in range(3):n[:,k]+=np.bincount(F[:,i],m[:,k],len(P))
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9)
def bw(names):return W[:,[BI[n] for n in BI if any(n.startswith(k) for k in names)]].sum(1)
wHead=bw(['head','jaw','eye','levator','oculi','orbic','oris','risor','special','tempor','tongue']);wNeck=bw(['neck']);wHand=bw(['wrist','finger','metacarp']);wArm=bw(['upperarm','lowerarm']);wLeg=bw(['upperleg','lowerleg','pelvis','foot','toe']);wFoot=bw(['foot','toe']);wTorso=bw(['spine','clav','shoulder','breast','root','pelvis'])
def sub(Fsel,P,WW,uvi=None,uv=None):
    ids=np.unique(Fsel);mp=-np.ones(len(P),int);mp[ids]=np.arange(len(ids));return ids,mp[Fsel]
def corner_split(F,FU,uv):
    key=np.stack([F.ravel(),FU.ravel()],1);u,inv=np.unique(key,axis=0,return_inverse=True);return u[:,0],uv[u[:,1]],inv.reshape(F.shape)
def axis(a,deg):
    a=a/np.linalg.norm(a);t=math.radians(deg);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def band(V,y,w):
    while True:
        b=V[abs(V[:,1]-y)<w]
        if len(b)>8:return b[:,[0,2]]
        w*=1.5
def hullradius(pts,c,th):
    """نصف قطر الغلاف المحدب حول المركز لكل زاوية"""
    ph=np.linspace(0,2*np.pi,72,endpoint=False);D=np.stack([np.sin(ph),np.cos(ph)],1);h=((pts-c)@D.T).max(0)
    dlt=np.cos(ph[None]-th[:,None]);r=np.where(dlt>.08,h[None]/np.maximum(dlt,.08),1e9).min(1);return r
sys.path.insert(0,'/home/claude/work/mo')
import mocap as MO
def align(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=a@b;s=np.linalg.norm(v)
    return np.eye(3) if s<1e-6 else axis(v,math.degrees(math.atan2(s,c)))
CL={}
def clips(spec):
    """المشي والوقوف والجري من تسجيلات حقيقية. تُعاد أسماء الإطارات وأزمنتها"""
    n=spec['mo'];NW,NI,NR=spec['nf'];r=[]
    w=MO.Clip(n[0]).cycle(.8,1.5);r.append((w,NW,w.T*w.dt))
    i=MO.Clip(n[1],(60,1000) if n[1]=='82_08' else (5,900));i.cycle(4.4,6.2);r.append((i,NI,i.T*i.dt))
    if NR and spec.get('talk'):q=MO.Clip(n[2],spec['talk']).cycle(3.6,5.2);r.append((q,NR,q.T*q.dt))
    elif NR:q=MO.Clip(n[2]).cycle(.6,.95);r.append((q,NR,q.T*q.dt))
    return r
def retarget(J,cl,spec):
    out=[];leg=np.linalg.norm(J['upperleg01.L____head']-J['lowerleg01.L____head'])+np.linalg.norm(J['lowerleg01.L____head']-J['foot.L____head']);info=[]
    hipY=.5*(J['upperleg01.L____head']+J['upperleg01.R____head'])[1]
    for ci,(c,N,T) in enumerate(cl):
        D,pos=c.sample(N);S=leg/c.leg;ix=c.ix;P0=c.P0;d0=lambda a,b:P0[ix[b]]-P0[ix[a]];Al={}
        hip0=.5*(P0[ix['LeftUpLeg']]+P0[ix['RightUpLeg']])[1]-P0[ix['Hips']][1]
        for sd,L in(('L','Left'),('R','Right')):
            j=lambda n:J[n+'.'+sd+'____head']
            Al['upperleg01.'+sd]=(L+'UpLeg',align(j('lowerleg01')-j('upperleg01'),d0(L+'UpLeg',L+'Leg')));Al['lowerleg01.'+sd]=(L+'Leg',align(j('foot')-j('lowerleg01'),d0(L+'Leg',L+'Foot')));Al['foot.'+sd]=(L+'Foot',np.eye(3))
            Al['upperarm01.'+sd]=(L+'Arm',align(j('lowerarm01')-j('upperarm01'),d0(L+'Arm',L+'ForeArm')));Al['lowerarm01.'+sd]=(L+'ForeArm',align(j('wrist')-j('lowerarm01'),d0(L+'ForeArm',L+'Hand')))
        for b,s in(('root','Hips'),('spine05','LowerBack'),('spine03','Spine'),('spine01','Spine1'),('neck01','Neck'),('head','Head')):Al[b]=(s,np.eye(3))
        sway=np.eye(3);TK=ci==2 and bool(spec.get('talk'));
        if ci==1:IDL=(D[0],ix)
        for f in range(N):
            Q=[None]*len(bones);R={}
            for i in order:
                b=bones[i];p=Q[BI[b['parent']]] if b['parent'] else np.eye(3);nm=b['name']
                if nm in Al:
                    s,A=Al[nm];q=D[f][ix[s]]@A
                    if TK and ('arm0' in nm or nm=='head'):ka=.62 if spec['sex']=='male' else .22;q=MO.ortho(ka*q+(1-ka)*IDL[0][IDL[1][s]]@A)
                    if nm in('head','neck01'):k=.45;h=D[f][ix['Hips']];fl=rot('y',math.degrees(math.atan2(h[0,2],h[2,2]))*.0);q=MO.ortho((1-k)*q+k*fl)
                    if nm in('spine05','spine03','spine01') and spec.get('stoop'):q=rot('x',spec['stoop']*{'spine05':.3,'spine03':.7,'spine01':1.}[nm])@q
                    if nm.startswith('upperarm'):q=rot('z',(1 if nm.endswith('L') else -1)*spec.get('abd',3))@q
                    Q[i]=q;R[nm]=p.T@q
                else:
                    Q[i]=p
                    if nm.startswith('finger') and nm[6] in '2345' and nm[8] in '123':R[nm]=rot('x',-(9+4*int(nm[6])));Q[i]=p@R[nm]
                    if nm.startswith('finger1') and nm[8] in '23':R[nm]=rot('x',-8);Q[i]=p@R[nm]
            G=pose(J,R);h=.5*((G[BI['upperleg01.L']]@np.r_[J['upperleg01.L____head'],1])+(G[BI['upperleg01.R']]@np.r_[J['upperleg01.R____head'],1]))[:3]
            t=pos[f]*S;tr=np.eye(4);root0=(G[BI['root']]@np.r_[J['root____head'],1])[:3];tr[:3,3]=[t[0]-root0[0]+J['root____head'][0],t[1]-root0[1],t[2]-root0[2]+J['root____head'][2]];out.append((ci,np.array([tr@g for g in G])))
        info.append(dict(n=N,T=T,stride=float(c.dist*S*.1)))
    return out,info
def make(spec,frames):
    sex=spec['sex'];V=body(sex,spec.get('age','young'),spec.get('eth','caucasian'),spec.get('weight',0),'averagemuscle',spec.get('height',0),spec.get('extra',()))
    J=joints(V)
    if spec.get('scan') or spec.get('id') is not None:
        import face;spec['Vp']=face.shape(V,J,FV,None,wHead,1.);spec['Jp']=J
        V=face.shape_ict(V,J,FV,wHead,spec['id'],spec.get('idk',1.),spec.get('ida',.95),spec.get('idm')) if spec.get('id') is not None else face.shape(V,J,FV,None,wHead,spec['scan']);J=joints(V)
    # وضعية راحة جديدة والذراعان إلى أسفل
    spec['V0']=V.copy();spec['J0']=J
    arm=J['upperarm01.L____head']-J['lowerarm01.L____head'];out=math.degrees(math.atan2(abs(arm[0]),abs(arm[1])));fa=J['lowerarm01.L____head']-J['wrist.L____head'];fwd=math.degrees(math.atan2(-fa[2],fa[1]))
    R0={}
    for sd,sg in(('L',1),('R',-1)):R0['shoulder01.'+sd]=rot('z',-sg*(out-9)*.18);R0['upperarm01.'+sd]=rot('z',-sg*(out-9)*.82);R0['lowerarm01.'+sd]=rot('x',fwd*.6);R0['lowerarm02.'+sd]=np.eye(3)
    J1={k:v for k,v in J.items()}
    for sd in 'LR':
        Gt=pose(J,R0);f=lambda n:(Gt[BI[n]]@np.r_[J[n+'____head'],1])[:3]
        ax=f('wrist.'+sd)-f('lowerarm01.'+sd);ax/=np.linalg.norm(ax);t=f('finger1-1.'+sd)-f('finger5-1.'+sd);t-=ax*(t@ax);t/=np.linalg.norm(t);g=np.array([(-.25 if sd=='L' else .25),0,1.]);g-=ax*(g@ax);g/=np.linalg.norm(g)
        an=math.degrees(math.atan2(np.cross(t,g)@ax,t@g));Rp=Gt[BI['lowerarm02.'+sd]][:3,:3];R0['lowerarm02.'+sd]=Rp.T@axis(ax,an)@Rp
    G0=pose(J,R0);V=skin(V,np.where(W.sum(1,keepdims=True)>0,W,0),G0)+0*V;J=joints(V);N=normals(V[:13380],FV);robe=spec['robe'];ease=spec.get('ease',.26)
    parts=[]
    # الجلد
    head=(wHead+wNeck)>.4;keep=(head|(wHand>.35));
    if robe:keep|=(wFoot>.3)|((bw(['lowerleg'])>.15)&bool(spec.get('saudi')))
    else:keep|=(bw(['lowerarm']+(['upperarm02'] if spec.get('short') else []))>(.35 if spec.get('short') else .55))
    fs=keep[FV].all(1)
    if spec.get('saudi'):
        lg=(bw(['lowerleg','upperleg'])>.6)&(V[:,1]>J['foot.L____head'][1]+.95)&(V[:,1]<J['lowerleg01.L____head'][1]+1.7);skl=(bw(['lowerleg'])>.4)&((V[:,1]>J['foot.L____head'][1]+1.25) if spec.get('sandal') else True);fl_=lg[FV].all(1);fs_=fs&~skl[FV].any(1);fs=fs_;ii=np.unique(FV[fl_]);mm=-np.ones(len(V),int);mm[ii]=np.arange(len(ii));parts.append(dict(n='sirwal',P=V[ii]+N[ii]*.10,W=W[ii],F=mm[FV[fl_]],uv=np.tile([.60,.3],(len(ii),1)),part='cloth',dec=1))
    if spec.get('shoes'):fs&=~(wFoot>.3)[FV].any(1)
    ids,uvs,F=corner_split(FV[fs],B['faceUVs'].reshape(-1,4)[fs],B['uvs'].reshape(-1,2));parts.append(dict(n='skin',P=V[ids]-(N[ids]*(.17*np.clip(bw(['lowerleg'])[ids]*1.5,0,1))[:,None] if robe else 0),W=W[ids],F=F,uv=uvs,part='skin',dec=spec.get('dskin',1)))
    e=proxy(V,'eyes_low-poly');e['P'];i,u,F=corner_split(e['fv'].reshape(-1,4),e['fu'].reshape(-1,4),e['uv']);parts.append(dict(n='eyes',P=e['P'][i],W=e['W'][i],F=F,uv=u,part='eyes',dec=1))
    for k in spec.get('prox',[]):
        q=proxy(V,k['f']);fv=q['fv'].reshape(-1,4);fu=q['fu'].reshape(-1,4)
        i,u,F=corner_split(fv,fu,q['uv']);parts.append(dict(n=k['f'],P=q['P'][i],W=q['W'][i],F=F,uv=u,part=k['part'],dec=k.get('dec',1),two=k.get('two',False)))
    # القميص العلوي للثوب/العباءة
    if robe:
        ny=J['neck01____head'][1];col=J['neck02____head'][1]
        tor=((wTorso+wArm)>.45)&(V[:len(wTorso),1]>J['spine05____head'][1]-.6)&(wHand<.6);tor|=(wNeck>.2)&(V[:,1]<col+.12)
        tor[13380:]=False;f=tor[FV].all(1);ids=np.unique(FV[f]);mp=-np.ones(len(V),int);mp[ids]=np.arange(len(ids));F=mp[FV[f]];P=V[ids].copy();n=N[ids]
        armw=wArm[ids];nk=wNeck[ids];wr=np.clip(1-np.linalg.norm(V[ids]-np.where(V[ids][:,:1]>0,J['wrist.L____head'],J['wrist.R____head']),axis=1)/3.2,0,1)
        off=.13+armw*(.14+spec.get('sleeve',.12)*wr)+.05*(1-nk);off=np.where(nk>.3,.09,off);dw=np.linalg.norm(V[ids]-np.where(V[ids][:,:1]>0,J['wrist.L____head'],J['wrist.R____head']),axis=1);off=np.where((dw<1.35)&(armw>.3),.05+(off-.05)*np.clip((dw-.7)/.6,0,1),off) if spec.get('saudi') else off
        P=P+n*off[:,None];P=smooth(P,F,spec.get('sm',26),.5,fix=(nk>.45));tm=(armw<.3)&(nk<.3);P=smooth(P,F,spec.get('st',140 if sex=='male' else 40),.5,fix=~tm);wd=smooth(W[ids].astype(float)[:, W[ids].sum(0)>1e-4],F,3,.5);ww=np.zeros((len(ids),W.shape[1]));ww[:,W[ids].sum(0)>1e-4]=wd
        fr=normals(P,F)[:,2]>=-.05
        # خامة إسقاطية: أمام/خلف
        u=np.where(fr,.25+P[:,0]/4/2.6,.75-P[:,0]/4/2.6);y=(P[:,1]-(-1))/7.2
        parts.append(dict(n='shirt',P=P,W=ww,F=F,uv=np.stack([u,1-y],1),part='cloth',dec=spec.get('dshirt',1),two=True))
    if spec.get('elder'):parts+=elder(V,J,N,spec,parts)
    if spec.get('saudi'):parts+=tailor(V,J,N,spec)
    if spec.get('sandal'):parts+=sandals(V,J,spec)
    # غطاء الرأس
    if spec.get('drape') and spec['drape']!='tri':parts.append(drape(V,J,N,spec,parts))
    if spec.get('agal'):
        hv=V[:13380][wHead[:13380]>.6];top=hv[:,1].max();c=np.array([0,hv[:,2].mean()-.05])
        for j,yy in enumerate((top-.42,top-.29)):
            th=np.linspace(0,2*np.pi,28,endpoint=False);b=band(hv,yy,.18);r=hullradius(b,c,th)+.17-j*.03
            g=[];
            for a in range(6):
                q=2*np.pi*a/6;rr=r+.065*np.cos(q);g.append(np.stack([c[0]+np.sin(th)*rr,np.full(28,yy+.065*np.sin(q))+.10*np.cos(th),c[1]+np.cos(th)*rr],1))
            P=np.stack(g,1).reshape(-1,3);F=[[t*6+a,((t+1)%28)*6+a,((t+1)%28)*6+(a+1)%6,t*6+(a+1)%6] for t in range(28) for a in range(6)]
            ww=np.zeros((len(P),W.shape[1]));ww[:,BI['head']]=1;parts.append(dict(n='agal',P=P,W=ww,F=np.array(F),uv=np.full((len(P),2),.5),part='dark',dec=1))
    if spec.get('cap'):
        ye=J['eye.L____head'][1];cv_=(V[:13380,1]>ye+.52+.16*np.clip(.6-V[:13380,2],0,1)*0)&(wHead[:13380]>.6);cf=cv_[FV].all(1);ii=np.unique(FV[cf]);mm=-np.ones(len(V),int);mm[ii]=np.arange(len(ii));parts.append(dict(n='cap',P=V[ii]+N[ii]*.15,W=W[ii],F=mm[FV[cf]],uv=np.full((len(ii),2),.62)+np.stack([V[ii,0]*.03,V[ii,2]*.03],1),part='cloth',dec=1))
    # الوضعيات
    out=[[] for _ in parts];ske=[]
    global INFO;RT_,INFO=retarget(J,clips(spec),spec);VBs=[skin(V[:13380],W[:13380],G) for _,G in RT_];mn=np.array([v[:,1].min() for v in VBs]);cid=np.array([c for c,_ in RT_]);GY=[np.quantile(mn[cid==c],.5 if c<2 else .12) for c in range(len(INFO))];frames=[(0,c) for c in cid]
    for (ci_,G),vb in zip(RT_,VBs):
        gy=GY[ci_]-(.17 if spec.get('sandal') else .10)
        for k,q in enumerate(parts):
            x=skin(q['P'],q['W'],G);x[:,1]-=gy;out[k].append(x)
        vb[:,1]-=gy;ske.append((vb,G,[out[k][-1] for k,q in enumerate(parts) if q['n']=='shirt'],gy))
    global SKE;SKE=np.array([a[0] for a in ske])
    if robe:
        global PARTS;PARTS=parts;s=skirt(V,J,ske,spec,frames);parts.append(s);out.append(list(s['frames']))
    for q,o in zip(parts,out):q['frames']=np.array(o)
    return parts,V,J
def tube(path,rad,n=7,closed=False):
    P=[];m=len(path);path=np.array(path,float)
    for i in range(m):
        a=path[(i-1)%m if closed else max(i-1,0)];b=path[(i+1)%m if closed else min(i+1,m-1)];t=b-a;t/=np.linalg.norm(t);h=np.array([0,1,0]) if abs(t[1])<.8 else np.array([0,0,1.]);u=np.cross(t,h);u/=np.linalg.norm(u);w=np.cross(t,u);q=np.linspace(0,2*np.pi,n,endpoint=False);P.append(path[i]+rad*(np.cos(q)[:,None]*u+np.sin(q)[:,None]*w))
    F=[[i*n+k,((i+1)%m)*n+k,((i+1)%m)*n+(k+1)%n,i*n+(k+1)%n] for i in range(m if closed else m-1) for k in range(n)];return np.concatenate(P),np.array(F)
def beardw(V,J):
    """كثافة اللحية على رؤوس الجلد: ذقن وعارضان وشارب"""
    h=V[:13380];mu=(J['oris05____tail']+J['oris01____tail'])/2;ye=J['eye.L____head'][1];x,y,z=h.T;my=mu[1];jaw=J['jaw____head']
    chin=np.clip((my-.02-y)/.10,0,1)*np.clip((z-(jaw[2]-.05))/.3,0,1)*np.clip((y-(my-.95))/.2,0,1)
    side=np.clip((abs(x)-.42)/.12,0,1)*np.clip((ye-.42-y)/.2,0,1)*np.clip((z-(jaw[2]-.2))/.2,0,1)*(y>my-.9)
    mus=np.clip((y-(my+.075))/.03,0,1)*np.clip((my+.27-y)/.05,0,1)*np.clip((.42-abs(x))/.1,0,1)*(z>mu[2]-.35)
    k=(wHead[:13380]+wNeck[:13380]>.8);return np.maximum(chin,side)*k,mus*k
def elder(V,J,N,spec,parts):
    r=np.random.default_rng(11);out=[];H=np.zeros(W.shape[1]);H[BI['head']]=1
    # شعر اللحية والشارب: خصلات رفيعة حقيقية
    w1,w2=beardw(V,J);h=V[:13380];mu=(J['oris05____tail']+J['oris01____tail'])/2;P=[];F=[];U=[];WW=[];NN=[];n=0
    for w,cnt,kind in((w1,9500,0),(w2,1500,1)):
        fw=w[FV].mean(1);ar=np.linalg.norm(np.cross(h[FV[:,1]]-h[FV[:,0]],h[FV[:,3]]-h[FV[:,0]]),axis=1)*fw;ch=r.choice(len(FV),cnt,p=ar/ar.sum())
        for f in ch:
            b=r.random(4)**1.5;b/=b.sum();p=(h[FV[f]]*b[:,None]).sum(0);nn=(N[FV[f]]*b[:,None]).sum(0);nn/=np.linalg.norm(nn);wt=(W[FV[f]]*b[:,None]).sum(0);sx=np.sign(p[0]) or 1
            if kind:L=r.uniform(.07,.15);d=np.array([sx*(.35+1.2*abs(p[0])),-.75,.25])+nn*.35
            else:
                ce=np.clip(1-abs(p[0])/.62,0,1);lo=np.clip((mu[1]-p[1])/.7,0,1);L=(.20+.46*ce*(.35+.65*lo))*r.uniform(.6,1.1);d=np.array([sx*.10*(1-ce)-p[0]*.25,-1.,.12+.25*ce])+nn*(.55-.15*lo)
            d=d/np.linalg.norm(d)+r.normal(0,.17,3);d/=np.linalg.norm(d);bend=np.array([-p[0]*.30,-.55 if not kind else -.2,.02])+r.normal(0,.55,3);wd=r.uniform(.0045,.0085)*(.8 if kind else 1);s=np.cross(d,nn+r.normal(0,.5,3));s/=np.linalg.norm(s)
            a0=p-nn*.03;a1=p+d*L*.5+bend*L*.185;a2=p+d*L+bend*L*.42;tone=np.clip(r.normal(.55,.15)+(.12 if lo_(kind,p,mu) else 0),.03,.97)
            P+=[a0-s*wd,a0+s*wd,a1+s*wd*.3,a2];F+=[[n,n+1,n+2,n+2],[n,n+2,n+3,n+3]];U+=[[tone,.05]]*2+[[tone,.5]]+[[tone,.96]];nv_=nn+np.array([0,.25,.15])+r.normal(0,.22,3);NN+=[nv_/np.linalg.norm(nv_)]*4;WW+=[H]*4;n+=4
    out.append(dict(n='beard',P=np.array(P),W=np.array(WW),F=np.array(F),uv=np.array(U),part='strand',dec=1,raw=True,rigid=True,NN=np.array(NN)))
    # النظارة
    ey=J['eye.L____head'];zf=h[(abs(h[:,0]-.33)<.2)&(abs(h[:,1]-ey[1])<.2)][:,2].max()+.13
    for sx in(1,-1):
        q=np.linspace(0,2*np.pi,30,endpoint=False);path=np.stack([sx*(.335+.262*np.sign(np.cos(q))*abs(np.cos(q))**.88),ey[1]-.035+.195*np.sign(np.sin(q))*abs(np.sin(q))**.88-.02*np.cos(q),zf-.055*np.clip(np.cos(q),0,1)**2],1);p,f=tube(path,.021,7,True);out.append(dict(n='gl',P=p,W=np.tile(H,(len(p),1)),F=f,uv=np.full((len(p),2),.5),part='dark',dec=1,raw=True))
        ear=h[(h[:,0]*sx>.72)&(abs(h[:,1]-ey[1])<.12)];ez=ear[:,2].min() if len(ear) else .4
        wx=lambda z:max(abs(h[(abs(h[:,1]-ey[1]-.03)<.09)&(abs(h[:,2]-z)<.10)][:,0]).max()+.035,.60) if z<1.25 else .64
        zs=np.linspace(zf-.06,.45,7);p,f=tube([[sx*(.605 if i==0 else wx(z)),ey[1]+.05-.012*i,z] for i,z in enumerate(zs)],.018,6);out.append(dict(n='gl',P=p,W=np.tile(H,(len(p),1)),F=f,uv=np.full((len(p),2),.5),part='dark',dec=1,raw=True))
    p,f=tube([[x,ey[1]+.05-1.6*x*x*0+.035*(1-(x/.075)**2),zf+.012] for x in np.linspace(-.075,.075,6)],.019,6);out.append(dict(n='gl',P=p,W=np.tile(H,(len(p),1)),F=f,uv=np.full((len(p),2),.5),part='dark',dec=1,raw=True))
    # ياقة قائمة وقلم في الجيب
    y0=J['neck01____head'][1]+.05;nk=h[(wNeck[:13380]>.4)];c=np.array([0,nk[:,2].mean()]);th=np.linspace(.10,2*np.pi-.10,40);g=[]
    for yy,o in((y0-.22,.13),(y0-.02,.10),(y0+.16,.09),(y0+.17,.05),(y0-.05,.04)):
        rr=hullradius(band(h[(wNeck[:13380]>.2)|(wHead[:13380]>.2)],yy,.12),c,th)+o;g.append(np.stack([np.sin(th)*rr,np.full(40,yy)+.10*(1-np.cos(th))/2,c[1]+np.cos(th)*rr],1))
    p=np.stack(g).reshape(-1,3);f=np.array([[a*40+i,a*40+i+1,(a+1)*40+i+1,(a+1)*40+i] for a in range(4) for i in range(39)]);ww=np.zeros((len(p),W.shape[1]));ww[:,BI['neck01']]=1;out.append(dict(n='collar',P=p,W=ww,F=f,uv=np.tile([.60,.3],(len(p),1)),part='cloth',dec=1,raw=True))
    sh=[q for q in parts if q['n']=='shirt'][0];fr=sh['P'][:,2]>0;return out

def details(parts,NW,hq=True):
    """جيب بارز وقلم وشريط أزرار، تُثبّت على سطح الثوب بعد المحاكاة"""
    q=[p for p in parts if p['n']=='skirt'][0];X=q['frames'];uv=q['uv'];nu=int(round(1/np.min(np.diff(np.unique(np.round(uv[:,0],5))))));uvv=np.unique(np.round(uv[:,1],5));nv=len(uvv)-1;ix={(int(round(a*nu))%nu,int(round(b*nv))):k for k,(a,b) in enumerate(uv)}
    Nn=np.array([normals(x,q['F']) for x in X]);wl=[ix[(a,b)] for a in range(nu) for b in range(nv+1)]
    G=X[:,wl].reshape(len(X),nu,nv+1,3);M=Nn[:,wl].reshape(len(X),nu,nv+1,3)
    # توحيد نواظم الدرزة الأمامية
    def at(A,u,v):
        a=(u%1)*nu;b=np.clip(v,0,1)*nv;i=np.floor(a).astype(int);j=np.minimum(np.floor(b).astype(int),nv-1);fa=(a-i)[None,:,None];fb=(b-j)[None,:,None];g=lambda p,r:A[:,p%nu,r];return (g(i,j)*(1-fa)+g(i+1,j)*fa)*(1-fb)+(g(i,j+1)*(1-fa)+g(i+1,j+1)*fa)*fb
    c=G[NW].mean(0).mean(0);out=[]
    def patch(us,vs,off,part,ed=.35):
        nU,nV=len(us),len(vs);UU,VV=np.meshgrid(us,vs);u,v=UU.ravel(),VV.ravel();n=at(M,u,v);n/=np.linalg.norm(n,axis=2,keepdims=True);s,t=np.meshgrid(np.linspace(0,1,nU),np.linspace(0,1,nV));e=np.where((s==0)|(s==1)|(t==0)|(t==1),ed,1).ravel()
        fr=at(G,u,v)+n*(off*e)[None,:,None];F=np.array([[a*nU+i,(a+1)*nU+i,(a+1)*nU+i+1,a*nU+i+1] for a in range(nV-1) for i in range(nU-1)]);out.append(dict(n=part,P=fr[NW],frames=fr,F=F,uv=np.stack([s,t],2).reshape(-1,2),part=part,dec=1,raw=True));return fr,n
    ed_=lambda a,b,n:np.r_[a,np.linspace(a+(b-a)*.03,b-(b-a)*.03,n),b]
    patch(ed_(.034,.108,11 if hq else 3),ed_(.078,.152,9 if hq else 3),.045,'pocket');patch(ed_(-.0155,.0155,3 if hq else 2),ed_(.006,.42,44 if hq else 14),.035,'placket')
    if not hq:return out
    for b in range(9):
        v0=.030+b*.044;a=np.linspace(0,2*np.pi,14,endpoint=False);us=[0.];vs=[v0];of=[.062]
        for rr,o in((.045,.062),(.062,.072),(.074,.060),(.076,.036)):us+=list(rr*np.cos(a)/8.6);vs+=list(v0+rr*np.sin(a)/12.4);of+=[o]*14
        us=np.array(us);vs=np.array(vs);n=at(M,us,vs);n/=np.linalg.norm(n,axis=2,keepdims=True);fr=at(G,us,vs)+n*np.array(of)[None,:,None];Fb=[[0,1+i,1+(i+1)%14,1+(i+1)%14] for i in range(14)]+[[1+k*14+i,1+(k+1)*14+i,1+(k+1)*14+(i+1)%14,1+k*14+(i+1)%14] for k in range(3) for i in range(14)]
        out.append(dict(n='btn',P=fr[NW],frames=fr,F=np.array(Fb)[:,::-1],uv=np.full((len(us),2),.5),part='btn',dec=1,raw=True))
    # قلم ذهبي في طرف الجيب
    u=np.full(4,.046);v=np.array([.062,.070,.084,.108]);p=at(G,u,v);n=at(M,u,v);n/=np.linalg.norm(n,axis=2,keepdims=True);fr=[];
    for f in range(len(X)):P_,F_=tube(p[f]+n[f]*.058,.024,7);fr.append(P_)
    fr=np.array(fr);out.append(dict(n='pen',P=fr[NW],frames=fr,F=F_,uv=np.full((fr.shape[1],2),.5),part='gold',dec=1,raw=True));return out
def tailor(V,J,N,spec):
    """كبك الكم: أسطوانة قماش مقوّاة حول المعصم بحافة مزدوجة وزر"""
    out=[];h=V[:13380]
    for sd,sx in(('L',1),('R',-1)):
        a=J['lowerarm01.'+sd+'____head'];b=J['wrist.'+sd+'____head'];ax=(b-a)/np.linalg.norm(b-a);u=np.cross(ax,[0,0,1.]);u/=np.linalg.norm(u);w=np.cross(ax,u);n=28 if spec.get('hq') else 14;q=np.linspace(0,2*np.pi,n,endpoint=False);sel=h[(wArm[:13380]+wHand[:13380]>.6)&(h[:,0]*sx>0)];rel=sel-b;t=rel@ax;rows=[]
        for tt,o in((-.86,.055),(-.84,.085),(-.45,.10),(-.06,.10),(.02,.10),(.03,.08),(-.10,.045)):
            k=abs(t-min(tt,-.02))<.22;R_=rel[k];x,y=R_@u,R_@w;r=(np.cos(q)[:,None]*x+np.sin(q)[:,None]*y).max(1);r=.5*r+.5*r.mean();rows.append(b+ax*tt+(np.cos(q)*(r+o))[:,None]*u+(np.sin(q)*(r+o))[:,None]*w)
        m=len(rows);P=np.concatenate(rows);P=np.concatenate([P,P.reshape(m,n,3)[:,0]]);id_=lambda i,k:i*n+k if k<n else m*n+i;F=np.array([[id_(i,k),id_(i,k+1),id_(i+1,k+1),id_(i+1,k)] for i in range(m-1) for k in range(n)]);uv=np.zeros((len(P),2));vv=[0,.03,.45,.9,.98,1,.9]
        for i in range(m):
            for k in range(n+1):uv[id_(i,k)]=[k/n,vv[i]]
        ww=np.zeros((len(P),W.shape[1]));ww[:,BI['lowerarm02.'+sd]]=1;out.append(dict(n='cuff',P=P,W=ww,F=F if sx>0 else F[:,::-1],uv=uv,part='cuff',dec=1,raw=True))
    return out
def sandals(V,J,spec):
    """نعال جلدية: نعل سميك وسير عريض وسير للإصبع"""
    out=[];h=V[:13380];hq=spec.get('hq')
    for sd,sx in(('L',1),('R',-1)):
        k=(wFoot[:13380]>.35)&(h[:,0]*sx>0);f=h[k];Wf=W[:13380][k];y0=np.quantile(f[:,1],.01);lo=f[f[:,1]<y0+.35];near=lambda P:Wf[((P[:,None]-lo_f[None])**2).sum(2).argmin(1)];lo_f=f
        zs=np.linspace(lo[:,2].min()-.05,lo[:,2].max()+.09,15 if hq else 9);L_=[];R_=[]
        for z in zs:
            b=lo[abs(lo[:,2]-np.clip(z,lo[:,2].min()+.12,lo[:,2].max()-.14))<.20];e=np.clip(min(z-zs[0],zs[-1]-z)/.32,0,1);e=math.sqrt(1-(1-e)**2);c=(b[:,0].min()+b[:,0].max())/2;hw=(b[:,0].max()-b[:,0].min())/2+.05;L_.append([c-hw*max(e,.12),z]);R_.append([c+hw*max(e,.12),z])
        O=np.array(L_+R_[::-1]);n=len(O);c=O.mean(0);P=[];
        for yy,s in((y0-.17,.955),(y0-.13,1.),(y0-.02,1.),(y0+.015,.965)):P.append(np.stack([c[0]+(O[:,0]-c[0])*s,np.full(n,yy),c[1]+(O[:,1]-c[1])*s],1))
        P=np.concatenate(P);F=[[a*n+i,a*n+(i+1)%n,(a+1)*n+(i+1)%n,(a+1)*n+i] for a in range(3) for i in range(n)];m=len(zs)
        for lv in(0,3):
            for i in range(m-1):F.append([lv*n+i,lv*n+i+1,lv*n+n-2-i,lv*n+n-1-i] if lv else [lv*n+i+1,lv*n+i,lv*n+n-1-i,lv*n+n-2-i])
        uv=np.where((np.arange(len(P))>=3*n)[:,None],[.75,.5],[.25,.5]).astype(float);W1=near(P)
        out.append(dict(n='sole',P=P,W=W1,F=np.array(F),uv=uv,part='leather',dec=1,raw=True))
        zf=lambda t:lo[:,2].min()+(lo[:,2].max()-lo[:,2].min())*t;rows=[];nq=13 if hq else 7
        for t,o in((.50,.03),(.505,.075),(.60,.085),(.70,.08),(.705,.03)):
            b=f[abs(f[:,2]-zf(t))<.16];cx=(b[:,0].min()+b[:,0].max())/2;cc=np.array([cx,y0+.02]);q=np.linspace(-.05,math.pi+.05,nq);d=np.stack([np.cos(q),np.sin(q)],1);r=((b[:,:2]-cc)@d.T).max(0);D=np.cos(q[:,None]-q[None]);r=np.where(D>.2,r[None]/np.maximum(D,.2),1e9).min(1);rows.append(np.stack([cc[0]+d[:,0]*(r+o),np.maximum(cc[1]+d[:,1]*(r+o),y0-.05),np.full(nq,zf(t))],1))
        P=np.concatenate(rows);F=np.array([[a*nq+i,a*nq+i+1,(a+1)*nq+i+1,(a+1)*nq+i] for a in range(4) for i in range(nq-1)]);uv=np.stack([np.tile(np.linspace(0,1,nq),5),np.repeat([0,.05,.5,.95,1],nq)],1);out.append(dict(n='strap',P=P,W=near(P),F=F,uv=uv,part='strap',dec=1,raw=True))
        top=lambda z,x:f[(abs(f[:,2]-z)<.12)&(abs(f[:,0]-x)<.12)][:,1];cx=(lo[:,0].min()+lo[:,0].max())/2;tx=cx-sx*.17;path=[]
        for t in(.90,.86,.80,.74,.68):
            z=zf(t);x=tx+(cx-tx)*np.clip((.90-t)/.22,0,1);yy=top(z,x);path.append([x,(yy.max() if len(yy) else y0+.3)+(.05 if t<.89 else -.16),z])
        P,F=tube(path,.045,7 if hq else 5);out.append(dict(n='toe',P=P,W=near(P),F=F,uv=np.full((len(P),2),.5),part='strap',dec=1,raw=True))
    return out
def lo_(k,p,mu):return p[1]<mu[1]-.25
def skirt(V,J,ske,spec,frames):
    nA=44;th=np.linspace(0,2*np.pi,nA,endpoint=False);use=(wArm+wHand)[:13380]<.25
    H=18.2;top=None;res=[]
    for vb,G,*_ in ske:
        top=(np.r_[J['upperarm01.L____head'],1]@G[BI['spine01']].T)[1]-0;break
    vb0=ske[0][0];ya=np.quantile(vb0[(wArm[:13380]>.8)][:,1],.98)-1.35;hem=spec.get('hem',.95);nH=20;ys=ya+(hem-ya)*(np.linspace(0,1,nH)**.95);UPF=(1.5*np.clip((np.cos(th)-.15)/.85,0,1)**1.1+.95*np.clip((-np.cos(th)-.42)/.58,0,1)**1.1)*(1. if spec.get('saudi') else 0);YS=ys[:,None]+UPF[None]*np.clip(1-np.linspace(0,1,nH)/.22,0,1)[:,None];Rf=[];Cf=[]
    for vb,G,sh,_ in ske:
        vv=vb[use];sm=[q for q in PARTS if q['n']=='shirt'][0];sel=sm['W'][:,[BI[n] for n in BI if 'arm0' in n]].sum(1)<.3;vv=np.r_[vv,sh[0][sel]];c=np.array([vv[(vv[:,1]>8)&(vv[:,1]<11)][:,0].mean(),vv[(vv[:,1]>8)&(vv[:,1]<11)][:,2].mean()]);rr=[]
        yg=np.linspace(hem-.2,ya+1.9,66);RG=np.array([hullradius(band(vv,y,.42),c,th) for y in yg]);rr=[[np.interp(YS[q,a],yg,RG[:,a]) for a in range(nA)] for q in range(nH)]
        Rf.append(rr);Cf.append(c)
    Rf=np.array(Rf);Cf=np.array(Cf);t=np.linspace(0,1,nH)
    ez=spec.get('ease',.26);R=Rf+.02+ez*np.clip(t*3,0,1)[None,:,None]
    fl=spec.get('flare',.22)
    for f in range(len(R)):
        for h in range(1,nH):R[f,h]=np.maximum(R[f,h],R[f,h-1]*(1-.022)-.01)   # القماش يتدلى من أبعد نقطة
    R+=fl*(np.clip((t-.35)/.65,0,1)**1.4)[None,:,None]
    k=np.array([.25,.5,.25])
    for _ in range(3):R=.25*np.roll(R,1,2)+.5*R+.25*np.roll(R,-1,2)
    n=INFO[0]['n'];w=R[:n]
    lag=np.clip((t-.3)/.7,0,1)[None,:,None]*.55
    w2=w.copy()
    for _ in range(2):w2=.5*w2+.5*np.roll(w2,1,0)
    R[:n]=np.maximum(w*(1-lag)+w2*lag,w-.015)
    if 0:
        w=R[n+1:].copy();w2=w.copy()
        for _ in range(2):w2=.5*w2+.5*np.roll(w2,1,0)
        R[n+1:]=np.maximum(w*(1-lag)+w2*lag,w-.015)
    ph=np.arange(len(frames))/n
    for f in range(len(R)):
        fold=(.10*np.sin(7*th+1.1)+.075*np.sin(11*th+.4+.9*np.sin(2*np.pi*ph[f]))+.05*np.sin(17*th+2))[None]*(np.clip(t-.12,0,1)[:,None]**1.1)*spec.get('fold',1.);R[f]+=fold
    P=[]
    for f in range(len(R)):
        c=Cf[f];sway=.0;P.append(np.stack([c[0]+np.sin(th)[None]*R[f],YS+.03*np.sin(5*th)[None]*t[:,None],c[1]+np.cos(th)[None]*R[f]],2).reshape(-1,3))
    P=np.array(P);F=np.array([[h*nA+a,(h+1)*nA+a,(h+1)*nA+(a+1)%nA,h*nA+(a+1)%nA] for h in range(nH-1) for a in range(nA)])
    # شق الخامة عند الظهر
    fu=np.array([[a/nA,(a+1)/nA] for h in range(nH-1) for a in range(nA)]);hh=np.array([h for h in range(nH-1) for a in range(nA)])
    uvc=np.stack([np.stack([fu[:,0],hh/(nH-1)],1),np.stack([fu[:,0],(hh+1)/(nH-1)],1),np.stack([fu[:,1],(hh+1)/(nH-1)],1),np.stack([fu[:,1],hh/(nH-1)],1)],1)
    key=np.c_[F.ravel(),(uvc.reshape(-1,2)[:,0]>=.999)];u,ix,inv=np.unique(key,axis=0,return_index=True,return_inverse=True);uv=uvc.reshape(-1,2)[ix]
    return dict(n='skirt',P=P[0][u[:,0]],frames=P[:,u[:,0]],W=None,F=inv.reshape(F.shape),uv=uv,part='cloth2',dec=spec.get('dskirt',1),two=True)
def drape(V,J,N,spec,parts):
    kind=spec['drape'];hv=V[:13380];hh=hv[wHead[:13380]>.6];top=hh[:,1].max();c=np.array([0,hh[:,2].mean()-.08]);nA=52;op={'shemagh':62,'hijab':47}[kind]
    # الزاوية من حافة الوجه إلى الحافة الأخرى مرورًا بالخلف
    use=(wHand+wArm*.0)[:13380]<.3;use&=~((wArm[:13380]>.5)&(hv[:,1]<J['upperarm01.L____head'][1]-.9));V1=np.r_[hv[use],[p for q in parts if q['n']=='shirt' for p in q['P'][(q['W'][:,[BI[n] for n in BI if n.startswith('lowerarm') or n.startswith('upperarm')]].sum(1)<.55)|(q['P'][:,1]>J['upperarm01.L____head'][1]-.7)]]]
    ye=J['eye.L____head'][1];yn=J['neck01____head'][1]
    ys=np.r_[top+.13,top+.11,top+.03,top-.1,top-.28,top-.5,top-.8,ye+.62,ye+.50,np.linspace(ye+.1,yn+.5,8),np.linspace(yn+.2,yn-(3.3 if kind=='shemagh' else 2.3),9)];ys=np.sort(ys)[::-1];ys=ys[np.r_[True,np.diff(ys)<-.05]];nH=len(ys)
    nF=9;nB=nA-nF+2;brow=ye+.50;chin=J['jaw____head'][1]-1.05;prev=None;rows=[]
    for h,y in enumerate(ys):
        o=op
        if kind=='shemagh' and y<yn:o=op*np.clip(1-(yn-y)/9,.62,1)
        thB=np.linspace(o,360-o,nB);thF=np.linspace(-o,o,nF)[1:-1];th=np.radians(np.r_[thB,thF])
        yy=min(y,top-.05);b=band(V1,yy,.13 if y>yn else .3);r=hullradius(b,c,th)+(.10 if y>yn+.4 else .15);r*={0:.06,1:.55,2:.86}.get(h,1)
        if prev is not None and h>2:r=np.maximum(r,prev-(.028 if kind=='shemagh' else .07) if y<ye+.1 else prev*.985)
        prev=r.copy() if h>1 else None;fo=np.clip((ye-y)/3.4,0,1);r=r+fo*(.10*np.sin(9*th+.6)+.06*np.sin(15*th+1.7))*(1 if kind=='shemagh' else .6)
        rows.append(np.stack([c[0]+np.sin(th)*r,np.full(len(th),y)-.16*fo*np.sin(th)**2+(.55*np.clip((yn-y)/3.3,0,1)*np.cos(th) if kind=='shemagh' else 0),c[1]+np.cos(th)*r],1))
    nT=len(rows[0]);P=np.concatenate(rows);fc=[nB-1]+list(range(nB,nT))+[0];F=[]
    for h in range(nH-1):
        F+=[[h*nT+a,(h+1)*nT+a,(h+1)*nT+a+1,h*nT+a+1] for a in range(nB-1)]
        if ys[h+1]>=brow-.01 or (kind=='hijab' and ys[h]<chin):F+=[[h*nT+a,(h+1)*nT+a,(h+1)*nT+b,h*nT+b] for a,b in zip(fc[:-1],fc[1:])]
    F=np.array(F);used=np.unique(F);mp=-np.ones(len(P),int);mp[used]=np.arange(len(used));ed=np.tile(np.isin(np.arange(nT),[0,nB-1]),nH)[used];col=np.tile(np.r_[np.linspace(0,1,nB),np.linspace(.96,1.04,nF)[1:-1]%1],nH)[used];rw=np.repeat((ys[0]-ys)/(ys[0]-ys[-1]),nT)[used]
    P=P[used];F=mp[F];P=smooth(P,F,2,.35,fix=ed)
    # الأوزان: الرأس ثم الكتفان
    ww=np.zeros((len(P),W.shape[1]));k=np.clip((yn+.75-P[:,1])/1.6,0,1);k=k*k*(3-2*k);ww[:,BI['head']]=1-k;ww[:,BI['spine01']]=k
    uv=np.stack([.03+.94*col,.03+.94*rw],1)
    return dict(n='drape',P=P,W=ww,F=F,uv=uv,part='drape',dec=spec.get('ddrape',1),two=True)
