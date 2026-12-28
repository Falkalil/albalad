"""أدوات مشتركة لبناء الشخصيات من الحزم (essam.py وguard.py)"""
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
from scipy.spatial import cKDTree
