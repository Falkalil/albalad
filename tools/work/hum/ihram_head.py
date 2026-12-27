"""رأس الحاج: يستبدل رأس p_ihram برأس العامل (Microsoft Rocketbox، رخصة MIT) محلوق الشعر، ويثبته على حركة الرأس نفسها.
  python3 tools/unpack.py && python3 tools/work/hum/ihram_head.py && node tools/work/npm/lod_ihram.mjs && python3 tools/pack.py p_ihram"""
import os,sys,json,zlib,base64,numpy as np,cv2,scipy.sparse as sp,scipy.sparse.csgraph as cg
from scipy.spatial import cKDTree
from PIL import Image
B=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/b6/';D=B+'d/';os.makedirs(B+'t',exist_ok=True)
def d2(b,o,n,w):
    z=b[o:o+n*w].astype(np.int32)|b[o+n*w:o+2*n*w].astype(np.int32)<<8;return (np.cumsum(((z>>1)^-(z&1)).reshape(w,n).T,0)&65535)
def person(n):
    raw=zlib.decompress(open(D+n+'.bin','rb').read(),31);k=int.from_bytes(raw[:4],'little');m=json.loads(raw[8:8+k]);b=np.frombuffer(raw[8+k:],'u1');F,v,bt=m['f'],m['v'],m['bits'];N=F*v*3;o=m['pos'];z=b[o:o+N].astype(np.int32)|b[o+N:o+2*N].astype(np.int32)<<8;d=((z>>1)^-(z&1)).astype(np.int16).astype(np.int32).reshape(F,3,v).transpose(0,2,1)
    q=(np.cumsum(np.cumsum(d,1),0)&((65536>>bt)-1))<<bt;lo,hi=np.array(m['lo']),np.array(m['hi']);o,X=m['idx'],m['X'];z=b[o:o+X].astype(np.int64)|b[o+X:o+2*X].astype(np.int64)<<8|b[o+2*X:o+3*X].astype(np.int64)<<16
    return m,lo+q/65535*(hi-lo),d2(b,m['uv'],m['U'],2)/65535,np.cumsum((z>>1)^-(z&1)).reshape(-1,3)
def comp(I,n):return cg.connected_components(sp.coo_matrix((np.ones(len(I)*2),(np.r_[I[:,0],I[:,1]],np.r_[I[:,1],I[:,2]])),(n,n)),False)[1]
def kab(A,C,scale=False):
    a,c=A.mean(0),C.mean(0);U,S,V=np.linalg.svd((A-a).T@(C-c));d=np.sign(np.linalg.det(V.T@U.T));R=V.T@np.diag([1,1,d])@U.T;s=(S*[1,1,d]).sum()/((A-a)**2).sum() if scale else 1;return R*s,c-R@a*s
m,P,uv,I=person('p_ihram');assert m['v']==4707,'الرأس مستبدل من قبل. استعمل نسخة p_ihram الأصلية من تاريخ git';_,Q,uw,J=person('p_work');REF=12
l=comp(I,len(uv));Y=P[REF][:,1]
drop=np.zeros(len(uv),bool);skin=None
for c in range(l.max()+1):
    q=l==c;u0,u1=uv[q].min(0),uv[q].max(0);y0=P[0][q][:,1].min()
    if (u0[0]>.48 and u0[1]>.69 and y0>1.40) or (y0>1.40 and P[0][q][:,1].max()>1.45):drop|=q
    if q.sum()==235:skin=q
comp0=np.bincount(l).argsort()[::-1];comp0=[c for c in comp0 if (l==c).sum()==557][0];dY=P[REF][skin][:,1].max()-P[0][skin][:,1].max()
hair=drop&(uv[:,0]>.48)&(uv[:,1]>.69)
eye=lambda A,U,M:[A[M&(U[:,0]>a)&(U[:,0]<b)].mean(0) for a,b in((.628,.672),(.60,.645))]
lw=comp(J,len(uw));hw=np.array([uw[lw==c][:,0].min()>.5 for c in range(lw.max()+1)])[lw]
hw&=np.array([(lw==c).sum() in(1231,73) for c in range(lw.max()+1)])[lw] # بلا داخل الفم
E=[P[REF][(l==c)].mean(0) for c in range(l.max()+1) if (l==c).sum()==30 and P[0][l==c][:,1].min()>1.5];W0=Q[REF];big=[c for c in range(lw.max()+1) if (lw==c).sum()==73];G=[W0[lw==c].mean(0) for c in big]
E.sort(key=lambda v:v[0]);G.sort(key=lambda v:v[0]);E,G=np.array(E),np.array(G);print('عينان',E.round(3),G.round(3))
s=np.linalg.norm(E[1]-E[0])/np.linalg.norm(G[1]-G[0]);s=.955;ax=lambda e:np.arctan2(-(e[1]-e[0])[2],(e[1]-e[0])[0]);t=ax(E)-ax(G);R=np.array([[np.cos(t),0,np.sin(t)],[0,1,0],[-np.sin(t),0,np.cos(t)]])*s;T=E.mean(0)-R@G.mean(0)
tgt=P[REF][skin|hair];tr=cKDTree(tgt);H0=W0[(lw==lw[np.flatnonzero(hw)[0]])|hw]
HH=W0[hw];
for it in range(40):  # ضبط الميل على رأس الحاج مع تثبيت الحجم
    X=HH@R.T+T;d,j=tr.query(X);k=(d<np.quantile(d,.6));R2,T2=kab(X[k],tgt[j[k]]);w=.5;R=(R2@R);T=R2@T+T2
R=R/np.cbrt(np.linalg.det(R))*s;T=T+(E.mean(0)-(G.mean(0)@R.T+T))*np.array([1,.6,1]);print('خطأ المطابقة',np.median(tr.query(HH@R.T+T)[0]))
head=HH@R.T+T;A=P[REF][skin]
fr=np.stack([(lambda K:head@K[0].T+K[1])(kab(A,P[f][skin])) for f in range(len(P))])
# الرقعة: الرأس مدوّر 90° في المساحة التي كان فيها الشعر
im=np.asarray(Image.open(D+'p_ihram.webp').convert('RGB')).astype('f4');wk=np.asarray(Image.open(D+'p_work.webp').convert('RGB')).astype('f4');S=im.shape[0];ox,oy,w_,h_=int(.487*S),int(.700*S),768,int(.297*S)
src=wk[:,1024:];uh=uw[hw];uh=np.stack([(uh[:,0]-.5)*2,uh[:,1]],1)
jh=J[hw[J].all(1)];mp=np.full(len(uw),-1);mp[np.flatnonzero(hw)]=np.arange(hw.sum());jh=mp[jh]
# موضع كل نقطة من الصورة في الفراغ، لتلوين فروة الرأس
res=1024;pos=np.full((res,res,3),np.nan,'f4');hd3=W0[hw];cm=np.bincount(lw[hw]).argmax();main=lw[hw]==cm
for a,b_,c in jh[main[jh].all(1)]:
    p=uh[[a,b_,c]]*res;x0,y0=np.floor(p.min(0)).astype(int);x1,y1=np.ceil(p.max(0)).astype(int);xs,ys=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));M=np.array([p[1]-p[0],p[2]-p[0]]).T
    if abs(np.linalg.det(M))<1e-6:continue
    q=np.linalg.solve(M,np.stack([xs.ravel()+.5-p[0][0],ys.ravel()+.5-p[0][1]]));k=(q[0]>=-.02)&(q[1]>=-.02)&(q.sum(0)<=1.02);X=np.clip(xs.ravel()[k],0,res-1);Yy=np.clip(ys.ravel()[k],0,res-1);pos[Yy,X]=(hd3[a]*(1-q[0][k]-q[1][k])[:,None]+hd3[b_]*q[0][k][:,None]+hd3[c]*q[1][k][:,None])
src=cv2.resize(src,(res,res),interpolation=cv2.INTER_AREA);ey=G.mean(0);dx=pos[...,0]-ey[0];y=pos[...,1]-ey[1];z=pos[...,2]
rn=np.random.default_rng(5);n1=cv2.GaussianBlur(rn.random((res,res)).astype('f4'),(0,0),5);n1=(n1-n1.mean())/n1.std();n2=cv2.GaussianBlur(rn.random((res,res)).astype('f4'),(0,0),.8);n2=(n2-n2.mean())/n2.std()
line=np.interp(z,[-.07,-.01,.02,.035,.06,.085,.105,.13],[-.095,-.075,-.005,.012,.030,.056,.066,.072]).astype('f4');hm=np.clip((y-line+n1*.0012+.004)/.022,0,1);hm=np.nan_to_num(hm);hm=hm*hm*(3-2*hm)
front=(np.abs(dx)<.04)&(y>.035)&(y<.06)&(z>.09);tone=np.median(src[front],0);arm=im[int(.24*S):int(.30*S),int(.12*S):int(.22*S)].reshape(-1,3);want=np.median(arm,0);print('لون',tone,want)
clean=tone*(1+.035*n1[...,None]);stub=clean*np.array([.36,.40,.46])*(1+.16*n2[...,None]);lum=np.clip(src.mean(2)/tone.mean(),0,1.15)
# الشعر الداكن خارج الخط يخف إلى ظل
zone=np.nan_to_num(np.clip((y-line+.03)/.03,0,1))*np.nan_to_num((z<.075).astype('f4'));zone=cv2.GaussianBlur(zone,(0,0),6);ear=np.nan_to_num((np.abs(dx)>.076).astype('f4'));lift=(zone*(lum<.62)*(1-cv2.GaussianBlur(ear,(0,0),3)))[...,None];src=src*(1-lift)+clean*.72*lift
out=src*(1-hm[...,None])+stub*hm[...,None];g=(want/tone)**.75;eyes=np.isnan(pos[...,0]);sk=cv2.GaussianBlur((~eyes).astype('f4'),(0,0),4)[...,None];out=out*(1+(g-1)*sk)
from scipy.ndimage import distance_transform_edt as edt
D_,ii=edt(eyes,return_indices=True);fill=eyes&(D_<14);out=np.where(fill[...,None],out[ii[0],ii[1]],out)
rot=np.transpose(out[:,::-1],(1,0,2)) # u'=v ، v'=1-u
im[oy:oy+h_,ox:ox+w_]=cv2.resize(np.ascontiguousarray(rot),(w_,h_),interpolation=cv2.INTER_AREA);Image.fromarray(im.clip(0,255).astype('u1')).save(D+'p_ihram.webp',quality=86,method=6);Image.fromarray(im.clip(0,255).astype('u1')).resize((S//2,S//2),Image.LANCZOS).save(D+'s/p_ihram.webp',quality=84,method=6)
nm=np.asarray(Image.open(D+'p_ihram_n.webp').convert('RGB')).astype('f4');nw=np.asarray(Image.open(D+'p_work_n.webp').convert('RGB')).astype('f4');k=nm.shape[0]/S;q=nw[:,nw.shape[1]//2:]-127.5;q=np.transpose(q[:,::-1],(1,0,2));q=np.stack([q[...,1],-q[...,0],q[...,2]],2)+127.5
nm[int(oy*k):int(oy*k)+int(h_*k),int(ox*k):int(ox*k)+int(w_*k)]=cv2.resize(np.ascontiguousarray(q),(int(w_*k),int(h_*k)),interpolation=cv2.INTER_AREA);Image.fromarray(nm.clip(0,255).astype('u1')).save(D+'p_ihram_n.webp',quality=86,method=6)
UH=np.stack([(ox+uh[:,1]*w_)/S,(oy+(1-uh[:,0])*h_)/S],1)
C0=head[head[:,1]<np.quantile(head[:,1],.12)].mean(0);q=P[REF];neck=(l==comp0)&(q[:,1]>1.33+dY)&(np.hypot(q[:,0]-C0[0],q[:,2]-C0[2])<.105);I=I[~neck[I].any(1)]
# الجلد المغطى بالرداء يُحذف كي لا يبرز منه عند الكتف
cl=(uv[:,0]>.68)&(uv[:,1]<.68)&~drop;bs=np.flatnonzero(l==comp0);cnt=np.zeros(len(bs))
for Pf in P:
    c=Pf[cl][Pf[cl][:,1]>1.1].mean(0);pol=lambda V:(np.arctan2(V[:,0]-c[0],V[:,2]-c[2]),V[:,1],np.hypot(V[:,0]-c[0],V[:,2]-c[2]));a1,y1,r1=pol(Pf[cl]);a2,y2,r2=pol(Pf[bs]);da=np.abs(np.angle(np.exp(1j*(a2[:,None]-a1[None]))));near=(da<.22)&(np.abs(y2[:,None]-y1[None])<.05);cnt+=r2<np.where(near,r1[None],-1).max(1)+.045
hid=np.zeros(len(uv),bool);hid[bs]=(cnt/len(P)>.75)&(P[REF][bs][:,1]>1.10);print('جلد مخفي',hid.sum());I=I[~hid[I].all(1)]
kp=~drop;mk=np.cumsum(kp)-1;I2=mk[I[kp[I].all(1)]];PP=np.concatenate([P[:,kp],fr],1);U=np.concatenate([uv[kp],UH]);FF=np.concatenate([I2,jh+kp.sum()]);used=np.unique(FF);r=np.full(len(U),-1);r[used]=np.arange(len(used));PP=PP[:,used];U=U[used];FF=r[FF]
lo,hi=PP.min((0,1)),PP.max((0,1));b=lambda a:base64.b64encode(a.tobytes()).decode();o={k:v for k,v in m.items() if k not in('pos','uv','idx','lidx','bits','U','X')};o.update(v=PP.shape[1],t=len(FF),lo=lo.tolist(),hi=hi.tolist(),pos=b(np.round((PP-lo)/(hi-lo)*65535).astype('<u2')),uv=b(np.round(np.clip(U,0,1)*65535).astype('<u2')),idx=b(FF.astype('<u2')))
json.dump(o,open(B+'t/p_ihram.json','w'));print('رؤوس',o['v'],'مثلثات',o['t'],'حُذف',drop.sum())
