#!/usr/bin/env python3
"""يفك حزم g/*.bin إلى tools/work/b6/d/ (الملفات المضغوطة الجاهزة)، بدل إعادة بناء المصادر"""
import json,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));B=R+'/tools/work/b6/';F=json.load(open(B+'bundle.json'))['F'];P={}
for k,(p,o,n) in F.items():
    if p not in P:P[p]=open(f'{R}/g/{p}.bin','rb').read();assert P[p][:8]==b'BALADPK1',p
    f=B+'d/'+k;os.makedirs(os.path.dirname(f),exist_ok=True);open(f,'wb').write(P[p][o:o+n])
print(len(F),'ملفًا في tools/work/b6/d')
