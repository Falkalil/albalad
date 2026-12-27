import json,struct,numpy as np
def load(f='/home/claude/work/head/LeePerrySmith.glb'):
    b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);B=b[28+n:]
    def acc(i):
        a=J['accessors'][i];v=J['bufferViews'][a['bufferView']];c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];t={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']];return np.frombuffer(B,t,a['count']*c,v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,c)
    p=J['meshes'][0]['primitives'][0];return acc(p['attributes']['POSITION']).astype(float),acc(p['attributes']['TEXCOORD_0']).astype(float),acc(p['indices']).reshape(-1,3).astype(int),J['nodes']
if __name__=='__main__':
    P,U,F,N=load();print(P.shape,F.shape,P.min(0),P.max(0),N[:2]);import prev
    S=prev.scene(1400,800,24);k=10/(P[:,1].max()-P[:,1].min())*.42
    for i,ry in enumerate((0,.8,1.57)):
        c,s=np.cos(ry),np.sin(ry);M=np.array([[c,0,s],[0,1,0],[-s,0,c]]);prev.mesh((P-P.mean(0))*k@M.T,F,U*[1,-1]+[0,1],'/home/claude/work/head/Map-COL.jpg',off=(i*.42,0,0))
    prev.cam((.42,-1.6,.05),(.42,0,.05),50);prev.render('/tmp/h1.png')
