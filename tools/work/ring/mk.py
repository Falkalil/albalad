import json,random,math,numpy as np
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
from shapely.strtree import STRtree
random.seed(3);R=json.load(open('ring.json'));L=box(-1078,-978,1283,953)
def ring(p):return [round(v*2)/2 for q in list(p.exterior.coords)[:-1] for v in q]
P=lambda f:np.array(f).reshape(-1,2)
rl=[]
for k,n,w,q in R['r']:
    g=LineString(P(q)).intersection(L)
    for s in(g.geoms if hasattr(g,'geoms') else [g]):
        if s.length>25:rl.append([k,n,w,[round(v,1) for c in s.coords for v in c]])
W=json.load(open('w5.json'))
_al=[LineString(P(r[3])) for r in rl]+[LineString(P(r[3])) for i,r in enumerate(W['r']) if r[0]=='primary' and i!=158]
_sn=lambda x,y:min(((l,l.interpolate(l.project(Point(x,y)))) for l in _al),key=lambda t:t[1].distance(Point(x,y)))[1]
_a,_b=_sn(-184,560),_sn(-69,527);print('snap',_a,_b)
rl.append(['tertiary','ميدان البيعة',9,[round(v,1) for q in[(_a.x,_a.y),(-172.3,552),(-157,538),(-146,531.5),(-112.3,527.6),(-84.5,526),(_b.x,_b.y)] for v in q]])
rb=unary_union([LineString(P(r[3])).buffer(r[2]/2+3.4) for r in rl]+[LineString(P(r[3])).buffer(r[2]/2+3.4) for r in W['r'] if r[0] in('primary','secondary','tertiary')])
co=unary_union([LineString(P(r[3])) for r in rl]);wa=unary_union([Polygon(P(w[0]),[P(h) for h in w[1:]]).buffer(0) for w in R['water']]);gr=unary_union([Polygon(P(w[0])).buffer(0) for w in R['green']])
cu=unary_union([Polygon(P(b[0])).buffer(0) for b in W['b']]).buffer(2.2)
lb=[];osm=43;n=0
for i,(p,f,st,e,_) in enumerate(R['b']):
    g=Polygon(P(p)).buffer(0)
    if i>=osm:
        if g.intersects(box(-262,745,-160,895)) or g.distance(Point(-150,520))<78 or g.distance(Point(-560,280))<62 or g.distance(Point(-625,240))<95 or g.distance(Point(-255,565))<95 or Point(g.centroid).distance(Point(-655,-10))<60:continue
        if g.area<130 or random.random()<.14:continue
    if not L.contains(g) or g.intersects(rb) and i>=osm or g.intersects(cu) or g.intersects(wa):continue
    if i>=osm and g.distance(co)>330 and random.random()<.45:continue
    g=g.simplify(.6)
    if g.geom_type!='Polygon':continue
    c=list(g.exterior.coords)[:-1]
    if not g.exterior.is_ccw:c=c[::-1]
    ee=''
    for a in range(len(c)):
        u,v=c[a],c[(a+1)%len(c)];l=math.hypot(v[0]-u[0],v[1]-u[1]);nx,ny=(v[1]-u[1])/l,-(v[0]-u[0])/l;m=Point((u[0]+v[0])/2+nx*6,(u[1]+v[1])/2+ny*6);ee+='2' if l>5 and m.distance(co)<24 else '1' if l>4 else '0'
    lb.append([[round(v,1) for q in c for v in q],f,st,ee,1 if i<osm else 0])
def simp(rs,t,mn,op=0):
    o=[]
    for r in rs:
        g=Polygon(P(r[0]),[P(h) for h in r[1:]]).buffer(0).intersection(L).buffer(-op).buffer(op).simplify(t)
        for s in(g.geoms if hasattr(g,'geoms') else [g]):
            if s.geom_type=='Polygon' and s.area>mn:o.append([ring(s)]+[[round(v*2)/2 for q in list(h.coords)[:-1] for v in q] for h in s.interiors if Polygon(h).area>40])
    return o
def wrap(rs):return [r if isinstance(r[0],list) else [r] for r in rs]
out=dict(b=lb,r=rl,water=simp(wrap(R['water']),1,200),road=simp(wrap(R['road']),.5,220,1.7),green=simp(wrap(R['green']),1,100),sand=simp(wrap(R['sand']),2,300))
s='window.RING='+json.dumps(out,separators=(',',':'),ensure_ascii=False)+';';open('../b5/ring.js','w').write(s);print(len(s)//1024,'KB',{k:len(v) for k,v in out.items()},sum(e.count('2') for _,_,_,e,_ in lb),sum(len(p)//2 for p,*_ in lb))
print([(r[1],[round(v) for v in r[3][:2]],[round(v) for v in r[3][-2:]]) for r in rl])
# تداخل المتحف الجديد
a=math.radians(87);c,s_=math.cos(a),math.sin(a);T=lambda x,y:(-479+c*x-s_*y,-264.5+s_*x+c*y)
mu=Polygon([T(*q) for q in[(0,0),(44,0),(44,33),(0,33)]]);print('museum hits',[(i,round(Polygon(P(b[0])).buffer(0).intersection(mu).area)) for i,b in enumerate(W['b']) if Polygon(P(b[0])).buffer(0).intersects(mu)],[(r[1],r[0],r[2]) for r in W['r'] if LineString(P(r[3])).buffer(r[2]/2).intersects(mu)],W['b'][271])
from shapely.geometry.polygon import orient
mb=Polygon([T(*q) for q in[(-1.5,0),(45.5,0),(45.5,34.5),(-1.5,34.5)]]);b=W['b'][268];g0=Polygon(P(b[0])).buffer(0);d=orient(g0.difference(mb).simplify(.3));cc=list(d.exterior.coords)[:-1];oe=P(b[0]);ex=''
for i in range(len(cc)):
    m=Point((cc[i][0]+cc[(i+1)%len(cc)][0])/2,(cc[i][1]+cc[(i+1)%len(cc)][1])/2);l=math.dist(cc[i],cc[(i+1)%len(cc)]);k=min(range(len(oe)),key=lambda j:LineString([oe[j],oe[(j+1)%len(oe)]]).distance(m))
    ex+='0' if l<3 else b[3][k] if LineString([oe[k],oe[(k+1)%len(oe)]]).distance(m)<.3 else '1'
mp=[round(v,2) for q in[(0,0),(15.6,0),(15.6,5),(28.4,5),(28.4,0),(44,0),(44,33),(0,33)] for v in T(*q)]
fix={'268':[[round(v,1) for q in cc for v in q],ex],'271':[mp,'11111111'],'196':[[-600.5,307.4,-569.5,250.2,-532,305],'111']}
open('../b5/ring.js','a').write('RING.fix='+json.dumps(fix,separators=(',',':'))+';');print(ex,T(22,-7))
print(Polygon(P(mp)).exterior.is_ccw)

# ميدان البيعة: الجزيرة والساحة الجنوبية من بين الشوارع
from shapely.geometry import MultiPolygon
al=[LineString(P(r[3])).buffer(r[2]/2+3.2) for r in rl]+[LineString(P(r[3])).buffer(r[2]/2+3.2) for i,r in enumerate(W['r']) if r[0] in('primary','secondary','tertiary') and i!=158]
wh=unary_union([Polygon(P(b[0])).buffer(0) for b in W['b']]).buffer(2)
sm=unary_union([LineString(P(r[3])).buffer(r[2]/2+1) for r in W['r'] if r[0] not in('primary','secondary','tertiary')])
F=box(-300,430,20,680).difference(unary_union(al))
def pickp(x,y,sub=None):
    G=F if sub is None else F.difference(sub);gs=[g for g in(G.geoms if hasattr(G,'geoms') else [G])];return min(gs,key=lambda g:g.distance(Point(x,y)))
isl=pickp(-114,562);sq=pickp(-160,490,unary_union([wh,sm]))
for n,g in(('island',isl),('square',sq)):print(n,round(g.area),[round(v) for v in g.bounds],g.contains(Point(-114,562)),g.contains(Point(-160,490)),g.contains(Point(-212,480)))
rr=lambda g:[round(v,1) for q in list(orient(Polygon(g.buffer(-1.5).buffer(1.5).simplify(.4).exterior)).exterior.coords)[:-1] for v in q]
w2_=lambda px,py:(-300+px/4,890-py/4)
plaza=[round(v,1) for q in[(235,200),(255,755),(630,715),(575,240),(550,222),(410,205),(400,180)][::1] for v in w2_(*q)]
bay=dict(island=rr(isl),square=rr(sq),plaza=plaza)
open('../b5/ring.js','a').write('RING.bay='+json.dumps(bay,separators=(',',':'))+';')
print(bay)
print([(r[1],r[0],[round(v) for v in r[3]]) for r in W['r'] if LineString(P(r[3])).distance(Point(-150,480))<45])
