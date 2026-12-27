import json,numpy as np
from PIL import Image,ImageDraw
Q=json.load(open('lx.json'));W=dict(b=Q['b'],lm=[l for l in Q['lm'] if not l.get('k')]);HX,HY=2520,2140
HT={195:41.6,196:122,199:18.6,271:18.2,207:15.6,266:30.0,267:44,1659:23}
H=Image.new('F',(HX,HY),0);D=ImageDraw.Draw(H);F=Image.new('L',(HX,HY),0);DF=ImageDraw.Draw(F)
for hh,p,fl,st,ex,nm in sorted([(HT.get(i,4.2+(b[1]-1)*3.6+1),)+tuple(b) for i,b in enumerate(W['b'])]+[(4.2+(b[1]-1)*3.6+1,)+tuple(b) for b in Q['r']],key=lambda b:b[0]):
    q=[((x+660)/.5,(y+560)/.5) for x,y in zip(p[::2],p[1::2])];h=hh;D.polygon(q,fill=h);DF.polygon(q,fill=1 if st>=4 and st not in(11,12) or '2' in ex else 0)
D.polygon([((x+660)/.5,(y+560)/.5) for x,y in((-386.2,-202.2),(-361.8,-202.2),(-361.8,-180.8),(-386.2,-180.8))],fill=60)
# جسر المحمل وسور المقبرة لا يحجبان
L=np.array(Q['L'],float)
# uplight: إنارة سفلية للمعالم
U=[]
for l in W['lm']:
    if l.get('b') in(195,196,271):continue
    if l.get('b') is not None:
        p=np.array(W['b'][l['b']][0]).reshape(-1,2);c=p.mean(0)
        for i in range(len(p)):
            a,b=p[i],p[(i+1)%len(p)];Ln=np.hypot(*(b-a))
            if Ln<2:continue
            n=np.array([(b-a)[1],-(b-a)[0]])/Ln
            for k in range(max(1,int(Ln/3.5))):
                q=a+(b-a)*(k+.5)/max(1,int(Ln/3.5))+n*1.3;U+=[[q[0],q[1],.5,3.2]]
    elif 'باب' in l['n']:
        for t in np.linspace(0,2*np.pi,14,endpoint=False):
            for r in(3,6,9):U+=[[l['x']+r*np.cos(t),l['y']+r*np.sin(t),.5,2]]
L=np.r_[L,np.array(U)].astype('<f4')
sd=np.array([.46,-.50,.72]);sd/=np.linalg.norm(sd);print(len(L),sd)
open('h.bin','wb').write(np.asarray(H,'<f4').tobytes()+np.asarray(F,'u1').tobytes()+np.array([len(L)],'<i4').tobytes()+L.tobytes()+sd.astype('<f4').tobytes())
