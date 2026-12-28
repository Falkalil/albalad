"""يحذف الغرف القديمة التي أُعيد بناؤها (nasif وnasif1) من lm_rooms.bin المضغوط"""
import json,sys,os,numpy as np,zlib
B=os.path.dirname(os.path.abspath(__file__))+'/../b6/';os.chdir(B);sys.path.insert(0,B);import mkpack as K
raw=zlib.decompress(open('d/lm_rooms.bin','rb').read(),31);n=int.from_bytes(raw[:4],'little');m=json.loads(raw[8:8+n]);d=raw[8+n:];O=sorted({o for v in m.values() for g in v['g'] for o in g['o'] if o>=0})+[len(d)];nx=dict(zip(O,O[1:]));p=K.Pk()
for k in sys.argv[1:]:m.pop(k,0)
for v in m.values():
    for g in v['g']:g['o']=[o if o<0 else p.put(d[o:nx[o]]) for o in g['o']]
p.meta=m;K.dump('lm_rooms',p)
