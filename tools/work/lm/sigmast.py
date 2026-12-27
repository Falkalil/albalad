from core import *
def head(q,x,y,z,s=1.0):
    """رأس إشارة: صندوق أسود بلوحة خلفية وثلاث عدسات بمظلات"""
    k='#17191b';q.obj(bevbox(x-.17*s,x+.17*s,y,y+.20*s,z-.52*s,z+.52*s,b=.02),'metal',k);q.box(x-.27*s,x+.27*s,y+.09*s,y+.11*s,z-.62*s,z+.62*s,'metal','#202326')
    for a in((x-.27*s,x+.27*s,z-.62*s,z-.59*s),(x-.27*s,x+.27*s,z+.59*s,z+.62*s),(x-.27*s,x-.24*s,z-.62*s,z+.62*s),(x+.24*s,x+.27*s,z-.62*s,z+.62*s)):q.box(a[0],a[1],y+.080*s,y+.09*s,a[2],a[3],'conc','#e9e7df',(.05,.05,.05))
    for i in range(3):
        c=z+(.335-.335*i)*s;r=.125*s;n=14
        for j in range(n):   # مظلة العدسة
            t0,t1=math.pi*(-.12+1.24*j/n),math.pi*(-.12+1.24*(j+1)/n);A,B=[(x+r*math.cos(t),c+r*math.sin(t)) for t in(t0,t1)];f=.20*s;P=[(A[0],y,A[1]),(B[0],y,B[1]),(B[0],y-f*(.55+.45*math.sin(min(math.pi,max(0,t1)))),B[1]),(A[0],y-f*(.55+.45*math.sin(min(math.pi,max(0,t0)))),A[1])];q.poly(P,'metal',k);q.poly(P[::-1],'metal','#0d0e0f')
def mast():
    m=M();g='#6f7478'
    m.lathe(0,0,[(.30,0),(.30,.06),(.17,.08),(.16,.5),(.13,.55),(.10,6.4),(0,6.45)],14,'metal',g);[m.cyl(.22*math.cos(t),.22*math.sin(t),.06,.12,.025,.025,6,'metal','#3a3d40') for t in[i*math.pi/2+.4 for i in range(4)]]
    m.obj(curve([(0,0,5.7),(-.8,0,6.15),(-2.6,0,6.35),(-5.3,0,6.4)],.06,6,bres=2),'metal',g);m.obj(curve([(0,0,4.6),(-1.3,0,6.18)],.03,1,bez=False,bres=1),'metal',g)
    for x in(-5.0,-2.4):m.cyl(x,0,6.38,6.42,.02,.02,5,'metal',g);m.box(x-.03,x+.03,-.02,.03,5.95,6.38,'metal',g);head(m,x,-.12,5.72,1.0)
    m.box(-.05,.0,-.2,.0,2.85,2.90,'metal',g);m.box(-.05,.0,-.2,.0,3.35,3.40,'metal',g);head(m,0,-.34,3.12,.85)
    m.obj(bevbox(.13,.45,-.13,.13,.35,1.25,.015),'metal','#8b9093');m.box(-.11,-.10,-.10,.10,1.0,1.3,'metal','#d9b32c')
    return m
