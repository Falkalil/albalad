import json,struct,numpy as np,io
from PIL import Image
def load(f):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);B=b[28+n:]
    def acc(i):
        a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];t={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']];o=v.get('byteOffset',0)+a.get('byteOffset',0);return np.frombuffer(B,t,a['count']*c,o).reshape(-1,c)
    p=J['meshes'][0]['primitives'][0];A=p['attributes'];im=[]
    for x in J['images']:v=J['bufferViews'][x['bufferView']];im.append(Image.open(io.BytesIO(B[v.get('byteOffset',0):v.get('byteOffset',0)+v['byteLength']])).convert('RGB'))
    m=J['materials'][0];tx=lambda k:im[J['textures'][k['index']]['source']];q=m['pbrMetallicRoughness'];node=J['nodes'][0]
    return acc(A['POSITION']).astype(float),acc(A['NORMAL']).astype(float),acc(A['TEXCOORD_0']).astype(float),acc(p['indices']).reshape(-1,3).astype(int),tx(q['baseColorTexture']),tx(q['metallicRoughnessTexture']),tx(m['normalTexture']),node,m
if __name__=='__main__':
    from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components as cc
    for n in('sedan','suv','pickup'):
        P,N,U,F,c,r,nm,node,m=load(n+'.glb');print(n,P.min(0).round(2),P.max(0).round(2),{k:v for k,v in node.items()},m.get('doubleSided'),m['pbrMetallicRoughness'].get('metallicFactor'))
        k,inv=np.unique(np.round(P,4),axis=0,return_inverse=True);inv=inv.ravel();T=inv[F];g=coo_matrix((np.ones(len(T)*2),(np.r_[T[:,0],T[:,1]],np.r_[T[:,1],T[:,2]])),shape=(len(k),)*2);q,l=cc(g,False);s=np.bincount(l[T[:,0]],minlength=q)
        for i in np.argsort(-s)[:12]:v=k[l==i];print('  ',s[i],v.min(0).round(3),v.max(0).round(3))
        c.save(n+'_c.png')
