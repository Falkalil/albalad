"""شارب أبيض وشعيرات تصل اللحية بالخد، مرسومة شعرةً شعرة على خامة الوجه"""
import numpy as np,cv2,sys
from PIL import Image
T='../b6/t/';im=np.array(Image.open(T+'p_hero.webp').convert('RGBA'));nm=np.array(Image.open('p_hero_n.webp').convert('RGB'));s=3.072;ox,oy=int(596*s),int(40*s)
S=2;L=np.zeros((937*S,950*S,4),'f4');r=np.random.default_rng(3)
def hair(x,y,a,l,w,c,al,bend):
    P=[];
    for t in np.linspace(0,1,9):P.append((x,y));x+=math.cos(a)*l/9;y+=math.sin(a)*l/9;a+=bend/9
    P=np.array(P)*S*16;cv2.polylines(M,[P.astype('i4').reshape(-1,1,2)],False,(*c,al),w,cv2.LINE_AA,4)
import math
M=np.zeros((937*S,950*S,4),'u1')
def col():
    v=r.normal(205,26);return (int(np.clip(v,120,246)),int(np.clip(v-6,115,240)),int(np.clip(v-20,100,228)))
for i in range(2600):   # الشارب: من تحت الأنف إلى جانبي الفم
    u=r.uniform(-1,1);x=472+u*118+r.normal(0,2);y0=462+34*abs(u)**1.6;y=y0+r.uniform(-11,20)*(1-.35*abs(u));sg=1 if u>0 else -1
    if abs(u)<.05 and r.random()<.7:continue
    hair(x,y,math.pi/2-sg*(.35+.75*abs(u)),r.uniform(13,27),2,col(),int(r.uniform(120,235)),sg*.35)
for i in range(1500):   # أطراف اللحية على الخدين والذقن
    sg=r.choice((-1,1));t=r.random();x=472+sg*(130+190*t+r.normal(0,14));y=560+45*t+r.normal(0,22)-60*t*t*0;hair(x,y,math.pi/2-sg*.15+r.normal(0,.25),r.uniform(12,30),2,col(),int(r.uniform(60,190)),sg*.2)
for i in range(900):   # تحت الشفة
    x=472+r.normal(0,52);y=590+r.uniform(-4,34);hair(x,y,math.pi/2+r.normal(0,.2),r.uniform(14,30),2,col(),int(r.uniform(90,220)),0)
Rl=im[oy:oy+937,ox:ox+950];Y,X_=np.mgrid[:937,:950];u=np.abs((X_-472)/108.);k=np.clip((1-np.hypot((X_-472)/112.,(Y-548)/44.))*3.2,0,1)[...,None]*.82;lu=(Rl[...,:3].astype('f4')@np.array([.3,.59,.11],'f4'))[...,None];lu=np.minimum(lu,150)*.55+48;Rl[...,:3]=np.clip(Rl[...,:3]*(1-k)+lu*np.array([1.36,.86,.76],'f4')*k,0,255)
M=cv2.resize(M,(950,937),interpolation=cv2.INTER_AREA);a=M[...,3:4]/255.;R=im[oy:oy+937,ox:ox+950]
sh=cv2.GaussianBlur(a[...,0],(0,0),5)[...,None]*.18;R[...,:3]=np.clip(R[...,:3]*(1-sh)*(1-a)+M[...,:3]*a,0,255)
Image.fromarray(im).save(T+'p_hero.webp',quality=90,method=5)
g=cv2.GaussianBlur((M[...,:3].mean(2)*a[...,0]).astype('f4'),(0,0),.8)/255;gx=cv2.Sobel(g,cv2.CV_32F,1,0)*.5;gy=cv2.Sobel(g,cv2.CV_32F,0,1)*.5
k=nm.shape[0]/im.shape[0];h2,w2=int(937*k),int(950*k);G=lambda q:cv2.resize(q,(w2,h2),interpolation=cv2.INTER_AREA);N=nm[int(oy*k):int(oy*k)+h2,int(ox*k):int(ox*k)+w2].astype('f4');N[...,0]-=G(gx)*110;N[...,1]-=G(gy)*110;nm[int(oy*k):int(oy*k)+h2,int(ox*k):int(ox*k)+w2]=np.clip(N,0,255).astype('u1');Image.fromarray(nm).save(T+'p_hero_n.webp',quality=92,method=5)
Image.fromarray(R[...,:3]).save('/tmp/d.jpg')
