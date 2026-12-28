"""عصام: ولد بثوب وسديري وعمامة غبانة حجازية.
الثوب والحركة من p_hero (بلا رأسه ولا خامة وجهه)، والرأس واليدان من p_boy (Microsoft Rocketbox، رخصة MIT)، والعمامة والسديري مبنيان هنا.
  python3 tools/unpack.py && python3 tools/work/hum/essam.py && python3 tools/pack.py p_essam"""
import os,json,zlib,base64,sys,numpy as np,cv2,scipy.sparse as sp,scipy.sparse.csgraph as cg
from PIL import Image
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/b6/';D=B+'d/';os.makedirs(B+'t',exist_ok=True)
def d2(b,o,n,w):
    z=b[o:o+n*w].astype(np.int32)|b[o+n*w:o+2*n*w].astype(np.int32)<<8;return (np.cumsum(((z>>1)^-(z&1)).reshape(w,n).T,0)&65535)
def person(n):
    raw=zlib.decompress(open(D+n+'.bin','rb').read(),31);k=int.from_bytes(raw[:4],'little');m=json.loads(raw[8:8+k]);b=np.frombuffer(raw[8+k:],'u1');F,v,bt=m['f'],m['v'],m['bits'];N=F*v*3;o=m['pos'];z=b[o:o+N].astype(np.int32)|b[o+N:o+2*N].astype(np.int32)<<8;d=((z>>1)^-(z&1)).astype(np.int16).astype(np.int32).reshape(F,3,v).transpose(0,2,1)
    q=(np.cumsum(np.cumsum(d,1),0)&((65536>>bt)-1))<<bt;lo,hi=np.array(m['lo']),np.array(m['hi']);o,X=m['idx'],m['X'];z=b[o:o+X].astype(np.int64)|b[o+X:o+2*X].astype(np.int64)<<8|b[o+2*X:o+3*X].astype(np.int64)<<16
    return m,lo+q/65535*(hi-lo),d2(b,m['uv'],m['U'],2)/65535,np.cumsum((z>>1)^-(z&1)).reshape(-1,3)
def comp(I,n):return cg.connected_components(sp.coo_matrix((np.ones(len(I)*2),(np.r_[I[:,0],I[:,1]],np.r_[I[:,1],I[:,2]])),(n,n)),False)[1]
def kab(A,C):
    a,c=A.mean(0),C.mean(0);U,S,V=np.linalg.svd((A-a).T@(C-c));d=np.sign(np.linalg.det(V.T@U.T));R=V.T@np.diag([1,1,d])@U.T;return R,c-R@a
def normals(P,I):
    n=np.cross(P[I[:,1]]-P[I[:,0]],P[I[:,2]]-P[I[:,0]]);_,k=np.unique(np.round(P*8000).astype(np.int64),axis=0,return_inverse=True);k=k.ravel();M=np.zeros((k.max()+1,3))
    for i in range(3):
        for c in range(3):M[:,c]+=np.bincount(k[I[:,i]],n[:,c],len(M))
    return M[k]/np.maximum(np.linalg.norm(M[k],axis=1,keepdims=True),1e-12)
def take(mask,I):
    mp=np.full(len(mask),-1);i=np.flatnonzero(mask);mp[i]=np.arange(len(i));return i,mp[I[mask[I].all(1)]]
smo=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
m,H,uv,I=person('p_hero');_,Q,uw,J=person('p_boy');F=len(H);REF,RB=24,12;S=.85;HS=1.07;KS=.935   # مقاس الجسم ومقاس الرأس، ثم مقاس أخير: ولد عمره 11 سنة طوله نحو 1.43 م
from scipy.spatial import cKDTree
G=H*S;l=comp(I,len(uv));PT=[]   # الأجزاء: مواضع كل الإطارات، uv، أوجه
# ---- الثوب واليدان والنعال ----
body=(uv[:,0]<.5)&(uv[:,1]<.5);bi,bf=take(body,I);bl=l[bi]
# إطار السكوتر والدرون: اليدان تصلان إلى المقبض نفسه الذي يصله البالغ
L=lambda c:l==c
size=np.bincount(l);cen=lambda q:H[REF][q][:,0].mean()
hands=[c for c in range(l.max()+1) if size[c]==482];arms=[c for c in np.unique(bl) if size[c]==118 and H[REF][L(c)][:,1].max()>1.4 and abs(cen(L(c)))>.1]
R0=G[-1].copy()
for h in hands:
    a=min(arms,key=lambda c:abs(cen(L(c))-cen(L(h))));A,Hn=L(a),L(h);up=G[REF][A][:,1];p=G[-1][A][up>up.max()-.05].mean(0);w=G[-1][Hn].mean(0);t=H[-1][Hn].mean(0)/KS;u,v=w-p,t-p;k=np.linalg.norm(v)/np.linalg.norm(u);print('ذراع السكوتر: استطالة',k.round(3))
    ax=np.cross(u,v);s_=np.linalg.norm(ax);an=np.arctan2(s_,u@v);ax/=max(s_,1e-9);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);Rr=np.eye(3)+np.sin(an)*K+(1-np.cos(an))*K@K;uh=u/np.linalg.norm(u)
    X=G[-1][A]-p;f=X@uh;Y=X+np.outer(f*(k-1),uh);W=smo(-.02,.12,f)[:,None];R0[A]=p+X*(1-W)+(Y@Rr.T)*W;R0[Hn]=t+(G[-1][Hn]-w)@Rr.T
G[-1]=R0
PT.append((G[:,bi],uv[bi]*1.0,bf[~(np.isin(bl[bf[:,0]],arms)&(G[REF][bi][bf][:,:,1].mean(1)>1.165))]))   # أعلى الكم المقصوص يحل محله كم كامل
# ---- ثوب p_hero مقصوص تحت الشماغ: الكتفان والظهر والياقة من p_bare، تتبع أقرب رؤوس الثوب، وتدخل قليلًا تحته حيث هو موجود ----
_,E,ue,K_=person('p_bare');RE=12;lc=comp(K_,len(ue));sc_=np.bincount(lc);E0=E[RE]*S
big=[c for c in range(len(sc_)) if ue[lc==c][:,1].max()<.5 or ue[lc==c][:,0].max()<.5];TB=max(big,key=lambda c:sc_[c] if ue[lc==c][:,0].min()>.15 and ue[lc==c][:,0].max()<.36 else 0);AB=[c for c in big if sc_[c]==156]
trs=[c for c in np.unique(bl) if ue is not None and uv[L(c)][:,0].min()>.15 and uv[L(c)][:,0].max()<.36 and uv[L(c)][:,1].max()<.43 and H[REF][L(c)][:,1].max()>1.3];print('الجذع',[(int(c),int(size[c])) for c in trs])
def follow(X0,ids,k=16,e=.02):  # نقل نقاط من وضع الوقوف إلى كل الإطارات بأقرب رؤوس الثوب
    tr=cKDTree(G[REF][ids]);d,j=tr.query(X0,k);w=1/(d+e)**2;w/=w.sum(1,keepdims=True);A0=G[REF][ids][j];a0=(w[...,None]*A0).sum(1);o=np.empty((F,)+X0.shape)
    for f in range(F):
        C=G[f][ids][j];c0=(w[...,None]*C).sum(1);M=np.einsum('nki,nkj,nk->nij',A0-a0[:,None],C-c0[:,None],w);U,_,V=np.linalg.svd(M);q=np.sign(np.linalg.det(np.einsum('nji,nkj->nik',V,U)));V=V.copy();V[:,2]*=q[:,None];R=np.einsum('nji,nkj->nik',V,U);o[f]=np.einsum('nij,nj->ni',R,X0-a0)+c0
    return o
tI=np.flatnonzero(np.isin(l,trs));sN=normals(G[REF],I);surf=[]
def surfd(X,comps):  # بعد موقّع عن سطح الثوب (عينات كثيفة)
    t=I[np.isin(l[I[:,0]],comps)];W=np.array([(i,j,12-i-j) for i in range(13) for j in range(13-i)])/12.;Pp=np.einsum('wk,tkc->twc',W,G[REF][t]).reshape(-1,3);Nn=np.einsum('wk,tkc->twc',W,sN[t]).reshape(-1,3);d,j=cKDTree(Pp).query(X);return d,((X-Pp[j])*Nn[j]).sum(1),Nn[j]
print('قطع bare',TB,sc_[TB],AB,ue[lc==TB].min(0),ue[lc==TB].max(0),E0[lc==TB].min(0),E0[lc==TB].max(0))
for c in [TB]+AB:
    q=(lc==c)&(E0[:,1]>(.80 if c==TB else 1.02));i,f=take(q,K_);X=E0[i].copy();side=[] if c==TB else [min(arms,key=lambda a:abs(cen(L(a))*S-X[:,0].mean()))];cs=trs+side;d,sd,Nn=surfd(X,cs)
    if c==TB:
        i2,f2=take((lc==c)&(E0[:,1]>.70),K_);V0=E0[i2];VF=f2;Vu=ue[i2]
    near=(1-smo(.018,.032,d))*(1 if c==TB else smo(1.205,1.150,X[:,1]));X=X-Nn*((sd+.009).clip(0)*near)[:,None];Y=follow(X,np.flatnonzero(np.isin(l,cs)));PT.append((Y,np.stack([.262+ue[i][:,0]*.45,.815+ue[i][:,1]*.18],1),f))
# ---- الرأس ----
lb=comp(J,len(uw));sb=np.bincount(lb);hd=uw[:,0]>.5;EY=lambda A,ll,ss:np.array(sorted([A[ll==c].mean(0) for c in range(len(ss)) if ss[c]==73],key=lambda v:v[0]))
eh,eb=EY(G[REF],l,size),EY(Q[RB],lb,sb);ang=lambda e:np.arctan2(-(e[1]-e[0])[2],(e[1]-e[0])[0]);t=ang(eh)-ang(eb);Ry=np.array([[np.cos(t),0,np.sin(t)],[0,1,0],[-np.sin(t),0,np.cos(t)]])*HS;T0=eh.mean(0)-Ry@eb.mean(0)+np.array([0,.004,-.006])
place=lambda X:X@Ry.T+T0
rg=np.arange(4132,4908);ch=np.isin(l,[c for c in np.unique(bl) if size[c]==118 and abs(cen(L(c)))<.1]+[c for c in np.unique(bl) if size[c]==69])&(H[REF][:,1]>1.36)
TH=[kab(G[REF][rg],G[f][rg]) for f in range(F)];TC=[kab(G[REF][ch],G[f][ch]) for f in range(F)]
def ride(X,w):  # w=1 يتبع الرأس، 0 يتبع الصدر
    return np.stack([(X@TH[f][0].T+TH[f][1])*w[:,None]+(X@TC[f][0].T+TC[f][1])*(1-w[:,None]) for f in range(F)])
hi_,hf=take(hd,J);X=place(Q[RB][hi_]);ce=eh.mean(0);w=smo(ce[1]-.150,ce[1]-.075,X[:,1])
PT.append((ride(X,w),np.stack([uw[hi_][:,0],uw[hi_][:,1]*.5],1),hf))
# ---- العمامة: لفات الغبانة حول كوفية ----
X0=Q[RB][lb==np.argmax(sb*(np.array([hd[lb==c].all() for c in range(len(sb))])))];ye=eb.mean(0)[1];top=X0[X0[:,1]>ye+.035];cx,cz=(top.min(0)+top.max(0))[[0,2]]/2;rx,rz=(top.max(0)-top.min(0))[[0,2]]/2;print('الرأس',rx.round(3),rz.round(3),'العين',ye.round(3),'القمة',X0[:,1].max().round(3))
NT,NS=96,40;th=np.linspace(0,2*np.pi,NT+1);ts=np.linspace(0,1,NS+1);TT,SS=np.meshgrid(th,ts)
phase=lambda th,s:s*4.2+.95*np.cos(th+.5)+.42*np.cos(2*th+.6)+2.2
def wrapS(th,s):
    f=np.abs(np.sin(np.pi*phase(th,s)))**.55*smo(0,.06,s)*smo(1,.93,s);b=np.sin(np.pi*np.clip(s*.97+.03,0,1))**.75
    r=-.002+.0235*b+.0062*f-.014*smo(.80,1,s);y0=ye+.034+.004*np.cos(th)-.016*(1-np.cos(th))/2
    y=y0+.084*s+.004*np.sin(th*1.0+.8)*s;a=np.stack([cx+(rx+r)*np.sin(th),y,cz+(rz+r)*np.cos(th)],-1);return a
WP=wrapS(TT,SS);WP[:,-1]=WP[:,0];nt=NT+1
def grid(n,m):a=np.arange((n-1)*m).reshape(n-1,m)[:,:-1];return np.concatenate([np.stack([a,a+1,a+m],-1).reshape(-1,3),np.stack([a+1,a+m+1,a+m],-1).reshape(-1,3)])
GF=grid(NS+1,nt);U1=np.stack([TT/(2*np.pi)*.496+.002,.502+SS*.296],-1).reshape(-1,2)
hw=np.ones(WP.size//3);PT.append((ride(place(WP.reshape(-1,3)),hw),U1,GF))
rk=np.linspace(1,0,9);ring=WP[-1];c0=ring.mean(0);KP=np.stack([np.stack([c0[0]+(ring[:,0]-c0[0])*r*1.03,ring[:,1]*r+c0[1]*(1-r)-.012+.040*np.sqrt(max(0,1-r**2.4)),c0[2]+(ring[:,2]-c0[2])*r*1.03],-1) for r in rk]);U2=np.stack([np.stack([.125+.115*r*np.sin(th),.905+.09*r*np.cos(th)],-1) for r in rk])
PT.append((ride(place(KP.reshape(-1,3)),np.ones(9*nt)),U2.reshape(-1,2),grid(9,nt)))
# ---- السديري: طبقة فوق صدر الثوب، وحدوده وتطريزه في الخامة ----
VX0=.21;VY0,VY1=.64,1.33;vn=normals(V0,VF);d,sd,Nn=surfd(V0,trs[:2]);OF=np.clip(np.where(d<.03,-sd+.0125,0),.012,.022)
A_=sp.coo_matrix((np.ones(len(VF)*3),(VF.ravel(),np.roll(VF,1,1).ravel())),(len(V0),)*2).tocsr();A_=((A_+A_.T)>0).astype(float)
for _ in range(2):OF=.5*OF+.5*np.asarray(A_@OF)/np.maximum(np.asarray(A_.sum(1)).ravel(),1)
OF=np.maximum(OF,.012);print('إزاحة السديري',OF.max().round(3));V1=V0+vn*OF[:,None]
xc=V0[:,0].mean();rx_,ry_=V1[:,0]-xc,V1[:,1];tb_=(vn[VF][:,:,2].mean(1)<0)&(V0[VF][:,:,2].mean(1)<np.median(V0[:,2])+.01);cz_=(V0[VF][:,:,1].mean(1)>1.268)&(np.abs(V0[VF][:,:,0].mean(1)-V0[:,0].mean())<.062);VF=VF[~cz_];tb_=tb_[~cz_];O=follow(V1,tI);uvv=lambda bk:np.stack([np.where(bk,.75,.5)+.002+(rx_.clip(-VX0,VX0)+VX0)/(2*VX0)*.246,.502+(VY1-ry_.clip(VY0,VY1))/(VY1-VY0)*.496],1)
for bk in(False,True):PT.append((O,uvv(bk),VF[tb_==bk]))
print('السديري x',rx_.min().round(3),rx_.max().round(3),'y',ry_.min().round(3),ry_.max().round(3))
# ================= الخامات =================
A=2048;hq=A//2;im=np.zeros((A,A,4),'f4');im[...,3]=255;nm=np.zeros((A,A,3),'f4');nm[:]=(128,128,235)
rd=lambda n,mode='RGB':np.asarray(Image.open(D+n+'.webp').convert(mode)).astype('f4')
hh=rd('p_hero');h0=cv2.resize(hh[:hh.shape[0]//2,:hh.shape[1]//2],(hq,hq),interpolation=cv2.INTER_AREA);bo=rd('p_boy');b0=cv2.resize(bo[:,:1024],(hq,hq),interpolation=cv2.INTER_AREA)
hn=rd('p_hero_n');n0=cv2.resize(hn[:hn.shape[0]//2,:hn.shape[1]//2],(hq,hq));bn=rd('p_boy_n');n1=cv2.resize(bn[:,:512],(hq,hq));n2=cv2.resize(bn[:,512:],(hq,hq))
y=int(.41*A);xs=np.arange(hq);hm=(xs<.1105*A)|(xs>.3895*A);h0[y:][:,hm]=b0[y:][:,hm];n0[y:][:,hm]=n1[y:][:,hm]
# لون الجلد أقل حمرة وتشبعًا، والقدم من لون اليد
yb=int(.415*A);lm_=h0[:yb].mean(2);mk=((lm_>70)&(np.arange(yb)[:,None]>.222*A)).astype('f4');bl_=cv2.GaussianBlur(lm_*mk,(0,0),34)/(cv2.GaussianBlur(mk,(0,0),34)+1e-3);h0[:yb]=np.where(mk[...,None]>0,h0[:yb]*np.clip(np.median(lm_[mk>0])/np.maximum(bl_,60),.8,1.7)[...,None],h0[:yb])   # إزالة ظل الشماغ المطبوع
skn=lambda c:(lambda g:g+(c-g)*.86)(c.mean(-1,keepdims=True))*np.array([.99,1.0,1.02],'f4')
im[:hq,:hq,:3]=h0;im[:hq,hq:,:3]=cv2.resize(bo[:,1024:],(hq,hq),interpolation=cv2.INTER_AREA);nm[:hq,:hq]=n0;nm[:hq,hq:]=n2
im[:hq,hq:,:3]=skn(im[:hq,hq:,:3]);im[y:hq,:hq,:3][:,hm]=skn(im[y:hq,:hq,:3][:,hm])
rn=np.random.default_rng(3);noise=lambda h,w,s:(lambda a:(a-a.mean())/a.std())(cv2.GaussianBlur(rn.random((h,w)).astype('f4'),(0,0),s))
def bump(ht,k):  # نتوء من ارتفاع
    ht=ht.astype('f4')
    gx,gy=cv2.Sobel(ht,cv2.CV_32F,1,0,ksize=3)*k,cv2.Sobel(ht,cv2.CV_32F,0,1,ksize=3)*k;q=np.sqrt(gx*gx+gy*gy+1);return np.stack([-gx/q*127+128,gy/q*127+128],-1)
AA=lambda d,w=1.:np.clip(.5-d/w,0,1)   # تنعيم بمسافة بالبكسل
# العمامة: قماش كريمي بغرز ذهبية على امتداد اللفة
hT,wT=int(.30*A),hq;yy,xx=np.mgrid[0:hT,0:wT].astype('f4');tt=(xx+.5)/A;tt=(tt-.002)/.496*2*np.pi;ss=((yy+.5)/A-.002)/.296;ph=phase(tt,ss);fp=ph%1;bn_=np.floor(ph);arc=tt/(2*np.pi)*.66   # متر
bw=.030;d=(fp-.5)*bw   # بعد عن وسط اللفة بالمتر
gold=np.zeros((hT,wT),'f4');px=.66/1016
cel=.026;a=arc+bn_*.0071;q=((a/cel)%1-.5)*cel;alt=np.floor(a/cel)%2
petal=np.minimum.reduce([np.hypot((q-np.cos(k)*.0047)*1.0,(d-np.sin(k)*.0047))-.0028 for k in np.arange(6)*np.pi/3]);gold=np.maximum(gold,AA(petal/px));gold=np.maximum(gold,AA((np.hypot(q,d)-.0016)/px)*.0)
q2=(((a/cel)+.5)%1-.5)*cel;lf=np.abs(np.hypot(q2,(np.abs(d)-.0040)*.8)-.0034)-.0011;gold=np.maximum(gold,AA(lf/px))
gold=np.maximum(gold,AA((np.abs(np.abs(d)-.0112)-.0013)/px));q3=((a/.0042)%1-.5)*.0042;gold=np.maximum(gold,AA((np.hypot(q3,np.abs(d)-.0128)-.0011)/px))
gold*=smo(.015,.05,ss);weave=noise(hT,wT,.7);st=1+.10*np.sin(a/px*1.6+d/px*1.1);cl=np.array([238,229,208],'f4')*(1+.018*weave[...,None]);gd=np.array([186,116,26],'f4')*st[...,None]*(1+.05*weave[...,None]);sh=(.62+.38*np.clip(np.abs(np.sin(np.pi*ph))*2.4,0,1)**.8)[...,None]
im[hq:hq+hT,:wT,:3]=(cl*(1-gold[...,None])+gd*gold[...,None])*sh;ht=gold*1.1+weave*.16;nm[hq:hq+hT,:wT,:2]=bump(ht,.45);nm[hq:hq+hT,:wT,2]=228-60*gold
# الكوفية: بيضاء بثقوب مطرزة
y0=int(.80*A)+4;hK=A-y0;wK=int(.25*A);yy,xx=np.mgrid[0:hK,0:wK].astype('f4');kx,ky=((xx+.5)/A-.125)/.115,((yy+y0+.5)/A-.905)/.09;r=np.hypot(kx,ky);an=np.arctan2(ky,kx);rr=(r*9)%1-.5;n_=np.maximum(6,np.floor(r*9)*6+6);aa=((an/(2*np.pi)*n_)%1-.5)*r*2*np.pi/n_*9;dot=np.clip((.24-np.hypot(rr,aa))*6,0,1)
c=np.array([240,237,228],'f4')*(1-.20*dot[...,None])*(1+.02*noise(hK,wK,.8)[...,None]);c*=(1-.35*smo(.86,1.0,r))[...,None];im[y0:,:wK,:3]=c;nm[y0:,:wK,:2]=bump(-dot,.6);nm[y0:,:wK,2]=230
# قماش أبيض للكتفين والياقة
y0,y1_,x0,x1=int(.80*A),A,int(.25*A)+2,hq;yy,xx=np.mgrid[y0:y1_,x0:x1].astype('f4');bb=rd('p_bare');bx=((xx/A-.262)/.45*bb.shape[1]);by=((yy/A-.815)/.18*bb.shape[0]);w=cv2.remap(cv2.GaussianBlur(bb,(0,0),2),bx,by,cv2.INTER_AREA,borderMode=cv2.BORDER_REPLICATE).mean(2);ref=np.median(h0[int(.3*A):int(.38*A),int(.22*A):int(.28*A)].reshape(-1,3),0);w=np.clip(w/np.median(w[w>120]),.82,1.06);im[y0:y1_,x0:x1,:3]=ref*w[...,None]
# السديري
hV,wV=hq,hq//2;yy,xx=np.mgrid[0:hV,0:wV].astype('f4');vx=(((xx+.5)/A)-.002)/.246*2*VX0-VX0;vy=VY1-((yy+.5)/A-.002)/.496*(VY1-VY0);pv=2*VX0/(.246*A)
def seg(P):  # بعد عن خط متعدد
    dd=np.full(vx.shape,9.,'f4')
    for (x0,y0),(x1,y1) in zip(P[:-1],P[1:]):
        ex,ey=x1-x0,y1-y0;t=np.clip(((ax_-x0)*ex+(vy-y0)*ey)/(ex*ex+ey*ey+1e-9),0,1);dd=np.minimum(dd,np.hypot(ax_-x0-ex*t,vy-y0-ey*t))
    return dd
ax_=np.abs(vx);AR=json.loads(os.environ.get('ARM','[[0.30,1.075],[0.170,1.09],[0.146,1.125],[0.136,1.17],[0.137,1.22],[0.143,1.33]]'));HEM=.775
arm=np.interp(vy,[p[1] for p in AR],[p[0] for p in AR]).astype('f4');base=np.array([92,30,34],'f4')
for back in(0,1):
    if back:edge=[(0,1.262),(.03,1.264),(.055,1.285),(.07,1.33)];inn=np.where(ax_<.07,np.interp(ax_,[0,.03,.055,.07],[1.262,1.264,1.285,1.33])-vy,.05)
    else:edge=[(.030,.70),(.022,.86),(.018,.98),(.024,1.08),(.045,1.19),(.062,1.25),(.070,1.33)];inn=ax_-np.interp(vy,[p[1] for p in edge],[p[0] for p in edge])
    hem=HEM+(0 if back else .012*np.clip(1-ax_/.12,0,1)*-1);ins=np.minimum.reduce([arm-ax_,vy-hem,inn]).astype('f4');de=np.minimum.reduce([seg(edge),seg(AR),np.abs(vy-hem)]);dn=np.minimum(seg(edge),np.abs(vy-hem))
    g=np.zeros_like(vx);g=np.maximum(g,AA((np.abs(de-.0045)-.0013)/pv));g=np.maximum(g,AA((np.abs(dn-.0205)-.0009)/pv))
    # غصن متموج بين الخطين
    s=np.where(np.abs(vy-hem)<seg(edge),ax_,vy);wv=.0125+.0030*np.sin(s/.0075*np.pi);g=np.maximum(g,AA((np.abs(dn-wv)-.0008)/pv)*(dn<.02));
    q=((s/.015+.25)%1-.5)*.015;g=np.maximum(g,AA((np.hypot(q,(dn-.0108)*1.2)-.0017)/pv)*(dn<.02));q=((s/.015+.75)%1-.5)*.015;g=np.maximum(g,AA((np.hypot(q,(dn-.0145)*1.2)-.0017)/pv)*(dn<.02))
    btn=np.zeros_like(vx);pk=np.zeros_like(vx)
    if not back:
        for yb in np.arange(.83,1.06,.032):
            bx=np.interp(yb,[p[1] for p in edge],[p[0] for p in edge])+.0045;btn=np.maximum(btn,AA((np.hypot(ax_-bx,vy-yb)-.0052)/pv))
        for (px_,py_,pw) in((.092,.875,.062),(.098,1.055,.045)):  # جيوب
            dx,dy=np.abs(ax_-px_)-pw/2,np.abs(vy-py_)-.008;bd=np.maximum(dx,dy);pk=np.maximum(pk,AA(bd/pv));g=np.maximum(g,AA((np.abs(bd)-.0010)/pv))
    else:  # تطريز وسط الظهر
        q=np.hypot(vx,vy-1.17);aa=np.arctan2(vy-1.17,vx);g=np.maximum(g,AA((q-.034*np.abs(np.cos(aa*4))**.8)/pv*.7));g=np.maximum(g*(1-AA((np.abs(q-.0085)-.0014)/pv)),AA((np.abs(q-.042)-.0010)/pv))
    w1=noise(hV,wV,.8);tw=np.sin((xx+yy)*1.35)*.5;c=base*(1+.05*w1+.05*tw)[...,None]*(1-.18*pk[...,None]);gc=np.array([214,165,74],'f4')*(1+.16*np.sin((xx-yy)*1.7))[...,None];c=c*(1-g[...,None])+gc*g[...,None];c=c*(1-btn[...,None])+np.array([226,182,92],'f4')*btn[...,None]
    X_=hq+back*wV;im[hq:,X_:X_+wV,:3]=c;im[hq:,X_:X_+wV,3]=np.clip(.5+ins/pv/2.5,0,1)*255;nm[hq:,X_:X_+wV,:2]=bump(np.maximum(g*1.3,btn*2.2)+.12*tw+.1*w1+np.clip(ins/.004,0,1)*1.5,.4);nm[hq:,X_:X_+wV,2]=225-85*np.maximum(g,btn)
im=np.clip(im,0,255).astype('u1');nm=np.clip(nm,0,255).astype('u1');os.makedirs(D+'s',exist_ok=True)
Ia,Na=Image.fromarray(im),Image.fromarray(cv2.resize(nm,(1024,1024),interpolation=cv2.INTER_AREA));Ia.save(D+'p_essam.webp',quality=82,method=6,alpha_quality=90,exact=True);Na.save(D+'p_essam_n.webp',quality=84,method=6)
Ia.resize((1024,1024),Image.LANCZOS).save(D+'s/p_essam.webp',quality=84,method=6,alpha_quality=90,exact=True);Na.resize((512,512),Image.LANCZOS).save(D+'s/p_essam_n.webp',quality=84,method=6)
# ================= الحفظ =================
P=np.concatenate([p[0] for p in PT],1)*KS;UV=np.concatenate([p[1] for p in PT]);o=0;ix=[]
for p in PT:ix.append(p[2]+o);o+=len(p[1])
ix=np.concatenate(ix);lo,hi=P.reshape(-1,3).min(0),P.reshape(-1,3).max(0);b64=lambda a:base64.b64encode(a.tobytes()).decode()
assert UV.min()>=0 and UV.max()<=1
ci=[[c[0],c[1]*(.90 if k!=1 else 1),c[2]*S*KS] for k,c in enumerate(m['ci'])]
json.dump(dict(ci=ci,n=2,v=len(UV),f=F,t=len(ix),lo=lo.tolist(),hi=hi.tolist(),stride=m['stride']*S*KS,h=float(P[REF][:,1].max()),rb=1,ride=1,pos=b64(np.round((P-lo)/(hi-lo)*65535).astype('<u2')),uv=b64(np.round(UV*65535).astype('<u2')),idx=b64(ix.astype('<u2'))),open(B+'t/p_essam.json','w'))
print('العين',(ce[1]*KS).round(3),'أعلى الرأس',(place(X0)[:,1].max()*KS).round(3));print('عصام: رؤوس',len(UV),'مثلثات',len(ix),'طول',P[REF][:,1].max().round(3));np.savez('/tmp/essam.npz',P=P,UV=UV,I=ix,im=im)
