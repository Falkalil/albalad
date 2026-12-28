"""حارس السوق: قميص بيج وربطة وبنطال عنابي وقبعة عنابية.
الجسم من p_work والرأس من p_bare، والحركة (مشي ووقوف وجري) منقولة من p_boy بمقاس رجل. كلها من Microsoft Rocketbox، رخصة MIT. القبعة والزي مبنيان هنا.
  python3 tools/unpack.py && python3 tools/work/hum/guard.py && python3 tools/pack.py p_guard"""
from hb import *
_,W,uw,Iw=person('p_work');m,Q,uq,Iq=person('p_boy');_,E,ue,Ie=person('p_bare');RF=12;F=len(Q);K=1.255
lw,lq=comp(Iw,len(uw)),comp(Iq,len(uq));W0=W[RF];Q=Q*K
# ---- تسمية الأجزاء من تخطيط الخامة المشترك ----
def part(uv,l,P):
    o=np.zeros(len(uv),int)
    for c in range(l.max()+1):
        q=l==c;u0,u1=uv[q].min(0),uv[q].max(0);y=P[q][:,1];s=1 if P[q][:,0].mean()>0 else 2
        o[q]=0 if u0[0]>.49 else 10 if u1[0]-u0[0]<.17 and .15<u0[0] and u1[0]<.36 and y.max()>.9 else 20+s if y.max()<.14 else 30+s if y.mean()<.62 and y.min()<.2 else 40+s if y.max()<.95 else 50+s
    return o
pw,pq=part(uw,lw,W0),part(uq,lq,Q[RF]);print({int(k):(int((pw==k).sum()),int((pq==k).sum())) for k in np.unique(pw)})
NB={10:[10],21:[21,31],22:[22,32],31:[31,21,10],32:[32,22,10],41:[41,51],42:[42,52],51:[51,41,10],52:[52,42,10]}
P=np.zeros((F,len(uw),3))
for c in NB:
    vi=np.flatnonzero(pw==c)
    if not len(vi):continue
    vi=vi;ids=np.flatnonzero(np.isin(pq,NB[c]));X0=W0[vi];tr=cKDTree(Q[RF][ids]);d,j=tr.query(X0,22);w=1/(d+.03)**2
    if c in(31,32):w=w*np.where(pq[ids][j]==10,smo(.80,1.0,X0[:,1])[:,None],1)
    if c in(51,52):w=w*np.where(pq[ids][j]==10,smo(1.36,1.50,X0[:,1])[:,None],1)
    if c in(21,22):w=w*np.where(pq[ids][j]>30,.25,1)
    w/=w.sum(1,keepdims=True);A=Q[RF][ids][j];a0=(w[...,None]*A).sum(1)
    for f in range(F):
        C=Q[f][ids][j];c0=(w[...,None]*C).sum(1);M=np.einsum('nki,nkj,nk->nij',A-a0[:,None],C-c0[:,None],w);U,_,V=np.linalg.svd(M);q=np.sign(np.linalg.det(np.einsum('nji,nkj->nik',V,U)));V=V.copy();V[:,2]*=q[:,None];R=np.einsum('nji,nkj->nik',V,U);P[f,vi]=np.einsum('nij,nj->ni',R,X0-a0)+c0
PT=[]   # مواضع، uv، أوجه
bi,bf=take(pw>0,Iw);PT.append((P[:,bi],np.stack([uw[bi][:,0],uw[bi][:,1]],1),bf))
# ---- الرأس ----
le=comp(Ie,len(ue));se=np.bincount(le);hc=[c for c in range(len(se)) if ue[le==c][:,0].min()>.49 and (se[c]>1000 or ue[le==c][:,1].min()>.6 and ue[le==c][:,0].max()<.68)];h0,hf=take(np.isin(le,hc),Ie);X=E[RF][h0]
hq=np.flatnonzero(pq==0);hq=hq[Q[RF][hq][:,1]>1.62];tq=np.flatnonzero((pq==10)&(Q[RF][:,1]>1.36));TH=[kab(Q[RF][hq],Q[f][hq]) for f in range(F)];TC=[kab(Q[RF][tq],Q[f][tq]) for f in range(F)]
def ride(X,w):return np.stack([(X@TH[f][0].T+TH[f][1])*w[:,None]+(X@TC[f][0].T+TC[f][1])*(1-w[:,None]) for f in range(F)])
PT.append((ride(X,smo(1.52,1.61,X[:,1])),np.stack([ue[h0][:,0],ue[h0][:,1]],1),hf))
eyes=np.array(sorted([E[RF][le==c].mean(0) for c in hc if se[c]==73],key=lambda v:v[0]));ey=eyes.mean(0);big=E[RF][le==np.argmax(se)];top=big[big[:,1]>ey[1]+.03];cx,cz=(top.min(0)+top.max(0))[[0,2]]/2;rx,rz=(top.max(0)-top.min(0))[[0,2]]/2;cz-=.010;rz+=.014;print('العين',ey.round(3),'الرأس',rx.round(3),rz.round(3),big[:,1].max().round(3))
# ---- القبعة (بيريه): شريط أسود ثم قماش يميل إلى جانب ----
nt=49;th=np.linspace(0,2*np.pi,nt);S_=np.linspace(0,1,17);rows=[];uvs=[]
for s in S_:
    y0=ey[1]+.046-.030*(1-np.cos(th))/2
    if s<.16:r=.006+0*th;y=y0+s/.16*.020;kx=ky=0
    else:
        t=(s-.16)/.84;b=np.sin(np.pi*min(1,t*1.18+.02))**.8 if t<.5 else 1;side=np.clip(-np.sin(th),0,1)   # يميل إلى يمين الحارس
        r=.006+(.024+.009*side)*np.sin(np.clip(t/.42,0,1)*np.pi/2)-0*th;shr=1-smo(.30,1.,t)*1.0;y=y0+.020+(.048-.030*side+.012*np.clip(np.cos(th),0,1))*np.sin(np.clip(t/.62,0,1)*np.pi/2)+.006*smo(.6,1,t);r=(r,shr)
    if isinstance(r,tuple):
        r,shr=r;rows.append(np.stack([cx-.012*(1-shr)+(rx+r)*shr*np.sin(th),y*shr+(1-shr)*(ey[1]+.105),cz+(rz+r)*shr*np.cos(th)],-1))
    else:rows.append(np.stack([cx+(rx+r)*np.sin(th),y,cz+(rz+r)*np.cos(th)],-1))
    uvs.append(np.stack([.70+.28*th/(2*np.pi),np.full(nt,.70+.28*s)],-1))
BP=np.array(rows);BP[:,-1]=BP[:,0];a=np.arange((len(S_)-1)*nt).reshape(-1,nt)[:,:-1];BF=np.concatenate([np.stack([a,a+1,a+nt],-1).reshape(-1,3),np.stack([a+1,a+nt+1,a+nt],-1).reshape(-1,3)]);PT.append((ride(BP.reshape(-1,3),np.ones(BP.size//3)),np.array(uvs).reshape(-1,2),BF))
# ================= الزي: يُلوّن بحسب موضع كل نقطة على الجسم =================
R=1024;rd=lambda n:np.asarray(Image.open(D+n+'.webp').convert('RGB')).astype('f4');wk=rd('p_work');src=cv2.resize(wk[:,:wk.shape[1]//2],(R,R),interpolation=cv2.INTER_AREA);pos=np.full((R,R,3),np.nan,'f4');pid=np.zeros((R,R),int);nz=np.zeros((R,R),'f4');Nw=normals(W0,Iw)
for t in Iw[(pw>0)[Iw].all(1)]:
    p=uw[t]*[2*R,R];x0,y0=np.floor(p.min(0)-1).astype(int);x1,y1=np.ceil(p.max(0)+1).astype(int);xs,ys=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));M=np.array([p[1]-p[0],p[2]-p[0]]).T
    if abs(np.linalg.det(M))<1e-6:continue
    q=np.linalg.solve(M,np.stack([xs.ravel()+.5-p[0][0],ys.ravel()+.5-p[0][1]]));k=(q[0]>=-.08)&(q[1]>=-.08)&(q.sum(0)<=1.08)&(xs.ravel()>=0)&(xs.ravel()<R)&(ys.ravel()>=0)&(ys.ravel()<R);b=np.stack([1-q[0]-q[1],q[0],q[1]],1)[k];Y,X_=ys.ravel()[k],xs.ravel()[k];pos[Y,X_]=b@W0[t];pid[Y,X_]=pw[t[0]];nz[Y,X_]=b@Nw[t][:,2]
x,y,z=[pos[...,i] for i in range(3)];lum=src.mean(2);g=np.zeros((R,R,3),'f4');g[:]=(120,30,45);det=np.zeros((R,R),'f4')
def tone(mask,col,k=1.):
    r=np.median(lum[mask]);f=np.clip(lum/r,.45,1.35)**k;return np.array(col,'f4')*f[...,None]
SH=np.isin(pid,(10,51,52));LG=np.isin(pid,(31,32));HD=np.isin(pid,(41,42));SHO=np.isin(pid,(21,22));MR=(80,18,30);CR=(226,208,176)
g[SH]=tone(SH,CR,.75)[SH];g[LG]=tone(LG,MR,.55)[LG];g[SHO]=tone(SHO,(26,24,24),.7)[SHO];g[HD]=src[HD]
# الحزام: بني غامق قرب أعلى البنطال في الخامة الأصلية
bt=LG&(src[...,0]<150)&(np.nan_to_num(y)>.93);wy=np.nanmedian(y[bt]);print('الحزام',round(float(wy),3),bt.sum());bl=LG&(np.abs(np.nan_to_num(y)-wy)<.021);g[bl]=(24,22,22);buck=bl&(np.abs(x-np.nanmean(x[bl]))<.022)&(nz>0);g[buck]=(52,50,48)
AA=lambda d,w=.0016:np.nan_to_num(np.clip(.5-d/w,0,1))[...,None]
def put(m,col,d,w=.0016):
    a=AA(d,w)*m[...,None];g[:]=g*(1-a)+np.array(col,'f4')*a
xc=float(np.nanmedian(x[(pid==10)&(nz>.6)&(y>1.2)]));T_=pid==10;fr=T_&(nz>.0);X=x-xc;ax=np.abs(X);yn=1.505;print('الوسط',xc)
fold=np.nan_to_num(1+.10*np.sin(X/.013))
ty=np.nan_to_num(y);w=np.interp(ty,[wy+.045,wy+.085,1.30,1.445,1.452,1.475,1.488],[.0,.036,.027,.019,.022,.025,.020]);put(fr,MR,np.maximum(ax-w,np.maximum(wy+.045-ty,ty-1.488)));kn=fr&(np.abs(ty-1.450)<.0014)&(ax<w);g[kn]=(60,12,22)
# جيبان بغطاء، شارة اسم، وبطاقة بيضاء ببكرة سوداء
for s in(-1,1):
    X1=X*s;bx=np.maximum(np.abs(X1-.088)-.043,np.abs(ty-1.290)-.052);put(fr,(150,132,104),np.abs(bx)-.0011,.0012);fl=np.maximum(np.abs(X1-.088)-.045,np.abs(ty-1.325)-.017-.006*np.nan_to_num(1-np.abs(X1-.088)/.045));put(fr,(214,195,162),fl);put(fr,(140,122,95),np.abs(fl)-.0012,.0012);put(fr,(120,104,80),np.hypot(X1-.088,ty-1.315)-.0045)
nmx=-1   # يمين الحارس
put(fr,(96,72,34),np.maximum(np.abs(X-nmx*.088)-.030,np.abs(ty-1.362)-.0075));L_=.100;put(fr,(18,18,18),np.hypot(X-L_,ty-1.332)-.0125);put(fr,(30,30,30),np.maximum(np.abs(X-L_)-.0016,np.abs(ty-1.302)-.022));bd=np.maximum(np.abs(X-L_)-.029,np.abs(ty-1.238)-.042);put(fr,(236,238,240),bd);put(fr,(150,155,160),np.abs(bd)-.0012,.0012)
# الكتفيات: على أعلى الكتف، بشريط ذهبي
up=np.isin(pid,(10,51,52))&(ty>1.40);zc=float(np.nanmedian(z[up&(ty>1.47)]));ed=np.maximum(np.abs(ax-.128)-.052,np.abs(z-zc)-.026);tp=up&(ty>1.445);put(tp,MR,ed);put(tp,(206,158,62),np.maximum(np.abs(ax-.166)-.0032,np.abs(z-zc)-.024));put(tp,(206,158,62),np.maximum(np.abs(ax-.152)-.0018,np.abs(z-zc)-.024))
# رقعة خضراء على العضد الأيسر، بلا كتابة
sl=pid==51;xm=float(np.nanpercentile(x[sl&(np.abs(ty-1.33)<.03)],97));zs=float(np.nanmedian(z[sl&(np.abs(ty-1.33)<.03)]));put(sl&(x>xm-.05),(18,78,52),np.hypot((z-zs)*1.15,ty-1.335)-.040,.002);put(sl&(x>xm-.05),(12,54,36),np.abs(np.hypot((z-zs)*1.15,ty-1.335)-.038)-.0018)
# حواف خارج الأوجه
hole=np.isnan(x);k3=np.ones((3,3),np.uint8)
for _ in range(6):
    dl=cv2.dilate(np.where(hole[...,None],0,g).astype('f4'),k3);nh=cv2.erode(hole.astype('u1'),k3).astype(bool);q=hole&~nh;g[q]=dl[q];hole=nh
br=rd('p_bare');A=1024;hx=cv2.resize(br[:,br.shape[1]//2:],(A,A),interpolation=cv2.INTER_AREA);im=np.concatenate([g,hx],1)
# القبعة
by0,by1,bx0,bx1=int(.69*A),A,int(.69*2*A),2*A;yy,xx=np.mgrid[by0:by1,bx0:bx1].astype('f4');s=((yy+.5)/A-.70)/.28;rn=np.random.default_rng(2);ns=cv2.GaussianBlur(rn.random(s.shape).astype('f4'),(0,0),.8);ns=(ns-ns.mean())/ns.std();n2=cv2.GaussianBlur(rn.random(s.shape).astype('f4'),(0,0),9);n2=(n2-n2.mean())/n2.std();be=np.array([126,25,46],'f4')*(1+.05*ns+.06*n2)[...,None];be[s<.155]=np.array([22,20,20],'f4');im[by0:by1,bx0:bx1]=be
wn,bn=[np.asarray(Image.open(D+n+'_n.webp').convert('RGB')) for n in('p_work','p_bare')];nm=np.concatenate([cv2.resize(wn[:,:wn.shape[1]//2],(512,512)),cv2.resize(bn[:,bn.shape[1]//2:],(512,512))],1).astype('f4');nm[by0//2:,bx0//2:]=(128,128,238)
sb=cv2.resize(SHO.astype('u1'),(512,512),interpolation=cv2.INTER_NEAREST)>0;nm[:,:512][sb,2]=120
im=np.clip(im,0,255).astype('u1');nm=np.clip(nm,0,255).astype('u1');Ia,Na=Image.fromarray(im),Image.fromarray(nm);Ia.save(D+'p_guard.webp',quality=82,method=6);Na.save(D+'p_guard_n.webp',quality=84,method=6);Ia.resize((A,A//2),Image.LANCZOS).save(D+'s/p_guard.webp',quality=84,method=6);Na.resize((512,256),Image.LANCZOS).save(D+'s/p_guard_n.webp',quality=84,method=6)
P=np.concatenate([p[0] for p in PT],1);UV=np.concatenate([p[1] for p in PT]);ix=[];o=0
for p in PT:ix.append(p[2]+o);o+=len(p[1])
ix=np.concatenate(ix);P[...,1]-=0;lo,hi=P.reshape(-1,3).min(0),P.reshape(-1,3).max(0);b64=lambda a:base64.b64encode(a.tobytes()).decode();assert UV.min()>=0 and UV.max()<=1
json.dump(dict(ci=[[c[0],c[1],c[2]*K] for c in m['ci']],n=2,v=len(UV),f=F,t=len(ix),lo=lo.tolist(),hi=hi.tolist(),stride=m['stride']*K,h=float(P[RF][:,1].max()),rb=1,ride=0,pos=b64(np.round((P-lo)/(hi-lo)*65535).astype('<u2')),uv=b64(np.round(UV*65535).astype('<u2')),idx=b64(ix.astype('<u2'))),open(B+'t/p_guard.json','w'))
print('الحارس: رؤوس',len(UV),'مثلثات',len(ix),'طول',P[RF][:,1].max().round(3),'القدم',P[:, :,1].min(1).round(3));np.savez('/tmp/guard.npz',P=P,UV=UV,I=ix,im=im)
