import cv2,json,numpy as np,math,random
from shapely.geometry import Polygon,LineString,Point,box,MultiPolygon
from shapely.ops import unary_union,polylabel
from shapely import affinity
from shapely.strtree import STRtree
random.seed(7)
o=cv2.imread('st.png').astype(int);H,W=o.shape[:2];B,G,R=o[...,0],o[...,1],o[...,2]
WD=json.load(open('w5.json'))
def near(c,t):return (abs(R-c[0])<=t)&(abs(G-c[1])<=t)&(abs(B-c[2])<=t)
water=near((170,211,223),9);bld=near((217,208,201),7)|near((197,183,172),9)
orange=near((252,214,164),9);yellow=near((247,250,191),9);pink=near((232,146,162),12)|near((249,178,156),10);white=near((255,255,255),4)
green=near((205,235,176),9)|near((200,250,204),9)|near((170,203,175),8)
brown=near((199,199,180),7);grey=near((224,223,223),5)
ped=near((221,221,232),5)
K=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def cl(m,a,b=0):
    m=m.astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,K(a));return cv2.morphologyEx(m,cv2.MORPH_OPEN,K(b)) if b else m
big=cl(orange|yellow|pink,11,5);wr=cl(white,5,4)
wat=cl(water,13,7);bl=cl(bld,5,4);gr=cl(green,11,7);br=cl(brown,9,7)
road=cl((big|wr)>0,5,3)
w2=lambda c:(c[0]-1120.,990.-c[1])
def polys(m,mn,eps,holes=False):
    cs,h=cv2.findContours(m,cv2.RETR_CCOMP if holes else cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE);out=[]
    for i,c in enumerate(cs):
        if holes and h[0][i][3]>=0:continue
        if cv2.contourArea(c)<mn:continue
        q=cv2.approxPolyDP(c,eps,True)[:,0]
        if len(q)<3:continue
        hs=[]
        if holes:
            j=h[0][i][2]
            while j>=0:
                if cv2.contourArea(cs[j])>60:
                    e=cv2.approxPolyDP(cs[j],eps,True)[:,0]
                    if len(e)>=3:hs.append([w2(v) for v in e])
                j=h[0][j][0]
        P=Polygon([w2(v) for v in q],hs).buffer(0)
        out+=[g for g in (P.geoms if hasattr(P,'geoms') else [P]) if g.area>mn]
    return out
# الطرق الكبرى: رسم تقريبي ثم ضبط على منتصف الطريق في الخريطة
bg=big.astype(np.uint8)|wr
A=lambda L:[(x*1.3333-920,840-y*1.3333) for x,y in L]
F=lambda L:[(x/.62-1120,990-y/.62) for x,y in L]
def snap(L,m,rng=16,ends=()):
    ls=LineString(L);n=max(2,int(ls.length/12));P=[ls.interpolate(i/n,normalized=True) for i in range(n+1)];o_=[]
    for i,p in enumerate(P):
        a=P[max(0,i-1)];b=P[min(n,i+1)];dx,dy=b.x-a.x,b.y-a.y;l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l;run=[];best=None
        for k in range(-rng,rng+1):
            c,r=int(p.x+nx*k+1120),int(990-(p.y+ny*k));ok=0<=r<H and 0<=c<W and m[r,c]>0
            if ok:run.append(k)
            if (not ok or k==rng) and run:
                mid=(run[0]+run[-1])/2
                if best is None or abs(mid)<abs(best):best=mid
                run=[]
        o_.append((p.x,p.y,nx,ny,best))
    d=np.array([x[4] if x[4] is not None else np.nan for x in o_],float);i=np.arange(len(d));ok=~np.isnan(d);d=np.interp(i,i[ok],d[ok]) if ok.any() else d*0
    d=np.convolve(np.pad(d,2,mode='edge'),np.ones(5)/5,'valid');q=[(x[0]+x[2]*e,x[1]+x[3]*e) for x,e in zip(o_,d)]
    return list(LineString(q).simplify(.7).coords)
only=lambda *m:cl(np.any(m,axis=0),9,5)
OR=only(orange);YE=only(yellow);PK=only(pink)
NR=[('primary','طريق الملك عبدالعزيز',14,A([(358,320),(383,274),(440,272),(500,258)]),OR),
('primary','طريق الملك عبدالعزيز',14,A([(378,282),(350,330),(290,440),(230,495),(197,497)]),OR),
('primary','شارع حائل',14,A([(179,461),(170,405),(152,365),(163,300),(172,230),(180,170),(205,90),(240,0)])+F([(372,20),(384,0)]),OR),
('primary','طريق الكورنيش',14,F([(247,408),(175,447),(100,465),(0,455)]),OR),
('primary','طريق الملك عبدالعزيز',14,A([(355,940),(378,990),(410,1022),(470,1033),(540,1030),(671,990)]),OR),
('primary','طريق المدينة المنورة',14,A([(606,176),(594,110),(583,40)])+F([(605,120),(588,0)]),OR),
('primary','ميدان البيعة',12,A([(645,216),(653,196),(640,180),(606,174),(570,188),(540,222),(514,252)]),OR),
('secondary','شارع المطار',12,A([(652,194),(700,150),(760,100),(812,58),(870,30)])+F([(905,75),(1035,2)]),YE),
('secondary','شارع خالد بن الوليد',11,A([(830,250),(826,180),(830,100),(822,52)])+F([(797,90),(770,0)]),YE),
('primary','شارع حائل',14,A([(207,848),(197,930),(187,1000),(190,1100)])+F([(275,1000),(288,1090),(290,1118)]),OR),
('primary','طريق الملك فهد',22,F([(5,1205),(130,1210),(290,1205),(440,1190),(600,1180),(740,1172),(900,1150),(1080,1108),(1240,1035),(1360,945),(1440,830),(1475,730),(1480,630),(1455,530),(1420,420),(1370,250),(1320,100),(1282,4)]),PK),
('tertiary','وادي مكة',9,F([(1037,618),(1062,610),(1090,570),(1150,550),(1270,528),(1360,518),(1400,530),(1440,575),(1462,610)]),wr),
('tertiary','شارع باب شريف',9,F([(682,917),(692,1060),(683,1178)]),wr),
('tertiary','طريق البحيرة',9,F([(268,498),(215,540),(165,600),(120,690),(125,745),(125,800),(70,860),(50,950)]),wr)]
old=[(i,LineString(np.array(r[3]).reshape(-1,2))) for i,r in enumerate(WD['r']) if r[0] in('primary','secondary','tertiary') and i!=158]
new=[]
for k,n,w,L,m in NR: new.append([k,n,w,snap(L,m)])
al=lambda j:[l for _,l in old]+[LineString(x[3]) for t,x in enumerate(new) if t!=j]
for j,x in enumerate(new):
    for e in(0,-1):
        p=Point(x[3][e]);L=min(al(j),key=lambda l:l.distance(p));d=L.distance(p)
        if .05<d<30:
            c=L.interpolate(L.project(p))
            ve=[Point(L.coords[0]),Point(L.coords[-1])]
            for v in ve:
                if v.distance(p)<16:c=v
            if e==0:x[3]=[(c.x,c.y)]+x[3]
            else:x[3]=x[3]+[(c.x,c.y)]
        print(x[1],x[2],e,'gap',round(d,1),[round(v) for v in x[3][e]])
# المباني
corem=np.zeros((H,W),np.uint8)
exist=[]
for b in WD['b']:
    p=Polygon(np.array(b[0]).reshape(-1,2)).buffer(0);exist.append(p)
ex=unary_union(exist);tree=STRtree(exist)
nb=[]
bigl=unary_union([LineString(x[3]).buffer(x[2]/2+2.5) for x in new]+[l.buffer(9) for _,l in old])
for p in polys(bl,45,1.6):
    if p.intersection(ex).area>.12*p.area:continue
    p=p.difference(bigl).buffer(0)
    if p.geom_type!='Polygon' or p.area<40:continue
    mr=p.minimum_rotated_rectangle
    if p.area>.8*mr.area:p=mr
    nb.append(('osm',p.simplify(.8)))
rp=polys(road,60,1.0,True);wp=polys(wat,300,1.2,True);gp=polys(gr,150,1.5);bp=polys(br,300,2,True)
rdU=unary_union(rp);watU=unary_union(wp).buffer(1.5);gU=unary_union(gp);cem=Polygon(np.array(WD['cem']).reshape(-1,2)) if isinstance(WD['cem'][0],(int,float)) else None
hull=box(-1090,-1010,1300,960)
osmb=unary_union([p for _,p in nb]+[ex])
gm=cl(grey,5,3);land=unary_union(polys(gm,250,1.2,True))
# الجوامع والمواقف والبنك: لا تعبئة قربها
keep=unary_union([Point(-628,261).buffer(75),Point(-505,-242).buffer(48),Point(-530,-5).buffer(80),box(-790,-190,-650,250),Point(-137,440).buffer(60)])
free=land.difference(unary_union([rdU.buffer(1.8),osmb.buffer(4),watU.buffer(9),gU.buffer(2),bigl,keep])).buffer(-1).buffer(1).intersection(hull)
core=Polygon([(-300,455),(110,420),(330,380),(545,90),(545,-60),(400,-420),(-300,-420),(-440,-330),(-440,400)])
free=free.difference(core)
segs=[LineString(x[3]) for x in new]+[l for _,l in old]
inf=[]
for g in(free.geoms if hasattr(free,'geoms') else [free]):
    if g.area<150:continue
    mr=np.array(g.minimum_rotated_rectangle.exterior.coords);d=max(((mr[i+1]-mr[i]) for i in range(2)),key=lambda v:np.hypot(*v));ang=math.degrees(math.atan2(d[1],d[0]))
    h=affinity.rotate(g,-ang,origin=(0,0));x0,y0,x1,y1=h.bounds;y=y0;r=0
    while y<y1:
        x=x0-random.random()*6;k=0;dh=random.uniform(17,23)
        while x<x1:
            w=random.uniform(17,29);c=box(x,y,x+w,y+dh).intersection(h)
            for q in(c.geoms if hasattr(c,'geoms') else [c]):
                if q.geom_type!='Polygon':continue
                q=q.buffer(-.8,join_style=2).buffer(.7,join_style=2).simplify(.6)
                if q.geom_type!='Polygon' or q.area<95 or random.random()<.12:continue
                m=q.minimum_rotated_rectangle;s=np.array(m.exterior.coords);s=sorted(np.hypot(*(s[i+1]-s[i])) for i in range(2))
                if s[0]<7:continue
                inf.append(('inf',affinity.rotate(q,ang,origin=(0,0))))
            x+=w+(3.2 if k%2 else .6);k+=1
        y+=dh+(5 if r%2 else .8);r+=1
alln=nb+inf;print('osm',len(nb),'inf',len(inf))
def dist(p):return min(l.distance(p) for l in segs)
out=[]
rdB=rdU.buffer(4)
for s,p in alln:
    p=Polygon(p.exterior).buffer(0)
    if p.geom_type!='Polygon':continue
    c=list(p.exterior.coords)[:-1]
    if Polygon(c).exterior.is_ccw is False:c=c[::-1]
    a=p.area;d=dist(p);fl=random.choice([5,6,7,8]) if d<22 and a>250 else random.choice([3,4,4,5]) if a>120 else random.choice([2,3])
    if a>2500:fl=random.choice([3,4])
    st=random.choice([4,5,5,6,7]) ;e=''
    for i in range(len(c)):
        u,v=c[i],c[(i+1)%len(c)];L=math.hypot(v[0]-u[0],v[1]-u[1]);nx,ny=(v[1]-u[1])/L,-(v[0]-u[0])/L;m=Point((u[0]+v[0])/2+nx*5,(u[1]+v[1])/2+ny*5)
        e+='2' if d<30 and L>5 and min(l.distance(m) for l in segs)<16 else '1' if L>4 else '0'
    out.append([[round(v,1) for q in c for v in q],fl,st,e,0])
def flat(g):return [[[round(v,1) for q in list(r.coords)[:-1] for v in q] for r in [g.exterior,*g.interiors]] ]
def multi(U):
    r=[]
    for g in(U.geoms if hasattr(U,'geoms') else [U]):
        if g.geom_type=='Polygon' and g.area>40:r+=flat(g)
    return r
coreR=box(-640,-520,560,470)
rr=rdU.difference(unary_union([l.buffer(5) for _,l in old]+[LineString(x[3]).buffer(x[2]/2) for x in new])).buffer(-.6).buffer(.6).intersection(hull)
res=dict(b=out,r=[[k,n,w,[round(v,1) for q in L for v in q]] for k,n,w,L in new],water=multi(unary_union(wp).intersection(hull)),road=multi(rr.difference(Polygon([(-300,455),(330,380),(545,90),(545,-60),(400,-420),(-300,-460)]))),green=multi(gU.intersection(hull)),sand=multi(unary_union(bp).simplify(2).intersection(hull)))
json.dump(res,open('ring.json','w'),ensure_ascii=False,separators=(',',':'));print({k:len(v) for k,v in res.items()},len(json.dumps(res)))
im=np.full((H,W,3),235,np.uint8);P=lambda f:np.array([[f[i]+1120,990-f[i+1]] for i in range(0,len(f),2)],int)
for k,c in(('sand',(170,200,215)),('green',(150,210,160)),('road',(140,140,140)),('water',(220,190,120))):
    for q in res[k]:cv2.fillPoly(im,[P(x) for x in q],c)
for x in res['r']:cv2.polylines(im,[P(x[3])],False,(60,60,220),x[2])
for b in WD['b']:cv2.fillPoly(im,[P(b[0])],(150,150,190))
for i,b in enumerate(res['b']):cv2.fillPoly(im,[P(b[0])],(60,120,60) if i<len(nb) else (200,120,60))
cv2.imwrite('ring.png',cv2.resize(im,None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
