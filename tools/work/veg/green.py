import json,math,random,numpy as np,cv2
from shapely.geometry import Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union
from shapely import affinity
from shapely.prepared import prep
random.seed(11);B='/home/claude/work/b5/'
s=open(B+'ring.js').read();R=json.loads(s[s.index('{'):s.index(';RING.fix')]);fx=json.loads(s[s.index('RING.fix=')+9:s.index(';RING.bay')]);bay=json.loads(s[s.index('RING.bay=')+9:s.rindex(';')])
s=open(B+'world.js').read();W=json.loads(s[s.index('{'):s.rindex('}')+1]);W['r'].pop(158);W['r']+=R['r']
for k,v in fx.items():W['b'][int(k)][0]=v[0]
P=lambda f:np.array(f,float).reshape(-1,2);BIG=('primary','secondary','tertiary')
X0,Y0,X1,Y1=-1072,-972,1278,948;S=2;WW,HH=(X1-X0)*S,(Y1-Y0)*S
px=lambda p:np.round((P(p)-[X0,Y0])*S).astype(np.int32)
bld=np.zeros((HH,WW),np.uint8);road=bld.copy();lane=bld.copy();wat=bld.copy();no=bld.copy()
for b in W['b']+R['b']:cv2.fillPoly(bld,[px(b[0])],1)
for r in W['r']:cv2.polylines(road if r[0] in BIG else lane,[px(r[3])],False,1,max(1,round((r[2]+(.6 if r[0] in BIG else 1.0))*S)))
def fp(m,rs):
    for w in rs:t=np.zeros_like(m);cv2.fillPoly(t,[px(h) for h in w],1);m|=t
fp(road,R['road']);fp(wat,R['water']);fp(no,[[bay['plaza']],[bay['square']],[bay['island']],[W['cem']],[W['pitch']]])
cv2.circle(no,tuple(px([-137,412])[0]),30*S,1,-1);cv2.circle(no,tuple(px([-6,-150])[0]),17*S,1,-1);cv2.circle(no,tuple(px([-430,-113])[0]),22*S,1,-1)
for l in W['lm']:cv2.circle(no,tuple(px([l['s'][0],l['s'][1]])[0]),4*S,1,-1)
lnm=np.zeros_like(bld)
for k,x,y in json.load(open('lanes.json')):
    c=px([x,y])[0]
    if 0<=c[0]<WW and 0<=c[1]<HH:lnm[c[1],c[0]]=1
sand=np.zeros_like(bld);fp(sand,R['sand']);gr=np.zeros_like(bld);fp(gr,R['green'])
dt=lambda m:cv2.distanceTransform((m==0).astype(np.uint8),cv2.DIST_L2,5)/S
dB,dR,dL,dW,dN,dK=map(dt,(bld,road,lane,wat,no,lnm))
at=lambda D,x,y:D[min(HH-1,max(0,int((y-Y0)*S))),min(WW-1,max(0,int((x-X0)*S)))]
inn=lambda x,y,m=3:X0+m<x<X1-m and Y0+m<y<Y1-m
T={k:[] for k in('neem','neem2','ficus','date','wash','boug','shrub','hedge','bedp','bedy')};H={}
def ok(x,y,d):
    c=(int(x//8),int(y//8))
    for i in(-1,0,1):
        for j in(-1,0,1):
            for q in H.get((c[0]+i,c[1]+j),()):
                if math.hypot(q[0]-x,q[1]-y)<max(d,q[2]):return False
    return True
def add(k,x,y,s=1,a=None,d=5,chk=True):
    if not inn(x,y) or (chk and d and not ok(x,y,d)):return False
    if k!='x' and at(dK,x,y)<(2.0 if d else 2.4):return False
    if d:H.setdefault((int(x//8),int(y//8)),[]).append((x,y,min(d,7.9)))
    T[k].append((x,y,random.random()*6.28 if a is None else a,s));return True
pits=[];lawn=[];path=[];lamps=[];bench=[];founts=[];pitch=[]
# 1) أشجار الأرصفة على الشوارع الكبرى
for ri,r in enumerate(W['r']):
    if r[0] not in BIG:continue
    q=P(r[3]);kind=[('neem','neem2'),('wash','ficus'),('date','neem'),('ficus','neem2')][(len(r[1])+ri)%4];acc=6;i=0;sd=0
    for a,b in zip(q,q[1:]):
        l=math.hypot(*(b-a))
        if l<.1:continue
        u=(b-a)/l;n=np.array([-u[1],u[0]])
        while acc<l:
            for g in(1,-1):
                c=a+u*acc+n*g*(r[2]/2+2.5);x,y=c
                if inn(x,y) and at(dB,x,y)>(2.3 if kind[i%2]!='wash' else 1.5) and at(dR,x,y)>1.5 and at(dW,x,y)>1.5 and at(dN,x,y)>1 and at(dL,x,y)>.8 and add(kind[i%2],x,y,random.uniform(.8,1.05)*(.62 if at(dB,x,y)<3.4 and kind[i%2][:4]=='neem' else 1),d=5.6):pits.append((x,y,math.atan2(u[1],u[0])))
            acc+=9.2;i+=1
        acc-=l
# 2) الأراضي الخالية تصير حدائق: مربعات تفصلها ممرات
C=64.
def park(poly,ang):
    poly=poly.buffer(-3)
    for g in(poly.geoms if hasattr(poly,'geoms') else [poly]):
        if g.area<500:continue
        h=affinity.rotate(g,-ang,origin=(0,0));x0,y0,x1,y1=h.bounds;st=[]
        i0,i1=int(x0//C),int(x1//C)+1;j0,j1=int(y0//C),int(y1//C)+1
        if g.area>9000:
            for i in range(i0,i1+1):st.append(box(i*C-1.9,y0,i*C+1.9,y1))
            for j in range(j0,j1+1):st.append(box(x0,j*C-1.9,x1,j*C+1.9))
        else:c=h.representative_point();st=[box(x0,c.y-1.4,x1,c.y+1.4),box(c.x-1.4,y0,c.x+1.4,y1)]
        rot=lambda e:affinity.rotate(e,ang,origin=(0,0));u=unary_union(st);circ=[]
        if g.area>9000:
            for i in range(i0,i1+1):
                for j in range(j0,j1+1):
                    if (i*3+j)%4==0:circ.append(Point(i*C,j*C).buffer(8,8))
        pth=unary_union([u]+circ).intersection(h);path.append(rot(pth));lawn.append(rot(h.difference(pth)));ph=prep(h.buffer(-1.5));R_=lambda x,y:(x*ca-y*sa,x*sa+y*ca);ca,sa=math.cos(math.radians(ang)),math.sin(math.radians(ang));al=math.radians(ang)
        def pt(k,x,y,s=1,a=None,d=5):
            if ph.contains(Point(x,y)):
                X,Y=R_(x,y)
                if at(dB,X,Y)>2.2 and at(dR,X,Y)>1.6:return add(k,X,Y,s,a if a is None else a+al,d)
        if g.area<=9000:
            for _ in range(int(g.area/45)):
                x,y=random.uniform(x0,x1),random.uniform(y0,y1)
                if pth.distance(Point(x,y))>1.6:pt(random.choice(('neem','neem2','date','boug','shrub','shrub')),x,y,random.uniform(.8,1.1),d=6)
            continue
        for c in circ:
            c=c.centroid
            if not ph.contains(c):continue
            for t in range(8):a=t*math.pi/4+.39;pt('bedp' if t%2 else 'bedy',c.x+9.6*math.cos(a),c.y+9.6*math.sin(a),1,a+math.pi/2,2)
            X,Y=R_(c.x,c.y);founts.append((X,Y)) if len(founts)<9 and (not founts or min(math.dist((X,Y),f) for f in founts)>230) else None
            for t in range(4):a=t*math.pi/2+math.pi/4;bx,by=R_(c.x+6.6*math.cos(a),c.y+6.6*math.sin(a));bench.append((bx,by,a+al-math.pi/2))
        for i in range(i0,i1+1):
            for j in range(j0,j1+1):
                X,Y=R_(i*C+2.6,j*C+2.6);ph.contains(Point(i*C+2.6,j*C+2.6)) and lamps.append((X,Y,al+3.9))
                if ph.contains(Point(i*C+2.6,j*C+C/2)):X,Y=R_(i*C+2.6,j*C+C/2);lamps.append((X,Y,al+math.pi))
                bx,by=(i+.5)*C,(j+.5)*C;ty=(i*7+j*5+(i*j))%6
                if not h.intersects(box(bx-C/2,by-C/2,bx+C/2,by+C/2)):continue
                av=('neem','date','wash','neem2')[(i+j)%4]   # صفوف على جانبي الممرات
                for t in range(1,7):
                    e=t*C/7;pt(av,i*C+4.6,j*C+e,random.uniform(.9,1.1));pt(av,(i+1)*C-4.6,j*C+e,random.uniform(.9,1.1));pt(av,i*C+e,j*C+4.6,random.uniform(.9,1.1));pt(av,i*C+e,(j+1)*C-4.6,random.uniform(.9,1.1))
                if ty==0:   # بستان نخيل
                    for a in range(5):
                        for b in range(5):pt('date',bx-18+a*9,by-18+b*9,random.uniform(.85,1.12))
                elif ty==1:  # حديقة زهور بأسيجة
                    for k in range(-7,8):
                        for g_ in(1,-1):pt('hedge',bx+k*2,by+g_*15,1,0,0) if k else 0;pt('hedge',bx+g_*15,by+k*2,1,math.pi/2,0) if k else 0
                    for a in range(-3,4):
                        for b in range(-3,4):pt('bedp' if (a+b)%2 else 'bedy',bx+a*3.8,by+b*3.8,1,0,2) if a or b else 0
                    pt('date',bx,by,1.1)
                elif ty in(2,4):   # أشجار ظل متفرقة
                    for _ in range(60):x,y=bx+random.uniform(-23,23),by+random.uniform(-23,23);pt(random.choice(('neem','neem2','neem','ficus')),x,y,random.uniform(.85,1.2),d=7.8)
                    for _ in range(14):pt(random.choice(('shrub','boug')),bx+random.uniform(-24,24),by+random.uniform(-24,24),random.uniform(.8,1.3),d=2.4)
                elif ty==3 and h.contains(box(bx-24,by-15,bx+24,by+15)) and len(pitch)<7:
                    X,Y=R_(bx,by);pitch.append((X,Y,al));
                    for _ in range(20):x,y=bx+random.uniform(-26,26),by+random.choice((-1,1))*random.uniform(19,25);pt('neem2',x,y,1,d=7)
                else:
                    for _ in range(26):pt(random.choice(('shrub','shrub','boug','ficus','wash')),bx+random.uniform(-22,22),by+random.uniform(-22,22),random.uniform(.8,1.2),d=5)
block=unary_union([Polygon(P(b[0])).buffer(3) for b in W['b']+R['b'] if Polygon(P(b[0])).is_valid]+[LineString(P(r[3])).buffer(r[2]/2+(4.4 if r[0] in BIG else 1.4)) for r in W['r']]+[Polygon(P(w[0])).buffer(3) for w in R['water']]+[Polygon(P(w[0]),[P(h) for h in w[1:]]).buffer(0).buffer(1) for w in R['road']]+[Polygon(P(bay[k])).buffer(1) for k in('plaza','square','island')]+[Polygon(P(W['cem'])).buffer(3)])
LIM=box(X0+2,Y0+2,X1-2,Y1-2)
sd=unary_union([Polygon(P(w[0]),[P(h) for h in w[1:]]).buffer(0) for w in R['sand']]).intersection(LIM).difference(block)
for g in(sd.geoms if hasattr(sd,'geoms') else [sd]):
    if g.area>900:m=np.array(g.minimum_rotated_rectangle.exterior.coords);d=max((m[1]-m[0],m[2]-m[1]),key=lambda v:np.hypot(*v));park(g,8 if g.area>1e5 else math.degrees(math.atan2(d[1],d[0]))%90)
# 3) الحدائق الموجودة في الخريطة
G=[Polygon(P(w[0])).buffer(0) for w in R['green']]
for g in G:
    g2=g.difference(block)
    for e in(g2.geoms if hasattr(g2,'geoms') else [g2]):
        if e.geom_type=='Polygon' and e.area>300:m=np.array(e.minimum_rotated_rectangle.exterior.coords);d=max((m[1]-m[0],m[2]-m[1]),key=lambda v:np.hypot(*v));park(e,math.degrees(math.atan2(d[1],d[0]))%90)
# 4) جيوب خضراء بين المباني
pk=cv2.dilate(((sand|gr)>0).astype(np.uint8),np.ones((9,9),np.uint8));occ=((bld|road|lane|wat|no|pk)>0).astype(np.uint8);D=dt(occ);pock=0
D2=D.copy()
while True:
    i=int(D2.argmax());v=float(D2.flat[i])
    if v<4.6:break
    y,x=divmod(i,WW);X,Y=X0+x/S,Y0+y/S;r=min(v-1.3,13);cv2.circle(D2,(x,y),int((r+4.5+(3 if r<7 else 1))*S),0,-1)
    if not inn(X,Y,8):continue
    pock+=1;ph0=random.random()*6;pts=[(X+(r*(.90+.10*math.sin(3*t+ph0)))*math.cos(t),Y+(r*(.90+.10*math.sin(3*t+ph0)))*math.sin(t)) for t in[k*2*math.pi/18 for k in range(18)]];lawn.append(Polygon(pts))
    core=-560<X<560 and -520<Y<450;mn=random.choice(('neem','neem2','date','ficus') if r>5.5 else ('ficus','date','wash','ficus'));add(mn,X,Y,random.uniform(.85,1.1) if r>4.5 else .8,d=4)
    if r>6:
        for t in range(3 if r<9 else 5):a=ph0+t*2*math.pi/(3 if r<9 else 5);add(random.choice(('neem','ficus','date','wash','boug')),X+r*.66*math.cos(a),Y+r*.66*math.sin(a),random.uniform(.8,1),d=4.2)
    n=int(2*math.pi*r*.8/1.9)
    for t in range(n):
        a=t*2*math.pi/n
        if t%6!=0:add(random.choice(('shrub','shrub','shrub','boug','bedp','bedy','bedy')),X+r*.82*math.cos(a),Y+r*.82*math.sin(a),random.uniform(.75,1.0),a+math.pi/2,1.5)
    if r>5 and pock%2==0 and at(dK,X+(r+.9)*math.cos(ph0),Y+(r+.9)*math.sin(ph0))>2.5:bench.append((X+(r+.9)*math.cos(ph0),Y+(r+.9)*math.sin(ph0),ph0+math.pi/2))
# 5) زراعة عند جدران المباني المحيطة
fnd=0
for b in R['b']:
    q=P(b[0]);n=len(q)
    if random.random()<.25:continue
    for i in range(n):
        a,c=q[i],q[(i+1)%n];l=math.hypot(*(c-a))
        if l<7 or b[3][i]=='2':continue
        u=(c-a)/l;nn=np.array([u[1],-u[0]]);m=(a+c)/2+nn*2.6
        if not inn(*m) or at(dB,*m)<2 or at(dR,*m)<1 or random.random()<.4:continue
        k=int((l-2.4)/1.7)
        for t in range(k):
            if t%5==3:continue
            e=a+u*(1.2+(t+.5)*(l-2.4)/k)+nn*.85;fnd+=add(random.choice(('shrub','shrub','shrub','boug','bedp')),e[0],e[1],random.uniform(.7,1.05),math.atan2(u[1],u[0]),1.3)
# 6) الجزر الوسطية
med=[]
others=[(r,LineString(P(r[3]))) for r in W['r'] if r[0] in BIG]
for r,L in others:
    if r[2]<13:continue
    s=8.;Ln=L.length
    while s<Ln-8:
        a=L.interpolate(s);c=L.interpolate(s+2);m=L.interpolate(s+1)
        if inn(m.x,m.y,6) and all(o is L or o.distance(m)>r[2]/2+rr[2]/2+15 for rr,o in others) and (math.hypot(c.x-a.x,c.y-a.y)>1.96) and int(s/2)%34<30 and min(at(dK,a.x,a.y),at(dK,m.x,m.y),at(dK,c.x,c.y))>2.55:
            an=math.atan2(c.y-a.y,c.x-a.x);med.append((m.x,m.y,an,r[2]>18));t=int(s/2)
            if t%5==2:add('wash' if r[2]>18 else 'date' if t%10==2 else 'ficus',m.x,m.y,.9,d=0)
            else:add(('shrub','bedp','shrub','bedy','shrub')[t%5],m.x,m.y,.8,an,0)
        s+=2
def rings(L,mn,tol):
    o=[]
    for g in L:
        for e in(g.geoms if hasattr(g,'geoms') else [g]):
            if e.geom_type!='Polygon' or e.area<mn:continue
            e=e.simplify(tol)
            if e.geom_type=='Polygon':o.append([[round(v,1) for q in list(r.coords)[:-1] for v in q] for r in[e.exterior,*e.interiors]])
    return o
J=lambda L:[round(v*10) for q in L for v in q]
out=dict(pits=[round(v,1) for q in pits for v in q],t={k:[round(v*(10 if i%4<2 else 20)) for q in L for i,v in enumerate(q)] for k,L in T.items()},lawn=rings(lawn,8,.25),path=rings(path,8,.2),lamps=J(lamps),bench=[round(v,2) for q in bench for v in q],fount=[round(v,1) for q in founts for v in q],pitch=[round(v,2) for q in pitch for v in q],med=[round(v*100)/100 for q in med for v in q[:3]])
s='window.GREEN='+json.dumps(out,separators=(',',':'))+';';open(B+'green.js','w').write(s);print({k:len(v) for k,v in T.items()},len(s)//1024,'KB','pockets',pock,'lamps',len(lamps),'bench',len(bench),'f',len(founts),'pitch',len(pitch),'med',len(med),'fnd',fnd,'lawn',len(out['lawn']))
