from core import *
import random
# وحدات واجهات: كل وحدة 4 × 3.6 م، الواجهة على y=0 والخارج نحو -y
S=dict(A=dict(w='#e9ddc6',t='#cdb994',f='#f5eee0',al='#6b4a34'),B=dict(w='#e6e4df',t='#a89a88',f='#f4f3f0',al='#2c2f33'),C=dict(w='#efe9dd',t='#8a5a3a',f='#fbf7ee',al='#5a3826'))
def cell(q,H,holes,c):
    xs=sorted({-2,2,*[v for h in holes for v in h[:2]]});zs=sorted({0,H,*[v for h in holes for v in h[2:4]]})
    for a,b in zip(xs,xs[1:]):
        for e,f in zip(zs,zs[1:]):
            if any(h[0]<(a+b)/2<h[1] and h[2]<(e+f)/2<h[3] for h in holes):continue
            q.poly([(a,0,e),(b,0,e),(b,0,f),(a,0,f)],'plas',c)
def bx(q,*a,c,m='plas',g=(0,0,0),sk=''):q.box(*a,m,c,g,skip=sk)
def win(q,x0,x1,z0,z1,s,lit,cur='#d8cdb8',n=2,grille=False,shut=False,d=.20,bars=0):
    for P in([(x0,0,z0),(x1,0,z0),(x1,d,z0),(x0,d,z0)],[(x1,0,z0),(x1,0,z1),(x1,d,z1),(x1,d,z0)],[(x1,0,z1),(x0,0,z1),(x0,d,z1),(x1,d,z1)],[(x0,0,z1),(x0,0,z0),(x0,d,z0),(x0,d,z1)]):q.poly(P,'plas',s['w'])
    al=s['al'];g=(1.25,.86,.44) if lit else (.015,.017,.02);w=(x1-x0)/n
    q.poly([(x0,d,z0),(x1,d,z0),(x1,d,z1),(x0,d,z1)],'glass','#2f3d44' if not lit else '#8a7a58',g)
    for i in range(n+1):x=x0+i*w;bx(q,max(x0,x-.035),min(x1,x+.035),d-.07,d,z0,z1,c=al,sk='ntb')
    for z in(z0,z1-.06):bx(q,x0,x1,d-.07,d,z,z+.06,c=al,sk='nwe')
    if z1-z0>1.7:bx(q,x0,x1,d-.06,d,z0+.72,z0+.76,c=al,sk='nwe')
    # ستارة خلف الزجاج: ثنيات على جانب
    if cur:
        k=7;cw=(x1-x0)*.30
        for i in range(k):a=x0+.05+cw*i/k;b=a+cw/k;o=.004+(.012 if i%2 else 0);q.poly([(a,d-o,z0+.07),(b,d-(.016-o),z0+.07),(b,d-(.016-o),z1-.07),(a,d-o,z1-.07)],'plas',cur,(.55,.40,.22) if lit else (0,0,0))
    if bars:
        for i in range(bars):x=x0+(x1-x0)*(i+.5)/bars;bx(q,x-.011,x+.011,.03,.052,z0,z1,c='#1f1f20',sk='ntb')
        for z in(z0+.12,(z0+z1)/2,z1-.12):bx(q,x0,x1,.025,.055,z-.014,z+.014,c='#1f1f20',sk='nwe')
    if shut:
        for sg in(-1,1):
            a,b=(x0-.52,x0-.04) if sg<0 else (x1+.04,x1+.52);bx(q,a,b,-.05,0,z0,z1,c=s['t'],sk='n')
            for i in range(int((z1-z0-.16)/.12)):z=z0+.08+i*.12;q.poly([(a+.05,-.055,z),(b-.05,-.055,z),(b-.05,-.075,z+.085),(a+.05,-.075,z+.085)],'plas',s['al'])
def surround(q,x0,x1,z0,z1,s,w=.11,o=.055,sill=True,hood=True):
    f=s['f'];bx(q,x0-w,x0,-o,0,z0,z1,c=f,sk='n');bx(q,x1,x1+w,-o,0,z0,z1,c=f,sk='n');bx(q,x0-w,x1+w,-o,0,z1,z1+w,c=f,sk='n')
    if sill:bx(q,x0-w-.05,x1+w+.05,-.14,0,z0-.09,z0,c=f,sk='n')
    if hood:bx(q,x0-w-.08,x1+w+.08,-.32,0,z1+w,z1+w+.09,c=f,sk='n')
def ac(q,x,z,y=-.38):
    bx(q,x-.42,x+.42,y,y+.30,z,z+.58,c='#dcdad3');bx(q,x-.40,x-.36,y+.3,0,z-.05,z,c='#8a8a86');bx(q,x+.36,x+.40,y+.3,0,z-.05,z,c='#8a8a86')
    for r,c in((.235,'#4a4b4c'),(.20,'#7d7e7e'),(.05,'#c9c9c4')):q.poly([(x-.12+r*math.cos(t*math.pi/8),y-.004-(.235-r)*.02,z+.29+r*math.sin(t*math.pi/8)) for t in range(16)],'plas',c)
    for i in range(5):bx(q,x+.18,x+.36,y-.006,y,z+.14+i*.07,z+.165+i*.07,c='#9a9994',sk='n')
    bx(q,x+.40,x+.43,-.03,0,0,z+.2,c='#e8e6e0',sk='n')
def rail(q,x0,x1,y,z,s,kind):
    if kind=='solid':
        for a in((x0,x1,y,y+.10),(x0,x0+.10,y+.10,0),(x1-.10,x1,y+.10,0)):bx(q,*a,z,z+.92,c=s['w'])
        bx(q,x0-.04,x1+.04,y-.04,y+.14,z+.92,z+1.0,c=s['f']);bx(q,x0+.25,x1-.25,y-.03,y,z+.2,z+.7,c=s['t'],sk='n')
    elif kind=='bal':
        bx(q,x0,x1,y,y+.14,z+.86,z+.97,c=s['f']);bx(q,x0,x1,y,y+.14,z,z+.08,c=s['f'])
        n=int((x1-x0)/.24)
        for i in range(n):x=x0+(x1-x0)*(i+.5)/n;q.lathe(x,y+.07,[(.045,z+.08),(.03,z+.2),(.065,z+.42),(.03,z+.66),(.045,z+.86)],6,'plas',s['f'])
        for a in((x0,x0+.10),(x1-.10,x1)):bx(q,*a,y+.14,0,z,z+.97,c=s['f'])
    elif kind=='iron':
        for zz in(z+.06,z+.95):bx(q,x0,x1,y,y+.035,zz,zz+.04,c='#26282a');bx(q,x0,x0+.035,y,0,zz,zz+.04,c='#26282a');bx(q,x1-.035,x1,y,0,zz,zz+.04,c='#26282a')
        n=int((x1-x0)/.125)
        for i in range(n+1):x=x0+(x1-x0-.02)*i/n;bx(q,x,x+.018,y+.008,y+.026,z+.08,z+.95,c='#26282a',sk='tb')
        for sx in(x0,x1-.02):
            for i in range(1,8):yy=y+(-y)*i/8;bx(q,sx,sx+.018,yy,yy+.018,z+.08,z+.95,c='#26282a',sk='tb')
    elif kind=='glass':
        bx(q,x0,x1,y,y+.03,z+.08,z+.9,c='#7fa3a8',m='glass');bx(q,x0,x1,y-.01,y+.045,z+.9,z+.96,c='#b9bcbd');bx(q,x0,x0+.03,y+.03,0,z+.08,z+.9,c='#7fa3a8',m='glass');bx(q,x1-.03,x1,y+.03,0,z+.08,z+.9,c='#7fa3a8',m='glass')
        for a in((x0,x0+.03),(x1-.03,x1)):bx(q,*a,y,0,z+.9,z+.96,c='#b9bcbd')
def balcony(q,x0,x1,s,kind,dep=1.05):
    bx(q,x0,x1,-dep,0,-.16,.04,c=s['f'],sk='n');rail(q,x0+.02,x1-.02,-dep+.03,.04,s,kind)
def rowshan(q,x0,x1,z0,z1,s,lit,dep=.62):
    """روشان خشبي بارز بمشربيات"""
    w=s['t'];d=s['al'];g=(.95,.60,.27) if lit else (.03,.02,.012);bx(q,x0,x1,-dep,0,z0,z0+.75,c=w,sk='n');n=3;pw=(x1-x0)/n
    for i in range(n):a=x0+i*pw+.08;bx(q,a,a+pw-.16,-dep-.03,-dep,z0+.12,z0+.63,c=d,sk='n');bx(q,a+.07,a+pw-.23,-dep-.05,-dep-.03,z0+.19,z0+.56,c=w,sk='n')
    q.poly([(x0+.04,-dep+.08,z0+.75),(x1-.04,-dep+.08,z0+.75),(x1-.04,-dep+.08,z1),(x0+.04,-dep+.08,z1)],'plas','#3a2618',g)
    for sx,k in((x0+.06,-1),(x1-.06,1)):P=[(sx,-dep+.08,z0+.75),(sx,0,z0+.75),(sx,0,z1),(sx,-dep+.08,z1)];q.poly(P if k>0 else P[::-1],'plas','#3a2618',g)
    for i in range(n+1):x=x0+i*pw;bx(q,max(x0,x-.045),min(x1,x+.045),-dep,-dep+.08,z0+.75,z1,c=w,sk='ntb')
    for z in(z0+.75,z0+1.45,z1-.07):bx(q,x0,x1,-dep,-dep+.09,z,z+.07,c=w,sk='nwe')
    for i in range(n):
        a=x0+i*pw+.045;b=a+pw-.09
        for z_0,z_1 in((z0+.82,z0+1.45),(z0+1.52,z1-.07)):
            m=5;k=max(2,round((z_1-z_0)/((b-a)/m)))
            for u in range(1,m):x=a+(b-a)*u/m;bx(q,x-.012,x+.012,-dep+.02,-dep+.045,z_0,z_1,c=w,sk='ntbwe')
            for v in range(1,k):z=z_0+(z_1-z_0)*v/k;bx(q,a,b,-dep+.015,-dep+.045,z-.012,z+.012,c=w,sk='nwe')
    for k in(0,1):
        X=x0+.0 if k==0 else x1-.05
        for v in range(1,8):z=z0+.75+(z1-z0-.75)*v/8;bx(q,X,X+.05,-dep+.08,0,z-.012,z+.012,c=w)
        for y in(-dep+.25,-dep+.42):bx(q,X,X+.05,y-.012,y+.012,z0+.75,z1,c=w,sk='tb')
    bx(q,x0-.10,x1+.10,-dep-.12,0,z1,z1+.09,c=w,sk='n');bx(q,x0-.03,x1+.03,-dep-.05,0,z1+.09,z1+.2,c=d,sk='n')
    for i in range(9):x=x0+(x1-x0)*(i+.5)/9;q.poly([(x-.09,-dep-.121,z1),(x,-dep-.121,z1-.14),(x+.09,-dep-.121,z1)][::1],'plas',d);q.poly([(x-.09,-dep-.12,z1),(x,-dep-.12,z1-.14),(x+.09,-dep-.12,z1)][::-1],'plas',d)
    for x in(x0+.15,(x0+x1)/2,x1-.15):q.poly([(x-.05,0,z0-.42),(x+.05,0,z0-.42),(x+.05,-dep+.05,z0),(x-.05,-dep+.05,z0)],'plas',d);q.poly([(x+.05,0,z0-.42),(x+.05,0,z0),(x+.05,-dep+.05,z0)],'plas',d);q.poly([(x-.05,0,z0-.42),(x-.05,-dep+.05,z0),(x-.05,0,z0)],'plas',d)
def cloth(q,x0,x1,y,z):
    x=x0
    for i,c in enumerate(('#c9d6dd','#a33b35','#f2efe6','#3f6a86','#e8c86a')):
        w=(x1-x0)/5*.86;h=(.62,.48,.7,.55,.5)[i]
        for f in(1,-1):P=[(x,y,z-h),(x+w,y-.02,z-h),(x+w,y,z),(x,y,z)];q.poly(P[::f],'plas',c)
        x+=(x1-x0)/5
def module(st,k,rs=1):
    s=S[st];q=M();H=3.6;lit=k in(1,4,6);W=s['w']
    base=lambda h:cell(q,H,h,W)
    slab=lambda c=None,o=.05,h=.16:bx(q,-2,2,-o,0,-.02,h-.02,c=c or s['f'],sk='nwe')
    if st=='A':
        if k in(0,5):base([(-1.55,-.35,1.0,2.5),(.35,1.55,1.0,2.5)]);[ (win(q,a,b,1.0,2.5,s,lit and a<0 or k==5 and a>0),surround(q,a,b,1.0,2.5,s)) for a,b in((-1.55,-.35),(.35,1.55))];ac(q,-.0 if k==0 else -1.0,.18);slab()
        elif k in(1,6):base([(-1.05,1.05,.04,2.55)]);win(q,-1.05,1.05,.04,2.55,s,lit,n=3);surround(q,-1.05,1.05,.04,2.55,s,sill=False,hood=False);balcony(q,-1.75,1.75,s,'solid' if k==1 else 'bal');slab();k==6 and cloth(q,-1.3,.4,-.55,1.75);bx(q,-.10,.10,-.12,0,2.82,3.02,c='#e8e0c8',g=(1.4,1.0,.5))
        elif k in(2,7):base([(-.8,.8,.95,2.6)]);win(q,-.8,.8,.95,2.6,s,lit,shut=k==2,bars=7 if k==7 else 0);surround(q,-.8,.8,.95,2.6,s,hood=k==7);ac(q,1.35,.35);slab()
        elif k==3:base([(-.38,.38,1.5,2.4)]);win(q,-.38,.38,1.5,2.4,s,False,n=1,cur=None);surround(q,-.38,.38,1.5,2.4,s,hood=False);[bx(q,x-.05,x+.05,-.10,0,0,3.6,c='#c9c2b2',sk='ntb') for x in(1.0,1.18)];slab()
        else:base([(-1.55,1.55,.9,2.5)]);win(q,-1.55,1.55,.9,2.5,s,True,n=4);surround(q,-1.55,1.55,.9,2.5,s);slab()
    elif st=='B':
        for x0,x1 in((-2,-1.72),(1.72,2)):bx(q,x0,x1,-.10,0,0,H,c=s['t'],sk='ntb')
        for z in np.arange(.3,3.5,.4):
            for x0,x1 in((-2,-1.72),(1.72,2)):bx(q,x0,x1,-.106,-.10,z,z+.015,c='#7d7264',sk='nwe')
        if k in(0,3,5):base([(-1.5,1.5,.55,2.75)]);win(q,-1.5,1.5,.55,2.75,s,k==5,n=3 if k else 4,cur='#e6e2da');bx(q,-1.62,1.62,-.42,0,2.78,2.88,c=s['f'],sk='n');bx(q,-1.62,-1.52,-.40,0,.45,2.78,c=s['f'],sk='n');bx(q,1.52,1.62,-.40,0,.45,2.78,c=s['f'],sk='n');bx(q,-1.62,1.62,-.42,0,.45,.55,c=s['f'],sk='n')
        elif k in(1,4,6):base([(-1.6,1.6,.04,2.75)]);win(q,-1.6,1.6,.04,2.75,s,lit,n=4,cur='#e8e4dc');balcony(q,-1.72,1.72,s,'glass' if k!=4 else 'iron',1.25);bx(q,-1.72,1.72,-1.25,0,3.38,3.46,c=s['f'],sk='n');bx(q,-.2,.2,-.7,-.4,3.35,3.38,c='#ffffff',g=(2.6,2.0,1.2))
        else:
            base([(-1.5,-.9,.3,3.0),(-.3,.3,.3,3.0),(.9,1.5,.3,3.0)]);[win(q,a,a+.6,.3,3.0,s,i==(k==7),n=1,cur=None if i else '#ddd6c8') for i,a in enumerate((-1.5,-.3,.9))];[bx(q,x-.07,x+.07,-.26,0,.1,3.3,c=s['t'],sk='n') for x in(-.6,.6)];ac(q,-.6,.0,-.62) if k==2 else None
        slab(h=.22,o=.14)
    else:
        if k in(1,4):base([]);rowshan(q,-1.25,1.25,.45,2.85,s,lit);slab(s['t'],.045,.12)
        elif k==6:base([(-.55,.55,.04,2.5)]);win(q,-.55,.55,.04,2.5,s,True);surround(q,-.55,.55,.04,2.5,s,hood=False,sill=False);balcony(q,-1.3,1.3,s,'iron',.85);slab(s['t'],.045,.12)
        elif k in(0,3):
            base([(-1.35,-.45,.9,2.55),(.45,1.35,.9,2.55)])
            for a in(-1.35,.45):
                win(q,a,a+.9,.9,2.55,s,k==3 and a>0,shut=False);surround(q,a,a+.9,.9,2.55,s,w=.09,hood=False);P=[(a+.45+.62*math.cos(t*math.pi/10),2.64+.42*math.sin(t*math.pi/10)) for t in range(11)]
                for (xa,za),(xb,zb) in zip(P,P[1:]):q.poly([(xb,-.07,zb),(xa,-.07,za),(a+.45+(xa-a-.45)*.82,-.07,2.64+(za-2.64)*.8),(a+.45+(xb-a-.45)*.82,-.07,2.64+(zb-2.64)*.8)][::-1] if 0 else [(xa,-.07,za),(xb,-.07,zb),(a+.45+(xb-a-.45)*.82,-.07,2.64+(zb-2.64)*.8),(a+.45+(xa-a-.45)*.82,-.07,2.64+(za-2.64)*.8)][::-1],'plas',s['f']);q.poly([(xa,-.07,za),(xa,0,za),(xb,0,zb),(xb,-.07,zb)],'plas',s['f'])
            k==0 and ac(q,0,.2);slab(s['t'],.045,.12)
        else:base([(-.7,.7,.95,2.6)]);win(q,-.7,.7,.95,2.6,s,False,shut=True);surround(q,-.7,.7,.95,2.6,s,hood=False);k==7 and ac(q,1.5,.3);slab(s['t'],.045,.12)
    return q
def ground(k):
    s=S['A'];q=M();H=4.2;st='#b8a68a';c2='#d9ccb4'
    def clad(holes,h=1.3):
        rs=random.Random(k)
        for j in range(4):
            z=j*h/4;x=-2-(j%2)*.3
            while x<2:
                a,b=max(-2,x+.008),min(2,x+.592);x+=.6
                if b-a<.05 or any(a<o[1] and b>o[0] and z<o[3] for o in holes):continue
                q.box(a,b,-.05-rs.random()*.012,0,z+.008,z+h/4-.008,'plas',['#bba98c','#ad9b7e','#c6b699','#b3a184'][rs.randrange(4)],skip='n')
        for a,b in((-2,holes[0][0]-.0),(holes[-1][1],2)) if holes else ((-2,2),):bx(q,a,b,-.09,0,h,h+.07,c=s['f'],sk='n')
    if k==0:
        h=[(-.85,.85,0,2.75)];cell(q,H,h,s['w']);clad(h);bx(q,-.85,.85,.22,.26,0,2.75,c='#4a2d1c',sk='n')
        for sx in(-.82,.02):
            bx(q,sx,sx+.8,.17,.22,.05,2.35,c='#5f3a24',sk='n')
            for z0,z1 in((.2,.95),(1.1,2.2)):bx(q,sx+.12,sx+.68,.15,.17,z0,z1,c='#7a4c30',sk='n');bx(q,sx+.2,sx+.6,.135,.15,z0+.08,z1-.08,c='#5f3a24',sk='n')
        bx(q,-.06,-.03,.09,.15,1.0,1.35,c='#c9a24a');bx(q,.05,.08,.09,.15,1.0,1.35,c='#c9a24a');q.poly([(-.82,.17,2.42),(.82,.17,2.42),(.82,.17,2.72),(-.82,.17,2.72)],'glass','#5a5a48',(1.0,.7,.36))
        for sx,k_ in((-.85,1),(.85,-1)):P=[(sx,0,0),(sx,.22,0),(sx,.22,2.75),(sx,0,2.75)];q.poly(P[::k_],'plas',s['w'])
        surround(q,-.85,.85,0,2.75,s,w=.16,sill=False,hood=False);bx(q,-1.4,1.4,-1.1,0,3.05,3.22,c=s['f'],sk='n');bx(q,-.25,.25,-.65,-.35,3.03,3.05,c='#ffffff',g=(3,2.2,1.2));bx(q,-1.2,1.2,-.7,0,0,.12,c=c2,sk='nb');bx(q,-1.0,1.0,-.35,0,.12,.24,c=c2,sk='nb')
        for x in(-1.35,1.35):q.lathe(x,-.4,[(.16,0),(.22,.34),(.24,.40),(.20,.40),(0,.38)],10,'plas','#a8623f');[q.poly([(x+.05*math.cos(t*.7),-.4+.05*math.sin(t*.7),.38),(x+.28*math.cos(t*.7+.2),-.4+.28*math.sin(t*.7+.2),.6+.12*(t%3)),(x+.28*math.cos(t*.7-.2),-.4+.28*math.sin(t*.7-.2),.66+.12*(t%3))][::f],'plas','#4d7a3a') for t in range(12) for f in(1,-1)]
    elif k==1:
        h=[(-1.45,1.45,0,2.7)];cell(q,H,h,s['w']);clad(h);n=22
        for i in range(n):z=i*2.7/n;q.poly([(-1.45,.17,z),(1.45,.17,z),(1.45,.13,z+.06),(-1.45,.13,z+.06)],'plas','#b9bcbb');q.poly([(-1.45,.13,z+.06),(1.45,.13,z+.06),(1.45,.17,z+2.7/n),(-1.45,.17,z+2.7/n)],'plas','#a2a6a6')
        for sx,k_ in((-1.45,1),(1.45,-1)):P=[(sx,0,0),(sx,.18,0),(sx,.18,2.7),(sx,0,2.7)];q.poly(P[::k_],'plas',s['w'])
        surround(q,-1.45,1.45,0,2.7,s,w=.14,sill=False,hood=True);bx(q,-.18,.18,-.16,0,3.15,3.3,c='#e8e0c8',g=(1.8,1.3,.7))
    elif k==2:
        h=[(-1.4,-.4,1.45,2.75),(.4,1.4,1.45,2.75)];cell(q,H,h,s['w']);clad([])
        for a,b,*_ in h:win(q,a,b,1.45,2.75,s,a>0,bars=6);surround(q,a,b,1.45,2.75,s)
    else:
        cell(q,H,[(-.4,.4,2.1,2.8)],s['w']);win(q,-.4,.4,2.1,2.8,s,False,n=1,cur=None);clad([]);bx(q,.9,1.35,-.16,0,1.3,2.0,c='#8f9496',sk='n');bx(q,1.42,1.8,-.14,0,1.35,1.9,c='#c9c4b6',sk='n');bx(q,1.1,1.13,-.06,0,2.0,4.2,c='#8f9496',sk='n')
        for x in(-1.5,-1.1):q.lathe(x,-.35,[(.18,0),(.24,.36),(.26,.42),(.21,.42),(0,.4)],10,'plas','#8a8378');[q.poly([(x,-.35,.4),(x+.3*math.cos(t*.7+.2),-.35+.3*math.sin(t*.7+.2),.7+.14*(t%3)),(x+.3*math.cos(t*.7-.2),-.35+.3*math.sin(t*.7-.2),.76+.14*(t%3))][::f],'plas','#53803e') for t in range(12) for f in(1,-1)]
    bx(q,-2,2,-.12,0,4.02,4.2,c=s['f'],sk='nwe')
    return q
def atlas(parts,cols,H,name,W=2048):
    """تصوير الوحدات من الأمام: لون مظلل وناظم وتوهج"""
    import cv2
    rows=len(parts)//cols;hh=round(W/(cols*4)*H*rows);q=M()
    for i,p in enumerate(parts):q.add(p,Matrix.Translation(((i%cols)*4+2,0,(i//cols)*H)))
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete();sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.samples=64;sc.render.film_transparent=False;sc.view_settings.view_transform='Raw'
    if not sc.world:sc.world=bpy.data.worlds.new('w')
    sc.world.use_nodes=True;bg=sc.world.node_tree.nodes['Background'];out={}
    me=bpy.data.meshes.new('a');V=[];F=[]
    for P,*_ in q.F:b=len(V);V+=P;F.append(list(range(b,b+len(P))))
    me.from_pydata(V,[],F);o=bpy.data.objects.new('a',me);sc.collection.objects.link(o)
    ca=me.color_attributes.new('col','FLOAT_COLOR','CORNER');ga=me.color_attributes.new('g','FLOAT_COLOR','CORNER');A=[];G=[]
    for P,mt,c,g,u in q.F:A+=[(*c,1)]*len(P);G+=[(*x,1) for x in g]
    ca.data.foreach_set('color',np.array(A,'f4').ravel());ga.data.foreach_set('color',np.array(G,'f4').ravel())
    cam=bpy.data.cameras.new('c');cam.type='ORTHO';cam.ortho_scale=max(cols*4,H*rows);co=bpy.data.objects.new('c',cam);co.location=(cols*2,-20,H*rows/2);co.rotation_euler=(math.pi/2,0,0);sc.collection.objects.link(co);sc.camera=co;sc.render.resolution_x=W;sc.render.resolution_y=hh
    m=bpy.data.materials.new('m');m.use_nodes=True;me.materials.append(m);nt=m.node_tree;n=nt.nodes;L=nt.links
    for mode in('c','n','e'):
        n.clear();ou=n.new('ShaderNodeOutputMaterial')
        if mode=='c':
            a=n.new('ShaderNodeAttribute');a.attribute_name='col';d=n.new('ShaderNodeBsdfDiffuse');L.new(a.outputs['Color'],d.inputs[0]);L.new(d.outputs[0],ou.inputs[0]);bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=1.05
        elif mode=='n':
            g=n.new('ShaderNodeNewGeometry');vm=n.new('ShaderNodeVectorMath');vm.operation='MULTIPLY_ADD';vm.inputs[1].default_value=(.5,-.5,.5);vm.inputs[2].default_value=(.5,.5,.5);e=n.new('ShaderNodeEmission');L.new(g.outputs['Normal'],vm.inputs[0]);L.new(vm.outputs[0],e.inputs[0]);L.new(e.outputs[0],ou.inputs[0]);bg.inputs[1].default_value=0
        else:a=n.new('ShaderNodeAttribute');a.attribute_name='g';e=n.new('ShaderNodeEmission');L.new(a.outputs['Color'],e.inputs[0]);L.new(e.outputs[0],ou.inputs[0])
        f=f'/tmp/at_{name}_{mode}.exr';sc.render.image_settings.file_format='OPEN_EXR';sc.render.image_settings.color_depth='32';sc.render.filepath=f;sc.cycles.samples=40 if mode=='c' else 6;bpy.ops.render.render(write_still=True)
        im=bpy.data.images.load(f,check_existing=False);w,h=im.size;px=np.empty(w*h*4,'f4');im.pixels.foreach_get(px);px=px.reshape(h,w,4)[::-1,:,:3];bpy.data.images.remove(im);out[mode]=px
    T='/home/claude/work/b5/t/';srgb=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.clip(x,1e-6,None)**(1/2.4)-.055)
    c=out['c'];rng=np.random.default_rng(1)
    # خشونة طلاء وأثر مطر خفيف
    k=cv2.GaussianBlur(rng.standard_normal((hh//2,W//2)).astype('f4'),(0,0),1.2);k2=cv2.GaussianBlur(rng.standard_normal((hh//4,W//4)).astype('f4'),(0,0),14);st=cv2.GaussianBlur(rng.standard_normal((hh//4,W//4)).astype('f4'),(0,0),sigmaX=1.6,sigmaY=38)
    f=lambda a:cv2.resize(a/a.std(),(W,hh))[...,None];c=c*(1+.022*f(k)+.035*f(k2)+.03*f(st))
    cv2.imwrite(T+name+'.jpg',np.clip(srgb(np.clip(c,0,1))[...,::-1]*255,0,255).astype('u1'),[1,90])
    nn=out['n'];cv2.imwrite(T+name+'_n.jpg',cv2.resize(np.clip(np.dstack([nn[...,1],nn[...,2],nn[...,0]])*255,0,255).astype('u1'),(W//2,hh//2),interpolation=cv2.INTER_AREA),[1,90])
    e=np.clip(out['e']/1.3,0,1);cv2.imwrite(T+name+'_e.jpg',cv2.resize(np.clip(srgb(e)[...,::-1]*255,0,255).astype('u1'),(W//2,hh//2),interpolation=cv2.INTER_AREA),[1,86]);print(name,W,hh)
def two(m):
    """خامتان فقط: جسم وزجاج"""
    return m
