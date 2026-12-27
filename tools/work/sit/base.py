import json,base64,numpy as np
def load(k):
    d=json.load(open(f'/home/claude/work/b5/t/p_{k}.json'));q=np.frombuffer(base64.b64decode(d['pos']),'<u2').reshape(d['f'],d['v'],3).astype(float);lo,hi=np.array(d['lo']),np.array(d['hi'])
    P=lo+q/65535*(hi-lo);I=np.frombuffer(base64.b64decode(d['idx']),'<u2').reshape(-1,3).astype(int);U=np.frombuffer(base64.b64decode(d['uv']),'<u2').reshape(-1,2)/65535;return d,P,I,U
def draw(P,I,C,f,views=((0,0),(90,0)),S=620,box=None):
    import cv2;out=[]
    for a,e in views:
        a=np.radians(a);R=np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]]);x=P@R.T;s=S/2.0;xy=np.stack([S/2+x[:,0]*s,S-20-x[:,1]*s],1);im=np.full((S,S,3),235,np.uint8)
        T=x[I];n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9;o=np.argsort(T[:,:,2].mean(1));sh=.45+.55*np.abs(n@np.array([.4,.5,.77]));c=C[I].mean(1)*sh[:,None]
        for t in o:cv2.fillConvexPoly(im,np.round(xy[I[t]]*8).astype(np.int32),c[t].tolist(),cv2.LINE_AA,3)
        out.append(im)
    import cv2;cv2.imwrite(f,np.hstack(out))
def cols(k,U):
    from PIL import Image
    for e in('webp','jpg'):
        try:im=np.asarray(Image.open(f'/home/claude/work/b5/t/p_{k}.{e}').convert('RGB'))[...,::-1];break
        except Exception:pass
    h,w=im.shape[:2];return im[(U[:,1]*h).astype(int).clip(0,h-1),(U[:,0]*w).astype(int).clip(0,w-1)].astype(float)
