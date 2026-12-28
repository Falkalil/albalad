"""أهل جدة زمان: السقّا (zsaq) والحمّال (zham) والشيخ بالجبّة (zshk) والولد (zsab) وسائق العربة (zdrv) والنساء بالأبيض (zizr).
الأجسام والرؤوس والحركة من p_bare وp_old وp_boy وp_sbare وp_niqab (Microsoft Rocketbox، رخصة MIT). الفوطة والجبّة والعمائم والأحزمة مبنية هنا.
  python3 tools/unpack.py && python3 tools/work/hum/zaman_people.py && python3 tools/pack.py p_zsaq p_zham p_zshk p_zsab p_zdrv"""
from hb import *
rn=np.random.default_rng(5);AA=lambda d,w:np.clip(.5-d/w,0,1)
def noise(h,w,s):a=cv2.GaussianBlur(rn.random((h,w)).astype('f4'),(0,0),s);return (a-a.mean())/a.std()
def bump(ht,k):
    ht=ht.astype('f4');gx,gy=cv2.Sobel(ht,cv2.CV_32F,1,0,ksize=3)*k,cv2.Sobel(ht,cv2.CV_32F,0,1,ksize=3)*k;q=np.sqrt(gx*gx+gy*gy+1);return np.stack([-gx/q*127+128,gy/q*127+128],-1)
def posmap(uv,I,P,R):
    """موضع كل بكسل من نصف الخامة الأيسر على الجسم"""
    pos=np.full((R,R,3),np.nan,'f4')
    for t in I:
        p=uv[t]*[2*R,R];x0,y0=np.floor(p.min(0)-1).astype(int);x1,y1=np.ceil(p.max(0)+1).astype(int);xs,ys=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));M=np.array([p[1]-p[0],p[2]-p[0]]).T
        if abs(np.linalg.det(M))<1e-6:continue
        q=np.linalg.solve(M,np.stack([xs.ravel()+.5-p[0][0],ys.ravel()+.5-p[0][1]]));k=(q[0]>=-.08)&(q[1]>=-.08)&(q.sum(0)<=1.08)&(xs.ravel()>=0)&(xs.ravel()<R)&(ys.ravel()>=0)&(ys.ravel()<R);pos[ys.ravel()[k],xs.ravel()[k]]=np.stack([1-q[0]-q[1],q[0],q[1]],1)[k]@P[t]
    return pos
def grid(n,m):a=np.arange((n-1)*m).reshape(n-1,m)[:,:-1];return np.concatenate([np.stack([a,a+1,a+m],-1).reshape(-1,3),np.stack([a+1,a+m+1,a+m],-1).reshape(-1,3)])
def skirt(P,ids,y0,y1,rows=13,nt=33,off=.014,flare=.02,H=None):
    """إزار يلتف حول الساقين معًا: غلاف محدّب لكل ارتفاع في كل إطار"""
    F=len(P);th=np.linspace(0,2*np.pi,nt);D=np.stack([np.sin(th),np.cos(th)],1);ys=np.linspace(y0,y1,rows);O=np.zeros((F,rows,nt,3))
    for f in range(F):
        X=P[f][ids]
        for r,y in enumerate(ys):
            s=X[np.abs(X[:,1]-y)<.07][:,[0,2]]
            if len(s)<6:O[f,r]=O[f,r-1];O[f,r,:,1]=y;continue
            c=(s.min(0)+s.max(0))/2;h=((s-c)@D.T).max(0);R=np.full(nt,9.)
            for d in range(-7,8):R=np.minimum(R,np.roll(h[:-1],d)[np.r_[0:nt-1,0]]/np.cos(d*2*np.pi/(nt-1)))   # نصف قطر الغلاف
            R=R+off+flare*(r/(rows-1))**1.5;O[f,r]=np.stack([c[0]+D[:,0]*R,np.full(nt,y),c[1]+D[:,1]*R],1)
        for _ in range(2):q=O[f].copy();q[1:-1]=(O[f][:-2]+2*O[f][1:-1]+O[f][2:])/4;O[f]=q
        k=O[f][:,:-1].copy();k=(np.roll(k,1,1)+2*k+np.roll(k,-1,1))/4;O[f][:,:-1]=k;O[f][:,-1]=O[f][:,0]
    return O.reshape(F,-1,3),grid(rows,nt),np.stack([(np.tile(th,(rows,1))/(2*np.pi)*.496+.002),np.tile(np.linspace(.503,.997,rows)[:,None],(1,nt))],-1).reshape(-1,2)
def build(name,base,RF,sk=None,wrap=None,paint=None,skpaint=None,hold=False,K=1.,bits=3,drop=()):
    m,P,uv,I=person(base);tx=base.replace('p_s','p_') if base in('p_sbare',) else base;F=len(P);l=comp(I,len(uv));sz=np.bincount(l);C=len(sz);mn=np.array([uv[l==c].min(0) for c in range(C)]);mx=np.array([uv[l==c].max(0) for c in range(C)]);boy=base=='p_boy'
    body=[c for c in range(C) if mx[c][0]<.505];eyes=[c for c in range(C) if sz[c]==73];cap=[] if boy else [c for c in range(C) if mn[c][0]>.55 and mn[c][1]>.63 and sz[c]!=73 and P[RF][l==c][:,1].min()>P[RF][np.isin(l,eyes)][:,1].mean()]
    print(name,'قطع الكوفية',[(int(sz[c]),mn[c].round(2).tolist()) for c in cap]);keep=~np.isin(l,cap);G=P.copy();ref=G[RF];R0=1024
    bi,bf=take(keep,I);PT=[(G[:,bi],uv[bi]*[1,.5],bf)]
    if sk:
        ids=np.isin(l,body)&(ref[:,1]<1.15)
        big=.2 if not boy else .15;ids&=~np.isin(l,[c for c in body if abs(ref[l==c][:,0].mean())>big and ref[l==c][:,1].mean()>.55])   # بلا الأكمام واليدين
        O,gf,gu=skirt(G,np.flatnonzero(ids),*sk[:2],off=sk[2],flare=sk[3]);PT.append((O,gu,gf))
    rg=np.isin(l,eyes);TH=[kab(ref[rg],G[f][rg]) for f in range(F)]
    if not np.isfinite(TH[1][0]).all() or rg.sum()<20:raise SystemExit('عينان')
    hd=l==max((c for c in range(C) if mn[c][0]>.49),key=lambda c:sz[c]);ey=ref[rg].mean(0);hq=np.flatnonzero(hd&(ref[:,1]>ey[1]-.06));TH=[kab(ref[hq],G[f][hq]) for f in range(F)]
    ride=lambda X:np.stack([X@r.T+t for r,t in TH]);X0=ref[hd];top=X0[X0[:,1]>ey[1]+.03];cx,cz=(top.min(0)+top.max(0))[[0,2]]/2;rx,rz=(top.max(0)-top.min(0))[[0,2]]/2;w=dict(turns=4.2,h=.080,b=.024,r=-.002,y=.040,tail=0,kufi=1,tilt=.95);w.update(wrap or {});rz+=.006
    NT,NS=65,30;th=np.linspace(0,2*np.pi,NT);TT,SS=np.meshgrid(th,np.linspace(0,1,NS+1));phase=lambda t,s:s*w['turns']+w['tilt']*np.cos(t+.5)+.42*np.cos(2*t+.6)+2.2
    if w['turns']:
        f=np.abs(np.sin(np.pi*phase(TT,SS)))**.55*smo(0,.06,SS)*smo(1,.93,SS);b=np.sin(np.pi*np.clip(SS*.97+.03,0,1))**.75;r=w['r']+w['b']*b+.0065*f-.014*smo(.8,1,SS)
    else:r=w['r']+.004+0*SS;f=0*SS
    y=ey[1]+w['y']+.004*np.cos(TT)-.016*(1-np.cos(TT))/2+w['h']*SS+.004*np.sin(TT+.8)*SS;WP=np.stack([cx+(rx+r)*np.sin(TT),y,cz+(rz+r)*np.cos(TT)],-1);WP[:,-1]=WP[:,0];PT.append((ride(WP.reshape(-1,3)),np.stack([.502+TT/(2*np.pi)*.496,.502+SS*.296],-1).reshape(-1,2),grid(NS+1,NT)))
    rk=np.linspace(1,0,7);ring=WP[-1];c0=ring.mean(0);dome=.036 if w['turns'] else .016;KP=np.stack([np.stack([c0[0]+(ring[:,0]-c0[0])*q*(1.03 if w['turns'] else 1),ring[:,1]*q+c0[1]*(1-q)-(.012 if w['turns'] else 0)+dome*np.sqrt(max(0,1-q**2.4)),c0[2]+(ring[:,2]-c0[2])*q*(1.03 if w['turns'] else 1)],-1) for q in rk]);PT.append((ride(KP.reshape(-1,3)),np.concatenate([np.stack([.625+.115*q*np.sin(th),.905+.09*q*np.cos(th)],-1) for q in rk]),grid(7,NT)))
    if w['tail']:   # طرف الغترة يتدلى على الكتف
        n,k=12,7;q=[]
        for i in range(n):
            t=i/(n-1);c=np.array([cx+(rx+.022)*np.sin(w['tail'])*(1+.10*t),ey[1]+.05-.36*t,cz+(rz+.020)*np.cos(w['tail'])*(1+.25*np.sin(t*2.2))-.075*smo(.35,.9,t)]);tn=np.array([np.cos(w['tail']),0,-np.sin(w['tail'])]);nr=np.array([np.sin(w['tail']),0,np.cos(w['tail'])])
            for j in range(k):s=j/(k-1)*2-1;q.append(c+tn*s*(.040+.035*t)+nr*(.012*np.cos(s*2.5+t*3)))
        q=np.array(q);tr=np.stack([q@(r.T)+t for r,t in TH]);ch=np.flatnonzero(np.isin(l,body)&(ref[:,1]>1.25*ref[:,1].max()/1.81)&(np.abs(ref[:,0])<.12));TC=[kab(ref[ch],G[f][ch]) for f in range(F)];bd=np.stack([q@r.T+t for r,t in TC]);W=np.repeat(smo(.25,.8,np.linspace(0,1,n)),k)[None,:,None];U=np.stack([.76+.23*np.tile(np.linspace(0,1,k),n),.815+.17*np.repeat(np.linspace(0,1,n),k)],1);PT.append((tr*(1-W)+bd*W,U,grid(n,k)))
    # ---------- الخامة ----------
    A=2048;h=A//2;rd=lambda n:np.asarray(Image.open(D+n+'.webp').convert('RGB')).astype('f4');o=cv2.resize(rd(tx),(A,h),interpolation=cv2.INTER_AREA);on=cv2.resize(rd(tx+'_n'),(A,h));im=np.zeros((A,A,3),'f4');nm=np.zeros((A,A,3),'f4');nm[:]=(128,128,232);im[:h]=o;nm[:h]=on
    pos=posmap(uv,I[np.isin(l[I[:,0]],body)],ref,R0);x,y_,z=[pos[...,i] for i in range(3)];src=im[:h,:h].copy();lum=src.mean(2);sat=(src.max(2)-src.min(2))/np.maximum(src.max(2),1);skin=(sat>.32)&(src[...,0]>src[...,2]*1.35)&(lum>45)
    if paint:im[:h,:h]=paint(src,x,y_,z,lum,skin,noise(R0,R0,.8),nm[:h,:h])
    if skpaint:
        yy,xx=np.mgrid[0:h,0:h].astype('f4');tt=((xx+.5)/A-.002)/.496*2*np.pi;v=((yy+.5)/A-.003)/.494;Y=sk[0]+(sk[1]-sk[0])*v;fold=np.sin(tt*7+np.sin(v*3)*1.2)*.5+np.sin(tt*13-v*2)*.3;im[h:,:h]=skpaint(tt,Y,v)*(1+.05*fold+.02*noise(h,h,.8))[...,None];nm[h:,:h,:2]=bump(fold*5+.15*noise(h,h,.8),.35)
    hT=int(.30*A);yy,xx=np.mgrid[0:hT,0:h].astype('f4');tt=((xx+.5)/A-.002)/.496*2*np.pi;ss=((yy+.5)/A-.002)/.296;ph=phase(tt,ss) if w['turns'] else ss;c,g=w['tex'](tt/(2*np.pi)*.64,ph,ss);im[h:h+hT,h:]=c*((.58+.42*np.clip(np.abs(np.sin(np.pi*ph))*2.4,0,1)**.8)[...,None] if w['turns'] else 1);nm[h:h+hT,h:,:2]=bump(g+.15*noise(hT,h,.7),.45)
    y0=int(.80*A)+4;yy,xx=np.mgrid[y0:A,h:h+h//2].astype('f4');kx,ky=((xx+.5)/A-.625)/.115,((yy+.5)/A-.905)/.09;r=np.hypot(kx,ky);an=np.arctan2(ky,kx);kc=np.array(w.get('cap',(236,232,222)),'f4');dt=np.clip((.24-np.abs((r*8)%1-.5))*5,0,1)*(.5+.5*np.cos(an*np.round(r*8)*6));im[y0:,h:h+h//2]=kc*(1-.18*dt*w['kufi'])[...,None]*(1-.35*smo(.86,1.,r) if w['turns'] else 1+0*r)[...,None]
    yy,xx=np.mgrid[y0:A,h+h//2:A].astype('f4');u,v=((xx+.5)/A-.76)/.23,((yy+.5)/A-.815)/.17;c,g=w['tex'](u*.13,v*12.,v);im[y0:,h+h//2:]=c
    im=np.clip(im,0,255).astype('u1');nm=np.clip(nm,0,255).astype('u1');Ia,Na=Image.fromarray(im),Image.fromarray(nm);Ia.resize((1536,1536),Image.LANCZOS).save(D+name+'.webp',quality=80,method=6);Na.resize((768,768),Image.LANCZOS).save(D+name+'_n.webp',quality=80,method=6);Ia.resize((1024,1024),Image.LANCZOS).save(D+'s/'+name+'.webp',quality=78,method=6);Na.resize((512,512),Image.LANCZOS).save(D+'s/'+name+'_n.webp',quality=78,method=6)
    Pn=np.concatenate([p[0] for p in PT],1)*K;UV=np.concatenate([p[1] for p in PT]);ix=[];b=0
    for p in PT:ix.append(p[2]+b);b+=len(p[1])
    ix=np.concatenate(ix);UV=UV.clip(0,1);lo,hi=Pn.reshape(-1,3).min(0),Pn.reshape(-1,3).max(0);b64=lambda a:base64.b64encode(a.tobytes()).decode();J=dict(ci=[[c[0],c[1],c[2]*K] for c in m['ci']],n=2,v=len(UV),f=F,t=len(ix),lo=lo.tolist(),hi=hi.tolist(),stride=m['stride']*K,h=float(Pn[RF][:,1].max()),rb=1,ride=0,pos=b64(np.round((Pn-lo)/(hi-lo)*65535).astype('<u2')),uv=b64(np.round(UV*65535).astype('<u2')),idx=b64(ix.astype('<u2')))
    if hold=='top':q=np.flatnonzero(UV[:,1]>.81);q=q[(UV[q,0]>.5)&(UV[q,0]<.75)];J['hold']=np.stack([Pn[:,q,0].mean(1),Pn[:,q,1].max(1),Pn[:,q,2].mean(1)],1).round(3).ravel().tolist()
    elif hold:hq=[c for c in body if sz[c]>400 and ref[l==c][:,1].max()<1.15];hq=min(hq,key=lambda c:ref[l==c][:,0].mean());J['hold']=(P[:,l==hq].mean(1)*K).round(3).ravel().tolist()
    json.dump(J,open(B+'t/'+name+'.json','w'));print(name,'رؤوس',len(UV),'مثلثات',len(ix),'طول',round(J['h'],3));np.savez('/tmp/'+name+'.npz',P=Pn,UV=UV,I=ix,im=im);return m
# ---------- الأقمشة ----------
def plaid(u,v,base,lines):
    """مربعات منسوجة: u وv بالمتر"""
    c=np.zeros(u.shape+(3,),'f4');c[:]=base
    for q in(u,v):
        for per,off,wd,col,a in lines:d=np.abs((q/per+off)%1-.5)*per;c+= (np.array(col,'f4')-c)*(AA(d-wd/2,.0015)*a)[...,None]
    return c
def shemagh(bg,fg):
    def t(a,ph,s):
        q=.013;u=(a/q)%1-.5;v=(ph*.030/q)%1-.5;g=np.clip((.33-np.maximum(np.abs(u+v),np.abs(u-v)))*7,0,1);g=np.maximum(g,AA((np.abs(u)-.05)*q,.0008)*.8);g=np.maximum(g,AA((np.abs(v)-.05)*q,.0008)*.8);return np.array(bg,'f4')*(1-g[...,None])+np.array(fg,'f4')*g[...,None],g*.6
    return t
def plainw(col):return lambda a,ph,s:(np.array(col,'f4')*(1+.03*noise(*a.shape,.9)+.03*noise(*a.shape,7))[...,None],0*a)
def floral(bg,cs):
    def t(a,ph,s):
        c=np.zeros(a.shape+(3,),'f4');c[:]=bg;H=0*a
        for i,(col,per,r) in enumerate(cs):
            row=np.floor(ph*3+i*.37);u=((a/per+row*.5+i*.31)%1-.5)*per;v=((ph*3+i*.37)%1-.5)*.010;an=np.arctan2(v,u);k=AA(np.hypot(u,v)-r*(.72+.28*np.cos(an*5)),.0014);c=c*(1-k[...,None])+np.array(col,'f4')*k[...,None];H=np.maximum(H,k)
        return c,H*.5
    return t
sash=lambda y,c,w:np.nan_to_num(np.abs(y-c)<w).astype(bool)
def fabric(src,lum,mask,col,k=.7):
    f=np.clip(lum/np.median(lum[mask]),.5,1.25)**k;return np.array(col,'f4')*f[...,None]
WHITE=(226,223,213)
def p_saq(s,x,y,z,lum,skin,n,nm):
    o=s.copy();m=~skin&(lum>95);o[m]=fabric(s,lum,m,WHITE)[m];return o
BR=[(.105,0,.050,(70,38,20),.55),(.105,.5,.012,(232,214,170),.75),(.105,.32,.006,(238,226,190),.6),(.105,.75,.004,(30,18,12),.8)]
def s_saq(t,Y,v):
    c=plaid(t*.17,Y,(158,104,48),BR);k=smo(.965,.972,Y);g=np.array((28,92,52),'f4')*(1+.10*np.sin(Y*300+np.sin(t*3)*2))[...,None];c=c*(1-k[...,None])+g*k[...,None];return c*(1-.35*np.exp(-np.abs(Y-.965)/.012))[...,None]
def p_ham(s,x,y,z,lum,skin,n,nm):
    o=s.copy();m=~skin&(lum>95);o[m]=fabric(s,lum,m,(236,234,227))[m];return o
def belt(t,Y,y0,y1):
    a=t*.17;v=(Y-y0)/(y1-y0);c=np.zeros(Y.shape+(3,),'f4');c[:]=(58,26,20);q=((a/.036)%1-.5);e=np.abs(v-.5)*2;d=np.abs(q)*2+e*1.15
    for r,col in((.98,(196,60,34)),(.72,(222,164,52)),(.46,(30,84,120)),(.22,(236,220,180))):k=np.clip((r-d)*9,0,1);c=c*(1-k[...,None])+np.array(col,'f4')*k[...,None]
    q=((a/.009)%1-.5);k=np.clip((.32-np.hypot(q,(e-.86)*4))*7,0,1);c=c*(1-k[...,None])+np.array((226,176,70),'f4')*k[...,None];k=smo(.93,.96,e);return c*(1-k[...,None])+np.array((34,18,14),'f4')*k[...,None]
def s_ham(t,Y,v):
    c=np.zeros(Y.shape+(3,),'f4');c[:]=(236,234,227);k=((Y>.99)&(Y<1.09))[...,None];return np.where(k,belt(t,Y,.99,1.09),c*(1-.4*np.exp(-np.clip(.99-Y,0,1)/.015))[...,None])
COAT=(38,34,33)
def p_shk(s,x,y,z,lum,skin,n,nm):
    o=s.copy();m=~skin&(lum>60);o[m]=fabric(s,lum,m,(222,216,200))[m];X=np.abs(np.nan_to_num(x));Y=np.nan_to_num(y);w=np.interp(Y,[.9,1.2,1.5],[.045,.050,.030]);c=m&(Y>.95)&~((np.nan_to_num(z)>.02)&(X<w));o[c]=fabric(s,lum,c,COAT,.9)[c];e=m&(Y>.95)&(np.nan_to_num(z)>.02)&(np.abs(X-w-.006)<.004);o[e]=(92,70,44);return o
def s_shk(t,Y,v):
    d=np.minimum(t,2*np.pi-t);w=.27+.05*v;k=smo(w,w+.02,d)[...,None];c=np.array((222,216,200),'f4')*(1-k)+np.array(COAT,'f4')*k;e=np.exp(-((d-w-.03)/.012)**2)[...,None];return c*(1-e*.8)+np.array((92,70,44),'f4')*e*.8
def strp(q):
    k=(q/.030)%1;c=np.zeros(q.shape+(3,),'f4');c[:]=(222,212,188);a=AA((np.abs(k-.5)-.17)*.030,.0015)[...,None];c=c*(1-a)+np.array((112,104,98),'f4')*a;a=AA((np.abs(k-.02)-.03)*.030,.0012)[...,None];return c*(1-a)+np.array((140,60,44),'f4')*a
def p_sab(s,x,y,z,lum,skin,n,nm):
    Y=np.nan_to_num(y);o=s.copy();b=~skin;o[b]=(strp(Y)*np.clip(.86+lum/lum[b].mean()*.12,.7,1.15)[...,None])[b];leg=b&(Y<.62)&(np.abs(np.nan_to_num(x))<.2);o[leg]=fabric(s,lum,leg,(214,206,188),.4)[leg];ft=b&(Y<.10);o[ft]=np.array((150,98,68))*(1+.05*n[ft][:,None]);nm[ft]=(128,128,170);nm[b&~ft,2]=228;return o
if __name__=='__main__':
    W=sys.argv[1:]
    go=lambda k:not W or k in W
    tail=dict(tail=2.5)
    if go('zsaq'):build('p_zsaq','p_bare',12,(1.075,.27,.013,.03),dict(turns=2.6,h=.072,b=.017,y=.036,tex=shemagh((228,224,214),(34,30,34)),cap=(150,146,142),kufi=0,**tail),p_saq,s_saq)
    if go('zdrv'):build('p_zdrv','p_sbare',1,None,dict(turns=2.6,h=.072,b=.017,y=.036,tex=shemagh((230,226,216),(150,34,34)),cap=(190,130,126),kufi=0,**tail),lambda s,x,y,z,lum,skin,n,nm:np.where((~skin&(lum>95))[...,None],fabric(s,lum,~skin&(lum>95),(176,190,196)),s))
    if go('zham'):build('p_zham','p_bare',12,(1.10,.17,.013,.035),dict(turns=3.4,h=.074,b=.026,y=.036,tex=floral((64,74,40),[((206,176,92),.026,.0040),((150,46,34),.034,.0032),((226,214,178),.020,.0018)]),cap=(214,204,176)),p_ham,s_ham,hold='top')
    if go('zshk'):build('p_zshk','p_old',12,(1.02,.20,.020,.055),dict(turns=4.6,h=.092,b=.036,y=.036,tex=plainw((236,233,224)),cap=(226,222,210)),p_shk,s_shk,hold=True)
    if go('zsab'):build('p_zsab','p_boy',12,(.80,.34,.012,.035),dict(turns=0,h=.050,b=0,r=.004,y=.055,tex=lambda a,ph,s:(plaid(a*2,s*.12,(158,70,60),[(.016,0,.004,(238,214,190),.8)]),0*a),cap=(158,70,60)),p_sab,lambda t,Y,v:strp(Y),K=.98)
    if go('zizr'):   # الإزار الأبيض: خامة p_niqab نفسها بقماش أبيض
        a=np.asarray(Image.open(D+'p_niqab.webp').convert('RGBA')).astype('f4');H_,W_=a.shape[:2];l_=a[...,:3].mean(2);sat=a[...,:3].max(2)-a[...,:3].min(2);yy,xx=np.mgrid[0:H_,0:W_];m=(sat<26)&~((xx>W_*.5)&(yy<H_*.5));f=np.clip(l_/max(np.median(l_[m&(l_>3)]),6),.2,2.4);c=np.array((232,226,212),'f4')*(.66+.34*np.clip(f*.75,0,1.15))[...,None];a[...,:3]=np.where(m[...,None],c,a[...,:3]);im=Image.fromarray(np.clip(a,0,255).astype('u1'));im.save(D+'p_zizr.webp',quality=80,method=6,exact=True);im.resize((W_//2,H_//2),Image.LANCZOS).save(D+'s/p_zizr.webp',quality=80,method=6,exact=True)
