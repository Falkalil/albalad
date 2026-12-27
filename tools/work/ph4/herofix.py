import json,base64,numpy as np,cv2
from PIL import Image
T='../b6/t/';d=json.load(open('p_hero.json'));v=d['v'];F=d['f'];q=np.frombuffer(base64.b64decode(d['pos']),'<u2').reshape(F,v,3).copy();lo=np.array(d['lo']);hi=np.array(d['hi']);P=lo+q/65535.*(hi-lo)
def grp(idx,key,k):
    u,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();n=len(u);S=np.zeros((F,n,3));c=np.bincount(inv,minlength=n)
    for a in range(3):
        for f in range(F):S[f,:,a]=np.bincount(inv,P[f,idx,a],minlength=n)/c
    P[:,idx]=S[:,inv]+(P[:,idx]-S[:,inv])*k
p0=P[0]
for a,b in((4132,4818),(4818,5138)):
    i=np.arange(a,b);c=(p0[i].min(0)+p0[i].max(0))/2;an=np.arctan2((p0[i,1]-c[1])/.0215,(p0[i,0]-c[0])/.0275);grp(i,np.round(an/(2*np.pi/30)).astype(int)%30,.40)
for a,b in((5194,5234),(5234,5274)):
    i=np.arange(a,b);grp(i,np.round(p0[i,2]/.0157).astype(int),.45)
i=np.arange(5138,5194);grp(i,np.round(p0[i,0]/.0042).astype(int),.45)
d['pos']=base64.b64encode(np.clip(np.round((P-lo)/(hi-lo)*65535),0,65535).astype('<u2').tobytes()).decode();json.dump(d,open(T+'p_hero.json','w'))
im=np.array(Image.open('p_hero.webp').convert('RGBA')).astype('f4');s=3072/1000;x0,x1,y0,y1=[int(k*s) for k in(596,905,40,345)];c=im[y0:y1,x0:x1,:3]/255.
L=c@np.array([.3,.59,.11],'f4');m=(L>.03).astype('f4');bl=lambda a,r:cv2.GaussianBlur(a*m,(0,0),r)/(cv2.GaussianBlur(m,(0,0),r)+1e-3)
b1=bl(L,26);b2=bl(L,130);g=np.clip((b2/np.maximum(b1,.05)),.6,1.9)**.62   # رفع الظلال المطبوعة في الصورة
det=L-bl(L,5);sat=(c.max(2)-c.min(2))/np.maximum(c.max(2),.02);sk=np.clip((sat-.16)/.14,0,1)[...,None]
o=c*g[...,None];l=(o@np.array([.3,.59,.11],'f4'))[...,None];o=l+(o-l)*(1-.20*sk);o=np.where(sk>0,o*(1+.10*sk),o)+det[...,None]*.25;o=np.where(m[...,None]>0,o,c)
im[y0:y1,x0:x1,:3]=np.clip(o,0,1)*255;Image.fromarray(im.astype('u1')).save(T+'p_hero.webp',quality=90,method=5);Image.fromarray((np.concatenate([c,np.clip(o,0,1)],1)*255).astype('u1')).save('/tmp/d.jpg')
