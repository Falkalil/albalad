from core import *
# مركز الكورنيش التجاري من الصورة: قاعدة بمواقف، وثلاث كتل بأشرطة نوافذ رأسية، ومبنيان أسودان على السطح
def corniche():
    m=M();L,D=119.1,83.0;pan='#d9d2c8';pan2='#c9c1b6';dk='#17181b';bz='#2a2320';PU=(.30,.16,2.4)
    seg=[(0,40.2),(41.4,79),(80.2,L)]
    def face(L,seg,front,T):  # الواجهة على y=0 والخارج نحو -y
        q=M();Z0,Z1=17.6,41.6;fh=(Z1-Z0-2.2)/7
        for a,c in seg:
            n=max(3,round((c-a)/3.72));pw=(c-a)/n;sw=1.12
            for i in range(n+1):
                x0=a+i*pw-(pw-sw)/2 if i else a;x1=a+i*pw+(pw-sw)/2 if i<n else c;x1=min(x1,c);x0=max(x0,a)
                # لوح حجري كامل الارتفاع مع غسيل ضوء بنفسجي أعلاه وأسفله
                for z0,z1,g0,g1 in((Z0,Z0+3.6,1,.0),(Z0+3.6,Z1-5.2,0,0),(Z1-5.2,Z1,0,.85)):
                    g=lambda k:tuple(v*k for v in PU)
                    q.poly([(x0,0,z0),(x1,0,z0),(x1,0,z1),(x0,0,z1)],'conc',pan,[g(g0),g(g0),g(g1),g(g1)])
                q.poly([(x0,.9,Z0),(x0,0,Z0),(x0,0,Z1),(x0,.9,Z1)],'conc',pan2);q.poly([(x1,0,Z0),(x1,.9,Z0),(x1,.9,Z1),(x1,0,Z1)],'conc',pan2)
                q.poly([(x0,0,Z1),(x1,0,Z1),(x1,1.6,Z1),(x0,1.6,Z1)],'conc',pan)
                for k in range(1,7):q.box(x0,x1,-.012,0,Z0+k*3.42,Z0+k*3.42+.05,'conc','#8f887e',skip='nwe')
                if (x1-x0)>2:
                    for u in(1/3,2/3):q.box(x0+(x1-x0)*u-.02,x0+(x1-x0)*u+.02,-.012,0,Z0,Z1,'conc','#a39b90',skip='ntb')
            for i in range(n):
                x0=a+(i+.5)*pw-sw/2;x1=x0+sw
                for f in range(7):
                    z=Z0+1.1+f*fh;lit=((i*7+f*13+int(a))%11)<2
                    q.poly([(x0,.75,z),(x1,.75,z),(x1,.75,z+fh-1.0),(x0,.75,z+fh-1.0)],'glass','#3a444b',(.9,.62,.32) if lit else (.03,.03,.035))
                    q.box(x0,x1,.55,.9,z-1.0,z,'conc','#4b4640',skip='nwe');q.box(x0+sw/2-.03,x0+sw/2+.03,.68,.75,z,z+fh-1,'metal',dk,skip='ntb')
                q.box(x0,x1,.55,.9,Z1-2.15,Z1,'conc','#4b4640',skip='nwe')
            q.box(a,c,.0,2,Z0-.5,Z0,'conc',pan2,skip='nt')
        for (a,c),(e,f) in zip(seg,seg[1:]):q.box(c,e,3.2,3.4,Z0-.5,Z1-.8,'glass','#101215',skip='nwe');q.poly([(c,0,Z0),(c,3.2,Z0),(c,3.2,Z1),(c,0,Z1)],'conc',pan2);q.poly([(e,3.2,Z0),(e,0,Z0),(e,0,Z1),(e,3.2,Z1)],'conc',pan2)
        # القاعدة
        por=[(35.6,42.8),(76.6,83.6)] if front else []
        bays=[];x=0
        for p0,p1 in por:bays.append((x,p0));x=p1
        bays.append((x,L))
        for a,c in bays:
            n=max(2,round((c-a)/1.35));w=(c-a)/n
            for z0,z1,pr in((14.9,17.1,-.6),(11.6,13.7,-.6),(9.2,10.5,-.9)):   # درابزين المواقف المسنّن
                for i in range(n):q.box(a+i*w+.05,a+(i+1)*w-.05,pr,pr+.32,z0+(.16 if i%2 else 0),z1,'conc',pan,skip='')
                q.box(a,c,pr+.32,pr+.6,z0+.2,z1-.25,'conc','#8f887e',skip='')
            for z in(13.7,10.5):q.poly([(a,3.6,z-1.2),(c,3.6,z-1.2),(c,3.6,z+1.5),(a,3.6,z+1.5)],'plas','#5d5a55',(.32,.30,.24));q.poly([(a,-.4,z-1.6),(c,-.4,z-1.6),(c,3.6,z-1.6),(a,3.6,z-1.6)][::1],'plas','#6b6761');q.poly([(a,3.6,z+1.45),(c,3.6,z+1.45),(c,-.4,z+1.45),(a,-.4,z+1.45)],'plas','#57534d')
            np_=max(2,round((c-a)/7.4))
            for i in range(np_+1):x_=a+(c-a)*i/np_;q.box(max(a,x_-.35),min(c,x_+.35),.6,1.3,9,17,'conc','#8a847b')
            # الشريط الأسود فوق المحلات بأضلاعه وإضاءته البرتقالية
            q.box(a-.5 if a>1 else a,c,-2.2,.0,8.7,9.2,'metal',bz);q.box(a,c,-2.0,0,4.0,4.25,'metal',bz)
            nn=round((c-a)/.62)
            for i in range(nn+1):x_=a+(c-a)*i/nn;q.box(x_-.05,x_+.05,-2.0,-1.7,4.25,8.7,'metal','#1d1816',skip='tb')
            q.poly([(a,-1.2,4.25),(c,-1.2,4.25),(c,-1.2,8.7),(a,-1.2,8.7)],'glass','#1a1512',(.42,.17,.05))
            for e in(a,c):q.box(e-.06,e+.06,-2,0,4.0,9.2,'metal',bz)
            for i in range(np_):
                x_=a+(c-a)*(i+.5)/np_
                if i%2==0:q.box(x_-.5,x_+.5,-2.06,-1.98,6.9,7.7,'emis','#ffb070',(3.2,1.25,.32))
            # المحلات
            SH=[('#f6f0e4',(2.4,2.1,1.6)),('#fff2d8',(2.6,1.9,.95)),('#e8f4ff',(1.7,2.1,2.5)),('#ffe9c0',(2.5,1.7,.7)),('#ffffff',(2.2,2.2,2.1))]
            ns=max(2,round((c-a)/5.8));w=(c-a)/ns
            for i in range(ns):
                x0,x1=a+i*w,a+(i+1)*w;h,g=SH[(i*3+int(a))%5];q.box(x0-.25,x0+.25,-.5,.7,0,4,'conc',pan)
                q.poly([(x0+.25,3.4,0),(x1-.25,3.4,0),(x1-.25,3.4,3.1),(x0+.25,3.4,3.1)],'plas',h,tuple(v*.75 for v in g));q.poly([(x0+.25,.2,.02),(x1-.25,.2,.02),(x1-.25,3.4,.02),(x0+.25,3.4,.02)],'plas','#b9b2a6',tuple(v*.35 for v in g));q.poly([(x0+.25,3.4,3.1),(x1-.25,3.4,3.1),(x1-.25,.2,3.1),(x0+.25,.2,3.1)],'plas','#f4f1ea',tuple(v*.8 for v in g))
                q.poly([(x0+.25,3.4,0),(x0+.25,.2,0),(x0+.25,.2,3.1),(x0+.25,3.4,3.1)][::-1],'plas','#d8d2c6',tuple(v*.4 for v in g));q.poly([(x1-.25,.2,0),(x1-.25,3.4,0),(x1-.25,3.4,3.1),(x1-.25,.2,3.1)][::-1],'plas','#d8d2c6',tuple(v*.4 for v in g))
                q.box(x0+.25,x1-.25,-.55,.2,3.1,4,'emis',['#e9ecef','#d98a2b','#cfd6da','#c9b26a','#e6e6e6'][(i*2+int(a))%5],tuple(v*.62 for v in g))
                for u in(.34,.66):xx=x0+(x1-x0)*u;q.box(xx-.04,xx+.04,.16,.24,0,3.1,'metal','#3a3a3c',skip='tb')
                for s in range(3):q.box(x0+.8,x1-.8,2.7,3.3,.55+s*.8,.62+s*.8,'wood','#8a6a4a',tuple(v*.2 for v in g))
        for p0,p1 in por:   # البوابتان الحجريتان
            q.box(p0,p1,-1.4,1.5,4.2,16.4,'conc',pan,skip='n');mid=(p0+p1)/2
            for u in(p0+.9,p1-.9):q.box(u-.9,u+.9,-1.4,1.5,0,4.2,'conc',pan)
            q.box(mid-.45,mid+.45,-1.46,-1.38,6.2,13.8,'glass','#0d0e10',(.05,.05,.06));q.box(p0+1.8,p1-1.8,1.0,1.2,0,4.2,'glass','#2b3338',(1.1,.95,.65))
            q.box(p0,p1,-1.5,-1.38,14.6,14.95,'emis','#ffe3a0',(3.2,2.3,1.0))
            for z in(5.6,8.2,10.8,13.4):q.box(p0,p1,-1.42,-1.4,z,z+.05,'conc','#8f887e',skip='nwe')
        m.add(q,T)
    R=lambda a,x,y:Matrix.Translation((x,y,0))@Matrix.Rotation(a,4,'Z')
    face(L,seg,True,R(0,0,0));face(L,seg,False,R(math.pi,L,D))
    sd=[(0,40.9),(42.1,D)];face(D,sd,False,R(math.pi/2,L,0));face(D,sd,False,R(-math.pi/2,0,D))
    m.poly([(1,1,41),(L-1,1,41),(L-1,D-1,41),(1,D-1,41)],'plas','#8d877d')
    for a,c in((24.6,55.6),(62.6,93.6)):   # مبنيا السطح الأسودان
        m.box(a,c,3,30,41,47.6,'metal','#1a1b1e',skip='b');n=round((c-a)/.8)
        for i in range(n+1):x=a+(c-a)*i/n;m.box(x-.06,x+.06,2.7,3,41,47.9,'metal','#0f1012',skip='b')
        for j in range(33):y=3+27*j/32;m.box(a-.3,a,y-.05,y+.05,41,47.9,'metal','#0f1012',skip='b');m.box(c,c+.3,y-.05,y+.05,41,47.9,'metal','#0f1012',skip='b')
        m.box(a-.3,c+.3,2.65,3.1,47.6,48,'metal','#0f1012')
    for x,y,h in((57,20,2.2),(59,24,3),(30,45,2.5),(80,50,3)):m.box(x-1.5,x+1.5,y-1.5,y+1.5,41,41+h,'conc','#a39b90')
    return m
