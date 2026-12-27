import gzip,struct,json,numpy as np
A='ara3d-data/package/assets/'
def pack(f):
    d=gzip.open(A+f).read();m=struct.unpack('<I',d[4:8])[0];h=json.loads(d[8:8+m]);b=8+m;b+=(-b)%8 if False else 0
    T={'Uint32Array':'<u4','Uint16Array':'<u2','Uint8Array':'u1','Int8Array':'i1','Int16Array':'<i2','Float32Array':'<f4','Int32Array':'<i4'}
    tot=max(a['offset']+a['length']*np.dtype(T[a['type']]).itemsize for a in h['arrays']);b=len(d)-tot
    return h['meta'],{a['name']:np.frombuffer(d,T[a['type']],a['length'],b+a['offset']) for a in h['arrays']}
