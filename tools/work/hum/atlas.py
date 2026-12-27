from char import *
S=1024
def cloth_noise(w,h,base,amp,seed=1):
    r=np.random.default_rng(seed);n=r.normal(0,1,(h,w));im=np.array(base,float)[None,None]*np.ones((h,w,3));wv=(np.sin(np.arange(w)*np.pi/1.5)[None]+np.sin(np.arange(h)*np.pi/1.5)[:,None])*.5
    lo=np.array(Image.fromarray((r.random((12,12))*255).astype('u1')).resize((w,h),Image.BICUBIC),float)/255-.5
    return np.clip(im*(1+(n*.35+wv*.4+lo*2)[:,:,None]*amp),0,255).astype('u1')
def shemagh(w,h,col=(158,26,32)):
    """نقشة الشماغ: معيّنات متصلة بخيوط، مرسومة بثلاثة أضعاف الدقة"""
    s=3;W_,H_=w*s,h*s;y,x=np.mgrid[0:H_,0:W_].astype(np.float32);p=45. if w>700 else 33.;u=(x%p)/p;v=(y%p)/p;du,dv=abs(u-.5),abs(v-.5)
    m=((du+dv)<.41)&~((du+dv)<.07);m|=(abs(u-v)<.07)|(abs(u+v-1)<.07);m|=(du>.43)&(dv<.10)|(dv>.43)&(du<.10)
    th=((x//s+y//s)%2==0);m=m.astype(np.float32)*np.where(th,1,.85);bd=np.minimum(np.minimum(x,W_-1-x),H_-1-y)/s;m=np.where((bd<16)&(bd>12),1,m);m=np.where((bd<8)&(bd>3),1,m);m=np.where(bd<2,.15,m)
    m=m.reshape(h,s,w,s).mean((1,3));a=cloth_noise(w,h,(236,231,224),.03,3).astype(float);r=np.random.default_rng(4).normal(1,.06,(h,w,1));return np.clip(a*(1-m[...,None])+np.array(col)*m[...,None]*r,0,255).astype('u1')
def shemagh_tri(w,h,col=(168,24,34)):
    """نقشة الشماغ على مثلث: حواف بيضاء وأشرطة حمراء على الضلعين، وتموجات ثم مربعات في الوسط"""
    s=2;W_,H_=w*s,h*s;L=.93;y,x=np.mgrid[0:H_,0:W_].astype(np.float32);u=(x/W_*2-1)*L;v=y/H_*L;a=(L-u-v)*.7071;b=(L+u-v)*.7071   # بُعد كل نقطة عن ضلعي المثلث
    rn=np.random.default_rng(6);jit=np.asarray(Image.fromarray((rn.random((H_//6,W_//6))*255).astype('u1')).resize((W_,H_),Image.BILINEAR),np.float32)/255-.5;d=np.minimum(a,b);o=np.where(a<b,b,a);jj=jit*.0022
    c=.0148;p=(a+jj)/c;q=(b+jj)/c;fp_,fq=p%1,q%1;ck=(np.floor(p)+np.floor(q))%2
    m=((abs(fp_-.5)<.41)&(abs(fq-.5)<.41)&(ck==0))|((abs(fp_-fq)<.17)&(ck==1))          # مربعات موصولة بخيوط مائلة
    c2=.0125;zz=((d+jj*.6)/c2+abs(((o/.021)%1)-.5)*1.5)%1;m2=(zz<.52)&(((o/.0042)%1)>.10)   # تموجات
    m=np.where(d<.20,m2,m).astype(np.float32);m=np.where(d<.118,0,m)
    for lo,hi in((.062,.066),(.070,.0725),(.077,.098),(.1025,.105),(.109,.1115)):m=np.where((d>lo)&(d<hi),.82,m)
    m=np.where((d<.034)&(d>.032)&(((o/.0045)%1)<.45),.0,m);hem=((d<.034)&(d>.0318)&(((o/.0045)%1)<.45))
    th=1-.10*((x//s+y//s)%2)
    if col is None:m=np.where((d>.030)&(d<.034),.10,0).astype(np.float32);col=(180,174,164)
    m=(m*th).reshape(h,s,w,s).mean((1,3));base=cloth_noise(w,h,(240,232,219),.022,3).astype(float);hm=hem.astype(np.float32).reshape(h,s,w,s).mean((1,3));base*=(1-.35*hm)[...,None];r=rn.normal(1,.05,(h,w,1));return np.clip(base*(1-m[...,None])+np.array(col)*m[...,None]*r,0,255).astype('u1')
def beard(img,V,J,spec):
    """لحية وشارب مرسومان على خامة الوجه"""
    d=spec.get('beard',0)
    if not d:return img
    h=V[:13380];mo=J['oris05____tail'];mu=(J['oris05____tail']+J['oris01____tail'])/2;ye=J['eye.L____head'][1];L=img.size[0]
    x,y,z=h[:,0],h[:,1],h[:,2];my=mu[1];jaw=J['jaw____head'];w=np.zeros(len(h))
    w=np.clip((my+.27-y)/.16,0,1)*np.clip((z-(jaw[2]-.25))/.3,0,1)*np.clip((y-(my-1.35))/.25,0,1)*(wHead[:13380]+wNeck[:13380]>.8)
    side=np.clip((abs(x)-.46)/.12,0,1)*np.clip((ye-.15-y)/.2,0,1)*np.clip((z-(jaw[2]-.2))/.2,0,1)*np.clip((jaw[2]+.95-z)/.25,0,1);w=np.maximum(w,side)
    lip=np.exp(-((x/.30)**4))*np.exp(-(((y-my)/.135)**4))*(z>mu[2]-.5);w=w*(1-lip);
    m=Image.new('L',(L,L),0);dr=ImageDraw.Draw(m);uv=B['uvs'].reshape(-1,2);fu=B['faceUVs'].reshape(-1,4)
    for f,u in zip(FV,fu):
        a=w[f].mean()
        if a>.02 and wHead[f].mean()>.3:dr.polygon([(uv[k,0]*L,(1-uv[k,1])*L) for k in u],fill=int(255*min(1,a)))
    m=np.array(m.filter(ImageFilter.GaussianBlur(L/260)),float)/255;r=np.random.default_rng(2);st=np.array(Image.fromarray((r.random((L//2,L//2))*255).astype('u1')).resize((L,L),Image.BILINEAR),float)/255
    k=np.clip(m*1.25-st*.45*(1.2-m),0,1)*d;a=np.array(img,float);return Image.fromarray(np.clip(a*(1-k[...,None])+np.array(spec.get('hair',(26,20,17)))*k[...,None]*(.7+.6*st[...,None]),0,255).astype('u1'))
def niqab(img,V,J):
    h=V[:13380];L=img.size[0];ye=J['eye.L____head'][1];w=((h[:,1]<ye-.17)&(wHead[:13380]>.3)).astype(float);m=Image.new('L',(L,L),0);dr=ImageDraw.Draw(m);uv=B['uvs'].reshape(-1,2);fu=B['faceUVs'].reshape(-1,4)
    for f,u in zip(FV,fu):
        if w[f].mean()>.6:dr.polygon([(uv[k,0]*L,(1-uv[k,1])*L) for k in u],fill=255)
    im=img.copy();im.paste((34,34,38),mask=m.filter(ImageFilter.GaussianBlur(2)));return im
def build(spec,V,J,S=1024):
    """أطلس واحد لكل شخصية: الجلد أعلى اليسار، والأقمشة يمينًا"""
    k=S/1024;im=Image.new('RGB',(S,S),(128,128,128));q=lambda *a:tuple(int(round(v*k)) for v in a);R={}
    sk=Image.open(T+spec['skin']+'.jpg').convert('RGB');
    if spec.get('scan'):
        import face;b0=np.asarray(sk,float);flat=b0.reshape(-1,3).mean(0);sk_,BU=face.paint(b0,spec.get('Vp',spec['V0']),spec.get('Jp',spec['J0']),B,FV,wHead,spec.get('fcol',(196,150,122)),1. if spec.get('elder') else .45);sk=Image.fromarray(sk_.astype('u1'));spec['bump']=BU
    sk=niqab(sk,V,J) if spec.get('niqab') else beard(sk,V,J,spec);L=sk.size[0];sk=sk.crop((int(SPX[0]*L),int(SPX[1]*L),int(SPX[2]*L),int(SPX[3]*L)));t=np.array(sk,float)*np.array(spec.get('tone',(1,1,1)));g=t.mean(2,keepdims=True);t=g+(t-g)*spec.get('sat',.92)
    if spec.get('elder'):
        for s_,g_ in((22,.15),(5,.35)):
            bl=np.asarray(Image.fromarray(np.clip(t,0,255).astype('u1')).filter(ImageFilter.GaussianBlur(s_)),float);t=t+(t-bl)*g_
    sk=Image.fromarray(np.clip(t,0,255).astype('u1'));im.paste(sk.resize(q(480,800),Image.LANCZOS),(0,0));R['skin']=(0,0,480,800,SPX)
    ey_=np.asarray(Image.open(T+'eyes_'+spec.get('eye','brown')+'.png').convert('RGB').resize(q(208,208),Image.LANCZOS),float);eg=ey_.mean(2,keepdims=True);es=np.clip((ey_.max(2,keepdims=True)-ey_.min(2,keepdims=True))/60-.4,0,1);ey_=(ey_*(1-es)+(eg*[1.15,.85,.62]*1.05+[10,6,3])*es)*[.90,.87,.83];im.paste(Image.fromarray(np.clip(ey_,0,255).astype('u1')),q(0,808));R['eyes']=(0,808,208,208,None)
    c=spec.get('cloth',(236,233,226))
    def shade(a):return Image.fromarray(a)
    if spec['robe']:
        w,h=q(512,400);a=cloth_noise(w,h,c,.025).astype(float);yy,xx=np.mgrid[0:h,0:w];
        if spec['sex']=='male':
            cx=.25*w;a*=1-.16*np.exp(-((xx-cx-6*k)/(1.6*k))**2)[...,None]-.10*np.exp(-((xx-cx+7*k)/(1.4*k))**2)[...,None]
            for b in range(7):
                by=h*(.09+b*.055);m=((xx-cx)**2+(yy-by)**2)<(2.4*k)**2;a[m]*=.68
        if 0:
            X=lambda x_:(.25+x_/4/2.6)*w;Y=lambda y_:(1-(y_+1)/7.2)*h;t_=Image.new('L',(w,h),0);d_=ImageDraw.Draw(t_);z=[(X(.36),Y(4.72)),(X(1.12),Y(4.76)),(X(1.12),Y(4.0)),(X(1.04),Y(3.9)),(X(.46),Y(3.86)),(X(.36),Y(3.96))];d_.line(z+[z[0]],fill=150,width=max(1,int(1.3*k)));d_.line([(X(.36),Y(4.50)),(X(1.12),Y(4.54))],fill=70,width=max(1,int(1.0*k)));a*=1-.42*np.asarray(t_.filter(ImageFilter.GaussianBlur(.5*k)),float)[...,None]/255
            sh_=Image.new('L',(w,h),0);ImageDraw.Draw(sh_).polygon([(p_[0]+2.5*k,p_[1]+3*k) for p_ in z],fill=255);ImageDraw.Draw(sh_).polygon(z,fill=0);a*=1-.13*np.asarray(sh_.filter(ImageFilter.GaussianBlur(1.6*k)),float)[...,None]/255
        im.paste(shade(np.clip(a,0,255).astype('u1')),q(496,0));R['cloth']=(496,0,512,400,None)
        a=cloth_noise(*q(512,300),c,.025,7).astype(float);h,w=a.shape[:2];yy,xx=np.mgrid[0:h,0:w]/np.array([h,w]).reshape(2,1,1);a*=(1-.13*np.clip((yy-.80)/.2,0,1)**2)[...,None];a[(abs(yy-.965)<.0022)]*=.86;a[np.minimum(abs(xx-.25),abs(xx-.75))<.0016]*=.87
        im.paste(shade(np.clip(a,0,255).astype('u1')),q(496,404));R['cloth2']=(496,404,512,300,None)
    if spec.get('drape'):
        w,h=q(512,310);d=spec.get('dcol','red');a=shemagh_tri(w,h,None if d=='white' else (168,24,34)) if spec.get('drape')=='tri' else shemagh(w,h) if d=='red' else shemagh(w,h,(30,30,34)) if d=='black' else cloth_noise(w,h,(243,241,236) if d=='white' else c if d=='same' else d,.022,9)
        im.paste(Image.fromarray(a),q(496,710));R['drape']=(496,710,512,310,None)
    for i,p in enumerate(spec.get('prox',[])):
        x,y,w=p['at'];t=Image.open(T+p['tex']);
        if p.get('mask'):
            al=t.convert('RGBA');p['_a']=1;bg=Image.new('RGB',al.size,p.get('bg',(56,43,34)));bg.paste(al,mask=al.split()[3]);t=bg
        t=t.convert('RGB')
        if p.get('tint'):t=Image.fromarray(np.clip(np.array(t,float)*np.array(p['tint']),0,255).astype('u1'))
        im.paste(t.resize(q(w,w),Image.LANCZOS),q(x,y));R[p['part']]=(x,y,w,w,None)
    im.paste((22,20,19),(*q(216,812),*q(300,896)));R['dark']=(220,816,76,76,None);im.paste((74,48,32),(*q(304,812),*q(388,896)));R['sandal']=(308,816,76,76,None)
    if spec.get('saudi'):
        cc=np.array(c,float);w_,h_=q(118,76);z=cloth_noise(w_,h_,c,.02,5).astype(float);yy,xx=np.mgrid[0:h_,0:w_]/np.array([h_,w_]).reshape(2,1,1)
        for a_ in(.10,.90):z*=1-.16*np.exp(-((yy-a_)*h_/(.8*k))**2)[...,None]
        z*=1-.22*np.exp(-((xx-.02)*w_/(1.0*k))**2)[...,None];bt=((xx-.07)*w_)**2+((yy-.5)*h_)**2;z=np.where((bt<(3.4*k)**2)[...,None],z*.80,z);z=np.where((bt<(2.6*k)**2)[...,None],np.array([232,226,214])*.97,z);im.paste(Image.fromarray(np.clip(z,0,255).astype('u1')),q(214,926));R['cuff']=(214,926,118,76,None)
    if spec.get('sandal'):
        w_,h_=q(118,20);z=cloth_noise(w_,h_,(62,38,24),.10,8).astype(float);z[:,w_//2:]=cloth_noise(w_-w_//2,h_,(150,108,70),.08,9);im.paste(Image.fromarray(np.clip(z,0,255).astype('u1')),q(214,904));R['leather']=(214,904,118,20,None)
        w_,h_=q(118,20);z=cloth_noise(w_,h_,(70,42,26),.10,10).astype(float);yy=np.mgrid[0:h_,0:w_][0]/h_
        for a_ in(.16,.84):z*=1+.55*(np.exp(-((yy-a_)*h_/(.55*k))**2)*((np.arange(w_)[None]//max(1,int(1.2*k)))%2))[...,None]
        im.paste(Image.fromarray(np.clip(z,0,255).astype('u1')),q(214,1003));R['strap']=(214,1003,118,20,None)
    if spec.get('saudi') and not spec.get('elder'):MINI=1
    if spec.get('elder') or spec.get('saudi'):
        g=np.linspace(.70,1.06,64)[:,None];tn=np.linspace(.70,1.10,64)[None];z=np.clip((g*tn)[...,None]*np.array([250,246,238]),0,255).astype('u1');im.paste(Image.fromarray(z).resize(q(76,76)),q(308,816));R['strand']=(308,816,76,76,None)
        cc=np.array(c,float)
        def pan(w_,h_,line,but=0):
            t_=Image.new('L',(w_*4,h_*4),0);d_=ImageDraw.Draw(t_);b_=int(line*4);d_.rectangle([b_,b_,w_*4-b_,h_*4-b_],outline=120,width=5)
            if not but:d_.line([(b_,h_*4*.24),(w_*4-b_,h_*4*.24)],fill=100,width=5)
            for z in range(0):
                yy=h_*4*(.06+z*.125);x_=w_*2;rr=w_*4*.17;d_.ellipse([x_-rr-4,yy-rr*1.0-2,x_+rr+6,yy+rr*1.0+8],fill=130);d_.ellipse([x_-rr,yy-rr,x_+rr,yy+rr],fill=18);[d_.ellipse([x_+a*rr*.3-4,yy+e*rr*.3-4,x_+a*rr*.3+4,yy+e*rr*.3+4],fill=190) for a in(-1,1) for e in(-1,1)]
            m_=np.asarray(t_.resize((w_,h_),Image.LANCZOS),float)[...,None]/255;return Image.fromarray(np.clip(cloth_noise(w_,h_,c,.02,5)*(1-.5*m_),0,255).astype('u1'))
        im.paste(pan(*q(70,70),4*k),q(338,906));R['pocket']=(338,906,70,70,None);im.paste(pan(*q(24,112),1.2*k,8),q(412,906));R['placket']=(412,906,24,112,None)
        im.paste((222,212,194),(*q(440,904),*q(462,928)));R['btn']=(442,906,18,20,None);im.paste((176,140,62),(*q(464,904),*q(490,980)));R['gold']=(468,908,18,68,None)
    return im,R
def touv(uv,rc,S0=1024,mh=False):
    x,y,w,h,c=rc;u=uv.copy()
    if mh:u[:,1]=1-u[:,1]
    if c:u=(u-np.array(c[:2]))/np.array([c[2]-c[0],c[3]-c[1]])
    u=np.clip(u,.002,.998);return np.stack([(x+u[:,0]*w)/S0,(y+u[:,1]*h)/S0],1)
