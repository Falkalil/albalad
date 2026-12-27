import sys,os,json,base64;sys.path.insert(0,'/home/claude/work/hum');import numpy as np,cv2
from info import load;from face import rast
from scipy.spatial import cKDTree
from PIL import Image
import bpy
CWD='/home/claude/work/carx/';cw=os.getcwd()
os.chdir('/home/claude/work/hum');import cast;os.chdir(cw);bpy.ops.wm.read_factory_settings(use_empty=True)
CF=dict(sedan=dict(L=4.85,ys=.95,ax=(.607,-.542),ay=-.162,R=.146,wk=.94,lat=.255),suv=dict(L=4.98,ys=.95,ax=(.5825,-.534),ay=-.233,R=.183,wk=.86,lat=.26),pickup=dict(L=5.2,ys=.97,ax=None,ay=None,R=None,wk=1.,lat=.22))
OUT={}
for n,cf in CF.items():
    P,N,U,F,c,r,nm,node,m=load(n+'.glb');S=2048;ord_=np.argsort(-(abs((lambda e,f:e[:,0]*f[:,1]-e[:,1]*f[:,0])(U[F[:,1]]-U[F[:,0]],U[F[:,2]]-U[F[:,0]]))+1e-12)/(np.linalg.norm(np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]),axis=1)+1e-9));Fo=F[ord_];v,k=rast((U*S)[Fo],np.concatenate([P,N],1)[Fo],S,S);C=np.array(c.resize((S,S)),np.float32);R=np.array(r.resize((S,S)),np.float32);M=np.array(nm.resize((S,S)),np.float32)
    from scipy.ndimage import distance_transform_edt as edt;ID=edt(~k,return_distances=False,return_indices=True);nf=lambda x:x[ID[0],ID[1]];C=nf(C);R=nf(R);M=nf(M)
    X,Y,Z,nx,ny,nz=[v[...,i] for i in range(6)];fr=k&(Z>.55)&(nz>-.1);bk=k&(Z<-.6)&(nz<.25);lum=C@np.array([.3,.59,.11],np.float32);W=np.array([.3,.59,.11])
    if n=='pickup': # مراكز العجلات من أخفض نقاط الإطار
        q=(abs(P[:,0])>.24)&(P[:,1]<-.2);zc=[np.median(P[q&(P[:,2]>0),2]),np.median(P[q&(P[:,2]<0),2])];y0=P[:,1].min();rr=[]
        for z in zc:
            t=P[(abs(P[:,0])>.27)&(P[:,1]<y0+.12)&(abs(P[:,2]-z)<.25)];rr.append((t[:,2].max()-t[:,2].min())/2)
        zc=[(lambda t:(t[:,2].max()+t[:,2].min())/2)(P[(abs(P[:,0])>.27)&(P[:,1]<y0+.10)&(abs(P[:,2]-z)<.25)]) for z in zc];cf['ax']=zc;cf['R']=min(.165,min(rr)*1.02);cf['ay']=y0+cf['R'];print('pickup',cf)
    whl=np.zeros((S,S),bool)
    for z in cf['ax']:whl|=k&(np.hypot(Y-cf['ay'],Z-z)<cf['R']*1.03)&(abs(X)>cf['lat'])
    def fill(q,col,rough=110,metal=8,flat=True):
        C[q]=col;R[q]=[255,rough,metal]
        if flat:M[q]=[128,128,255]
    def copy(q,shift=None,mirror=False):
        Q=np.stack([X[q],Y[q],Z[q]],1)
        if mirror:Q[:,0]*=-1
        else:Q=Q+shift
        g=(fr if Z[q].mean()>0 else bk)&~q;t=cKDTree(np.stack([X[g],Y[g],Z[g]],1));_,i=t.query(Q);C[q]=C[g][i];R[q]=R[g][i];M[q]=[128,128,255]
    if n=='sedan':
        paint=np.array([193,194,196.]);fill(fr&(abs(X+.012)<.030)&(Y>.0)&(Y<.034),paint,102,11)
        top=.004-.03*np.clip((abs(X)-.12)/.09,0,1);bot=-.082+.035*np.clip((abs(X)-.13)/.075,0,1);g=fr&(abs(X)<.200)&(Y>bot)&(Y<top)&((lum<150)|(abs(X)<.045)&(Y>-.078)&(Y<-.004));b=(Y*85)%1;fill(g,[16,16,18],120,10);fill(g&(b<.34),[92,94,98],70,200)
        hl=fr&(X<-.17)&(X>-.36)&(Y>-.045)&(Y<.04)&((C[...,2]-C[...,0]>9)|(lum<120)|(lum>222));copy(cv2.dilate(hl.astype('u1'),np.ones((5,5)))>0,mirror=True)
        t=bk&(Y>.028)&(Y<.128)&(Z<-.7);fill(t,paint,102,11);lt=.150+.05*np.clip((.07-Y)/.04,0,1);t=t&(abs(X)>lt)&(Y>.038)&(Y<.112);fill(t,[118,10,12],50,10);fill(t&(abs(Y-.076)<.010),[190,36,30],50,10);fill(t&(abs(Y-.049)<.006)&(abs(X)<.27),[205,200,196],50,10);fill(bk&(abs(X)<.15)&(abs(Y-.072)<.004),[60,62,64],80,120)
        PL=[(bk,-.056,-.008),(fr,-.170,-.126)];LB=dict(h=[-.05,.045,.17],t=[.038,.112,.15])
    if n=='suv':
        paint=np.array([64,67,71.]);q=k&(abs(X+.004)<.062)&(Y>-.02)&(Y<.078)&(Z>.74);print('شعار',q.sum(),Z[q].min(),Z[q].max());b=((Y+.028)*62)%1;fill(q,[20,21,23],120,10);fill(q&(b<.42),[176,179,184],70,190)
        t=bk&(Y>.04)&(Y<.185)&(abs(X)>.24)&(C[...,0]>C[...,1]*1.12);fill(cv2.dilate(t.astype('u1'),np.ones((9,9)))>0,paint,129,29);t=k&(Z<-.72)&(Y>.052)&(Y<.172)&(abs(X)>.292)&(nz<.4);fill(t,[120,10,12],50,10);fill(t&(abs(Y-.085)<.012),[205,120,40],50,10);fill(t&(abs(Y-.14)<.02),[185,30,26],50,10)
        PL=[(bk,-.004,.044),(fr,-.108,-.062)];LB=dict(h=[.02,.085,.22],t=[.052,.172,.28])
    if n=='pickup':
        paint=np.array([212,189,157.]);t=bk&(Y>-.05)&(Y<.07)&(abs(X)>.20)&(C[...,0]>C[...,2]*1.5);fill(cv2.dilate(t.astype('u1'),np.ones((9,9)))>0,paint,116,2);t=k&(Z<-.86)&(Y>-.036)&(Y<.052)&(abs(X)>.305)&(nz<.5);fill(t,[126,12,12],50,10);fill(t&(abs(Y-.03)<.010),[205,120,40],50,10);fill(t&(abs(Y+.02)<.008),[205,202,196],50,10)
        PL=[(bk,-.112,-.072),(fr,-.142,-.098)];LB=dict(h=[-.03,.075,.24],t=[-.036,.052,.29])
    for q,a,b in PL: # لوحة فارغة بلا كتابة
        h=(b-a)/2;fill(q&(abs(X)<.092)&(Y>a)&(Y<b)&(abs(nz)>.35),[34,34,36],120,20);fill(q&(abs(X)<.087)&(Y>a+.005)&(Y<b-.005)&(abs(nz)>.35),[222,222,216],90,10)
    rb=nf(np.where(k,R[...,1],0));rb=cv2.GaussianBlur(rb,(0,0),2.5);gl=k&(rb<(76 if n!='suv' else 94))&(Y>(.10 if n!='sedan' else .11))&~whl
    if n=='suv':gl|=bk&(Y>.185)&(Y<.318)&(abs(X)<.285-.25*np.clip(Y-.26,0,1))&(Z<-.55)
    gl=nf(gl.astype(np.float32));C=C*(1-gl[...,None]*.88)+np.array([24,28,32])*gl[...,None]*.88;R[...,1]=R[...,1]*(1-gl)+26*gl;R[...,2]*=1-gl
    # قناع الدهان: لون قريب من لون الهيكل وخشونة تخالف الزجاج، بلا عجلات
    lum=C@W.astype(np.float32);pl=paint@W;sat=C.max(2)-C.min(2);ps=paint.max()-paint.min();q=lum/pl
    a=np.clip((q-(.52 if n!='suv' else .60))/.14,0,1)*np.clip(((1.30 if n!='suv' else 1.75)-q)/.15,0,1)*np.clip((26-abs(sat-ps))/12,0,1)*np.clip((R[...,1]-(74 if n!='suv' else 88))/16,0,1)*np.clip((95-R[...,2])/30,0,1);a[whl]=0
    if n=='suv':
        lo_=cv2.GaussianBlur(nf(lum),(0,0),2);a=(k&~whl&(lo_>34)&(lo_<128)&(R[...,2]<95)&(Y>-.245)&~((ny<-.6)&(Y<-.05))).astype(np.float32);a[fr&(Y>-.03)&(Y<.092)&(Z>.74)&(abs(X)<.38)]=0;a[fr&(Y>-.17)&(Y<-.10)&(abs(X)>.225)&(lum>105)]=0;a[(C[...,0]>C[...,2]*1.6)]=0;a=nf(a);a[whl|(gl>.5)]=0
        for q_,a_,b_ in PL:a[q_&(abs(X)<.094)&(Y>a_-.002)&(Y<b_+.002)]=0
        a[k&(Z<-.72)&(Y>.050)&(Y<.174)&(abs(X)>.290)&(nz<.4)]=0
    if n=='pickup':a[(k)&(abs(X)<.30)&(Z<.05)&(Y<.12)&(ny>-.5)&(abs(nz)<.95)&(Z>-.93)&(lum<150)]=0
    a=nf((a*(1-gl)).astype(np.float32));C=nf(C);R=nf(R);M=nf(M)
    # الدهان محايد: الإضاءة النسبية فقط، واللون يأتي من السيارة نفسها
    lp=cv2.GaussianBlur(lum,(0,0),22);rel=nf(np.clip(lum/np.maximum(lp,20),.72,1.12))*np.clip(1+(lp/pl-1)*(.35 if n!='suv' else .10),.8,1.1)*178;C=C*(1-a[...,None])+rel[...,None]*a[...,None]
    free=cv2.erode((~k).astype('u1'),np.ones((3,3)));I=cv2.integral(free);bs=30;tot=I[bs:,bs*2:]-I[:-bs,bs*2:]-I[bs:,:-bs*2]+I[:-bs,:-bs*2];yy,xx=np.unravel_index(tot.argmax(),tot.shape);print(n,'فراغ',tot.max(),bs*bs*2)
    for j,(col,ro,me) in enumerate((([16,17,19],140,10),([188,191,196],60,215))):sl=(slice(yy,yy+bs),slice(xx+j*bs,xx+j*bs+bs));C[sl]=col;R[sl]=[255,ro,me];a[sl]=0;M[sl]=[128,128,255]
    UVK=[((xx+bs*(j+.5))/S,(yy+bs*.5)/S) for j in(0,1)]
    sv=lambda x,f,s,q=88:Image.fromarray(np.clip(x,0,255).astype('u1')).resize((s,s),Image.LANCZOS).save('/home/claude/work/b4/t/'+f,quality=q)
    Z_=1536 if n=='suv' else 1024;sv(C,f'car_{n}.jpg',Z_);sv(np.stack([a*255,R[...,1],R[...,2]],2),f'car_{n}_m.jpg',Z_,90);sv(M,f'car_{n}_n.jpg',1024,90)
    if n=='suv':
        q=(abs(P[:,0]+.004)<.055)&(P[:,1]>-.015)&(P[:,1]<.075)&(P[:,2]>.80);e=(abs(P[:,0]+.004)>.055)&(abs(P[:,0]+.004)<.12)&(P[:,1]>-.03)&(P[:,1]<.09)&(P[:,2]>.85);kt=cKDTree(P[e][:,1:2]);_,i=kt.query(P[q][:,1:2],k=12);P=P.copy();P[q,2]=np.median(P[e][i][:,:,2],1)
    # العجلات
    wv=np.zeros(len(P),int)
    for j,z in enumerate(cf['ax']):wv[(np.hypot(P[:,1]-cf['ay'],P[:,2]-z)<cf['R']*1.03)&(abs(P[:,0])>cf['lat'])]=j+1
    wt=np.where((wv[F]==wv[F][:,:1]).all(1),wv[F][:,0],0);s=cf['L']/(P[:,2].max()-P[:,2].min());R0=cf['R']*cf['wk'];ay=R0*s
    def tr(Q,w):
        Q=Q.copy()
        if w:z=cf['ax'][w-1];Q[:,1]=(Q[:,1]-cf['ay'])*cf['wk'];Q[:,2]=(Q[:,2]-z)*cf['wk']+z
        else:Q[:,1]=(Q[:,1]-cf['ay'])*cf['ys']
        G=np.stack([Q[:,2]*s,Q[:,1]*s+ay,-Q[:,0]*s],1);return G
    D=dict(ax=[round(z*s,3) for z in cf['ax']],R=round(ay,3),lb=dict(h=[round((LB['h'][0]-cf['ay'])*cf['ys']*s+ay,3),round((LB['h'][1]-cf['ay'])*cf['ys']*s+ay,3),round(LB['h'][2]*s,3)],t=[round((LB['t'][0]-cf['ay'])*cf['ys']*s+ay,3),round((LB['t'][1]-cf['ay'])*cf['ys']*s+ay,3),round(LB['t'][2]*s,3)]))
    for lod,tg in(('hi',(14600 if n=='suv' else 9000,900)),('lo',(1500,170))):
        A=[];UU=[];FF=[];WW=[];b=0
        for w in(0,1,2):
            for sd in((0,) if w==0 else (1,-1)):
                t=F[wt==w];
                if w:t=t[(P[t][:,:,0].mean(1)*sd)>0]
                u_,iv=np.unique(t,return_inverse=True);Q,Uv,Ft,_=cast.decim(P[u_],iv.reshape(-1,3),U[u_],tg[0] if w==0 else tg[1]);A.append(tr(Q,w));UU.append(Uv);FF.append(Ft+b);WW.append(np.full(len(Q),w));b+=len(Q)
        if n=='suv':
            xs=np.linspace(-.198,.198,13);fv=P[(P[:,2]>.78)&(P[:,1]>-.03)&(P[:,1]<.075)];zf=np.array([np.quantile(fv[abs(fv[:,0]-x)<.03][:,2],.97) for x in xs]);zf=np.convolve(np.r_[zf[0],zf,zf[-1]],[.25,.5,.25],'valid')
            def slab(y0_,y1_,o0,o1,uvk):
                g=[]
                for x,z in zip(xs,zf):g+=[(x,y0_,z+o0),(x,y0_,z+o1),(x,y1_,z+o1),(x,y1_,z+o0)]
                f=[]
                for i in range(len(xs)-1):
                    for e in range(4):a0=i*4+e;a1=i*4+(e+1)%4;b0=a0+4;b1=a1+4;f+=[(a0,b0,b1),(a0,b1,a1)]
                f+=[(0,1,2),(0,2,3)];m_=len(xs)*4-4;f+=[(m_,m_+2,m_+1),(m_,m_+3,m_+2)];return np.array(g,float),np.array(f)
            for y0_,y1_,o0,o1,q_ in [(-.028,.072,-.02,.004,0)]+[(y,y+.0085,.0,.014,1) for y in (-.024,-.004,.016,.036,.056)]+[(.066,.074,.0,.016,1)]:
                g,f=slab(y0_,y1_,o0,o1,q_);A.append(tr(g,0));UU.append(np.tile(UVK[q_],(len(g),1)));FF.append(f+b);WW.append(np.zeros(len(g),int));b+=len(g)
        A=np.concatenate(A);UU=np.concatenate(UU);FF=np.concatenate(FF);WW=np.concatenate(WW);b6=lambda a:base64.b64encode(a.tobytes()).decode()
        fn=np.cross(A[FF[:,1]]-A[FF[:,0]],A[FF[:,2]]-A[FF[:,0]]);kk=np.unique(np.round(A,3),axis=0,return_inverse=True)[1].ravel();un=fn/np.maximum(np.linalg.norm(fn,axis=1,keepdims=True),1e-9);vn=np.zeros((kk.max()+1,3));[np.add.at(vn,kk[FF[:,i]],fn) for i in range(3)];nn=vn[kk];nn/=np.maximum(np.linalg.norm(nn,axis=1,keepdims=True),1e-9)
        D[lod]=dict(p=b6(np.round(A*8000).astype('<i2')),n=b6(np.round(nn*127).astype('i1')),u=b6(np.round(np.clip(UU,0,1)*65535).astype('<u2')),i=b6(FF.astype('<u2')),w=b6(WW.astype('u1')));print(n,lod,len(A),len(FF),A.min(0).round(2),A.max(0).round(2))
    OUT[n]=D
json.dump(OUT,open('/home/claude/work/b4/t/cars.json','w'));print(os.path.getsize('/home/claude/work/b4/t/cars.json')//1024,'KB',{k:(v['ax'],v['R'],v['lb']) for k,v in OUT.items()})
