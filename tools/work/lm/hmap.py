"""خرائط بروز الواجهات من وحداتها المجسمة"""
import json,base64,numpy as np,cv2
m=json.load(open('/home/claude/work/b5/t/mods.json'));W,H=1024,512
def ras(k,h):
    D=m[k];lo,hi=np.array(D['lo']),np.array(D['hi']);w,hh=W//4,h;Z=np.full((hh,w),-.42,'f4');ht=4.2 if k[0] in'GHJ' else 3.6
    for g in D['g']:
        p=np.frombuffer(base64.b64decode(g['p']),'<u2').reshape(-1,3)/65535*(hi-lo)+lo;I=np.frombuffer(base64.b64decode(g['i']),'<u2').reshape(-1,3) if g.get('i') else np.arange(len(p)).reshape(-1,3)
        for t in I:
            q=p[t];x=(q[:,0]+2)/4*w-.5;y=(1-q[:,1]/ht)*hh-.5;d=(x[1]-x[0])*(y[2]-y[0])-(x[2]-x[0])*(y[1]-y[0])
            if abs(d)<1e-6:continue
            x0,x1=max(0,int(np.ceil(x.min()-.02))),min(w-1,int(x.max()+.02));y0,y1=max(0,int(np.ceil(y.min()-.02))),min(hh-1,int(y.max()+.02))
            if x1<x0 or y1<y0:continue
            X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));a=((x[1]-X)*(y[2]-Y)-(x[2]-X)*(y[1]-Y))/d;b=((x[2]-X)*(y[0]-Y)-(x[0]-X)*(y[2]-Y))/d;c=1-a-b;ok=(a>-.01)&(b>-.01)&(c>-.01);z=a*q[0,2]+b*q[1,2]+c*q[2,2];S=Z[y0:y1+1,x0:x1+1];S[ok]=np.maximum(S[ok],z[ok])
    return Z
O=[]
for L in 'ABCPQKSGHJ':
    if L in'GHJ':a=np.hstack([ras(L+str(i),H) for i in range(4)])
    else:a=np.vstack([np.hstack([ras(L+str(r*4+i),H//2) for i in range(4)]) for r in(1,0)])
    O.append(cv2.resize(a,(512,256),interpolation=cv2.INTER_AREA))
o=np.clip((np.vstack(O)+.42)/1.67*255,0,255).round().astype('u1');cv2.imwrite('/home/claude/work/b5/t/mh.webp',o,[cv2.IMWRITE_WEBP_QUALITY,101]);cv2.imwrite('/tmp/mh.png',cv2.resize(o,(400,2000)))
