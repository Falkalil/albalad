"""خرائط الانسداد والخشونة (RGB=الانسداد، A=الخشونة) + قص حجر الواجهات"""
import numpy as np,cv2,os
B='/home/claude/work/b6/';T=B+'t/';D='/home/claude/work/b5/d/';PH='/home/claude/work/tx/ph/'
def rd(p,g=True):a=cv2.imread(p,cv2.IMREAD_GRAYSCALE if g else 1);assert a is not None,p;return a.astype('f4')/255
def sv(k,ao,ro):
    o=np.dstack([ao]*3+[ro]);cv2.imwrite(T+k+'_o.png',(o.clip(0,1)*255).round().astype('u1'))
    print(k,ao.shape,'ao',ao.mean().round(2),ao.min().round(2),'r',ro.mean().round(2),ro.min().round(2),ro.max().round(2))
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def hgt(k,W,H):  # ارتفاع السطح من خريطة النتوءات نفسها (بواسون) فيطابق الصورة تمامًا
    n=cv2.resize(cv2.imread(D+k+'_n.webp'),(W,H),interpolation=cv2.INTER_AREA)[...,::-1].astype('f4')/127.5-1;z=n[...,2].clip(.35);gx,gy=-n[...,0]/z,n[...,1]/z;gx-=G(gx,30);gy-=G(gy,30);f=np.fft.fft2;u,v=np.meshgrid(np.fft.fftfreq(W)*2*np.pi,np.fft.fftfreq(H)*2*np.pi);q=u*u+v*v;q[0,0]=1;return np.real(np.fft.ifft2((-1j*u*f(gx)-1j*v*f(gy))/q)).astype('f4')
for k in('w0','w1','w3','g0','g1','g2','ros'):
    W,H=(1024,512) if k[0]=='w' else (2048,256) if k[0]=='g' else (512,512);h=hgt(k,W,H);h/=np.percentile(np.abs(h),90)+1e-6;ao=np.ones_like(h)
    for q in(2,5,12):ao-=np.clip(G(h,q)-h,0,2)*.17
    c=cv2.resize(cv2.imread(D+k+'.webp'),(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255;L=c.mean(2);S=cv2.cvtColor(c,cv2.COLOR_BGR2HSV);hu,sa=S[...,0],S[...,1]
    ro=np.full_like(L,.87);wood=((hu<38)|(hu>345))&(sa>.40)&(L<.46);paint=(hu>140)&(hu<230)&(sa>.30)&(L<.55);blk=(L<.10)&(sa<.5);wh=(sa<.09)&(L>.62)
    for m,v in((wood,.60),(paint,.46),(blk,.42),(wh,.50 if k in('g1','g2','w1','w3') else .8)):ro=np.where(m,v,ro)
    ro=G(ro.astype('f4'),1.)-(L-G(L,3))*.55;sv(k,ao.clip(.3,1),ro)
mh=rd(T+'mh.webp')*1.67-.42
for i,k in enumerate(['mA','mB','mC','mP','mQ','mK','mS','mG','mH','mJ']):
    h=cv2.resize(mh[i*256:i*256+256],(1024,512));ao=np.ones_like(h)
    for s in(4,9,20,42):ao-=np.clip(G(h,s)-h,0,.6)*.42
    c=cv2.resize(cv2.imread(D+k+'.webp'),(1024,512),interpolation=cv2.INTER_AREA).astype('f4')/255;L=c.mean(2);e=cv2.resize(rd(D+k+'_e.webp'),(1024,512));H=cv2.cvtColor(c,cv2.COLOR_BGR2HSV)
    ro=np.full_like(L,.88)-(L-G(L,3))*.4;wd=(H[...,1]>.42)&((H[...,0]<40)|(H[...,0]>345))&(L<.5);ro=np.where(G(wd.astype('f4'),1)>.5,.58,ro)
    gl=(e>.05)&(h<.05);ro=np.where(gl,.10,ro);mt=(H[...,1]<.12)&(L>.35)&(L<.62)&(h>.1);ro=np.where(mt,.42,ro);sv(k,ao.clip(.25,1),ro)
def ground(k,src=None,ks=.86):
    if src:
        ao=cv2.resize(rd(PH+src+'_ao_2k.jpg'),(1024,1024),interpolation=cv2.INTER_AREA);ro=cv2.resize(rd(PH+src+'_rough_2k.jpg'),(1024,1024),interpolation=cv2.INTER_AREA);L=rd(D+k+'.webp');ro=ro-(L-G(L,5))*.45
    else:  # ارتفاع من خريطة النتوءات بحل بواسون
        n=cv2.imread(D+k+'_n.webp')[...,::-1].astype('f4')/127.5-1;gx,gy=-n[...,0]/n[...,2].clip(.3),n[...,1]/n[...,2].clip(.3);f=np.fft.fft2;w=np.fft.fftfreq(1024)*2*np.pi;u,v=np.meshgrid(w,w);q=u*u+v*v;q[0,0]=1;h=np.real(np.fft.ifft2((-1j*u*f(gx)-1j*v*f(gy))/q)).astype('f4');h/=h.std()
        ao=np.ones_like(h)
        for s in(2,5,11):ao-=np.clip(G(h,s)-h,0,2.5)*.13
        L=rd(D+k+'.webp');ro=.80-(L-G(L,14))*.5+np.clip(G(h,6)-h,-1,1.5)*.07
    sv(k,ao.clip(.2,1),(ro*ks).clip(.2,1))
ground('sett','cobblestone_pavement',.80);ground('pave',None,.80);ground('conc',None,.92);ground('asph',None,1.0)
g=cv2.imread(D+'g0.webp');c=np.zeros((512,512,3),'u1');c[:,:256]=cv2.resize(g[60:360,461:611],(256,512),interpolation=cv2.INTER_AREA);c[424:512,0:62]=c[424:512,68:130].copy();c[:,256:]=c[:,:256][:,::-1];cv2.imwrite(T+'stc.webp',c,[cv2.IMWRITE_WEBP_QUALITY,90])
for k in('w0','w1','w3','g0'):cv2.imwrite(T+k+'_t.webp',cv2.resize(cv2.imread(D+k+'.webp'),(256,128 if k[0]=='w' else 64) if k[0]=='w' else (512,68),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_WEBP_QUALITY,88])
