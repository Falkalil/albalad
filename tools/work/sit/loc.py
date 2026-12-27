"""ملامح محلية: شعر أسود وعيون بنية وبشرة حنطية ولحية خفيفة"""
import numpy as np,cv2
from PIL import Image
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
S=dict(work=((.752,.405),.108,.092,.62,(.77,.69,.605),.034),casual=((.750,.200),.056,.047,.80,(.80,.68,.565),.017),hood=((.747,.402),.098,.085,.85,(.76,.645,.53),.031),boy=(None,0,0,0,(.84,.735,.63),0))
for k,(mo,rx,ry,st,tint,lip) in S.items():
    src=Image.open(f'../orig/p_{k}.webp');A=np.asarray(src.convert('RGBA')).copy();a=A[...,:3].astype('f4')/255;h,w=a.shape[:2];Y,X=np.mgrid[0:h,0:w].astype('f4');X/=w;Y/=h
    l=a@np.array([.3,.59,.11],'f4');mx=a.max(2);mn=a.min(2);sat=(mx-mn)/(mx+1e-4)
    mouth=(X>.5)&(X<.68)&(Y>(.29 if k=='casual' else .58));mouth=mouth&~((sat>.22)&(l>.40));head=(X>.5)&~mouth;hairs=(k=='casual')&(Y>.5);warm=(a[...,0]>a[...,2]*1.12)
    hair=(1-ss(.20,.44,l))*head;hair=np.where(hairs,1,hair)
    hand=(X<.5)&(Y>(.36 if k=='casual' else .70))&(Y<.5 if k=='casual' else True)&warm&(sat>.18)&(sat<.60)&(l>.30)
    sk=(ss(.26,.46,l)*head)+hand*1.;sk=cv2.GaussianBlur(np.clip(sk,0,1).astype('f4'),(0,0),1.2)
    o=a*(1-sk[...,None])+a*np.array(tint,'f4')*sk[...,None]
    g=l[...,None]*np.array([1.05,.93,.86],'f4')*.42;o=o*(1-hair[...,None]*.9)+g*hair[...,None]*.9
    if mo:
        rg=np.random.default_rng(3);n=rg.random((h,w)).astype('f4');n=cv2.GaussianBlur(n,(0,0),sigmaX=.8,sigmaY=2.6);n=(n-n.min())/(n.max()-n.min());n2=cv2.GaussianBlur(rg.random((h,w)).astype('f4'),(0,0),9);n2=(n2-n2.mean())/n2.std()
        dx=(X-mo[0])/rx;dy=(Y-mo[1])/ry;m=1-ss(.72,1.12,np.sqrt(dx*dx*.92+dy*dy));up=ss(-.62,-.18,dy+.42*np.clip(1-np.abs(dx)*2.6,0,1)*0-.55*ss(.45,.9,np.abs(dx))*0);side=ss(-.95,-.2,dy)*ss(.50,.80,np.abs(dx));top=np.maximum(ss(-.40,-.16,dy)*np.maximum((np.abs(dx)<.34),ss(.40,.70,np.abs(dx))),side)
        low=ss(.10,.42,dy);bm=m*np.maximum(top,low);lp=1-ss(.65,1.25,np.sqrt(((X-mo[0])/lip)**2+((Y-mo[1])/(lip*.46))**2));bm=np.clip(bm*(1-lp),0,1);bm=cv2.GaussianBlur(bm.astype('f4'),(0,0),w/340);d=np.clip(bm*st*(.62+.75*n+.10*n2),0,.93)[...,None];o=o*(1-d)+o*np.array([.17,.135,.11],'f4')*d+np.array([.018,.014,.011],'f4')*d
    # القزحية
    yy,xx=(.29+.355*.47,.63) if k=='casual' else (.933,.6335);yy=.466 if k=='casual' else yy;box=(np.abs(X-xx)<.035)&(np.abs(Y-yy)<.035);dk=box&(l<.16)
    if dk.sum()>10:
        cy,cx=Y[dk].mean(),X[dk].mean();r=np.hypot(X-cx,Y-cy);R=.0125 if k!='casual' else .0115;im=(1-ss(R*.92,R*1.12,r))*box;ir=np.clip(l*1.15,0,1)[...,None]*np.array([.62,.34,.18],'f4');o=o*(1-im[...,None])+ir*im[...,None];print(k,'eye',cx,cy)
    O=(np.clip(o,0,1)*255).astype('u1')
    if k=='boy':
        M=np.zeros((h,w),'u1');M[int(.535*h):int(.69*h),int(.205*w):int(.300*w)]=255;q=cv2.inpaint(cv2.resize(O,(w//4,h//4),interpolation=cv2.INTER_AREA),cv2.resize(M,(w//4,h//4),interpolation=cv2.INTER_NEAREST),9,cv2.INPAINT_TELEA);q=cv2.GaussianBlur(cv2.resize(q,(w,h),interpolation=cv2.INTER_CUBIC),(0,0),5).astype('f4');ref=O[int(.72*h):int(.72*h)+int(.155*h)+2,int(.205*w):int(.205*w)+int(.095*w)+2].astype('f4');dt=ref-cv2.GaussianBlur(ref,(0,0),4);y0,x0=int(.535*h),int(.205*w);q[y0:y0+dt.shape[0],x0:x0+dt.shape[1]]+=dt*.7;al=cv2.GaussianBlur((M/255.).astype('f4'),(0,0),w/260)[...,None];O=np.clip(O*(1-al)+q*al,0,255).astype('u1')
    A[...,:3]=O;Image.fromarray(A if src.mode=='RGBA' else O).save(f't/p_{k}.webp',quality=92,method=6)
