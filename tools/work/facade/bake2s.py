import bpy,math,random,sys,numpy as np,os
from mathutils import Vector
OUT='/tmp/sep/';PH='/home/claude/work/tx/ph/'
# خامات مصوّرة: الملف، المقاس بالمتر، تدوير، قوة البروز (م)، شدة لون الأصل
PHOTO=dict(lime=('stone_wall_02',2.3,0,.03,.0),coral=('medieval_blocks_05',2.6,0,.05,.35),plaster=('white_rough_plaster',4.2,0,.012,.55),white=('white_plaster_02',2.2,0,.006,.3),grey=('plastered_wall_03',3.2,0,.006,.35),beige=('beige_wall_002',2.2,0,.008,.3),conc=('white_plaster_02',3.,0,.008,.3),post=('beige_wall_002',2.6,0,.008,.3),
 band=('dark_wood',1.1,0,.006,.0),w1=('dark_wood',.9,1,.005,.0),w2=('dark_wood',.8,1,.005,.0),w4=('dark_wood',1.0,1,.005,.0),w3=('green_rough_planks',1.0,1,.006,.5),w5=('blue_painted_planks',1.0,1,.006,.5),pink=('granite_tile_04',9.,0,.0,.1))
class G:
    """مجمّع مكعبات مشطوفة بألوان وخامات"""
    def __init__(s):s.v=[];s.f=[];s.m=[];s.c=[]
    def box(s,x0,x1,z0,z1,y0,y1,mat,col=1.,bev=.0):
        # y السالب باتجاه الناظر
        b=len(s.v);e=min(bev,(x1-x0)/2.2,(z1-z0)/2.2)
        s.v+=[(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1),(x0,y0+e,z0),(x1,y0+e,z0),(x1,y0+e,z1),(x0,y0+e,z1),(x0+e,y0,z0+e),(x1-e,y0,z0+e),(x1-e,y0,z1-e),(x0+e,y0,z1-e)]
        q=[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,9,8),(5,6,10,9),(6,7,11,10),(7,4,8,11),(8,9,10,11)]
        s.f+=[tuple(b+i for i in k) for k in q];s.m+=[mat]*9;s.c+=[col]*9
    def poly(s,pts,y0,y1,mat,col=1.):
        b=len(s.v);n=len(pts);s.v+=[(x,y0,z) for x,z in pts]+[(x,y1,z) for x,z in pts];s.f.append(tuple(range(b,b+n)));s.m.append(mat);s.c.append(col)
        for i in range(n):j=(i+1)%n;s.f.append((b+j,b+i,b+n+i,b+n+j));s.m.append(mat);s.c.append(col)
    def disc(s,x,z,r,y0,y1,mat,col=1.,n=14):s.poly([(x+r*math.cos(-2*math.pi*i/n),z+r*math.sin(-2*math.pi*i/n)) for i in range(n)],y0,y1,mat,col)
MATS={}
def mat(name,base,var=.12,rough=.8,kind='stone',col2=None,emit=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;N=n.nodes;L=n.links;b=N['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Specular IOR Level'].default_value=.15 if kind!='glass' else .6
    tc=N.new('ShaderNodeNewGeometry');mp=N.new('ShaderNodeMapping');L.new(tc.outputs['Position'],mp.inputs[0]);at=N.new('ShaderNodeAttribute');at.attribute_name='tone'
    def noise(sc,scale,det=6,ro=.6):
        q=N.new('ShaderNodeMapping');q.inputs['Scale'].default_value=sc;L.new(tc.outputs['Position'],q.inputs[0]);t=N.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=det;t.inputs['Roughness'].default_value=ro;L.new(q.outputs[0],t.inputs[0]);return t.outputs[0]
    def ramp(o,a,b_,c0,c1):
        r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=a;r.color_ramp.elements[1].position=b_;r.color_ramp.elements[0].color=(*c0,1);r.color_ramp.elements[1].color=(*c1,1);L.new(o,r.inputs[0]);return r.outputs[0]
    def mix(f,a,b_,t='MIX'):
        x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=t;
        if isinstance(f,float):x.inputs[0].default_value=f
        else:L.new(f,x.inputs[0])
        for s,i in((a,6),(b_,7)):
            if isinstance(s,tuple):x.inputs[i].default_value=(*s,1)
            else:L.new(s,x.inputs[i])
        return x.outputs[2]
    lin=lambda c:tuple((v/255)**2.2 for v in c);A=lin(base);d=tuple(v*(1-var*2.2) for v in A);l=tuple(min(1,v*(1+var)) for v in A)
    if kind=='wood':
        c=ramp(noise((1,1,.07) if emit!=-1 else (.07,1,1),34,8,.7),.32,.68,d,l);c=mix(ramp(noise((1,1,.5),2.2),.35,.75,(0,0,0),(.42,.42,.42)),c,tuple(v*.45+.10 for v in A))
    elif kind=='flat':c=ramp(noise((1,1,1),6),.3,.7,d,l)
    else:
        c=ramp(noise((1,1,1),3.2,9,.68),.3,.72,d,l);c=mix(ramp(noise((1,1,1),42,4,.7),.40,.75,(0,0,0),(.5,.5,.5)),c,tuple(v*.62 for v in A))
        if col2:c=mix(ramp(noise((1,1,1),.95,9,.62),.55,.60,(0,0,0),(1,1,1)),c,lin(col2))
        c=mix(ramp(noise((2.2,1,.10),2.4,5),.50,.80,(0,0,0),(.5,.5,.5)),c,tuple(v*.42 for v in A))   # بقع سيلان
    ph=PHOTO.get(name)
    if ph:
        fn,size,rt,dep,keep=ph
        def img(k,cs):
            t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(PH+fn+k+'_2k.jpg',check_existing=True);t.image.colorspace_settings.name=cs;cb=N.new('ShaderNodeCombineXYZ');sp=N.new('ShaderNodeSeparateXYZ');q=N.new('ShaderNodeVectorMath');q.operation='SCALE';q.inputs[3].default_value=1/size;L.new(tc.outputs['Position'],q.inputs[0]);L.new(q.outputs[0],sp.inputs[0]);L.new(sp.outputs[2 if rt else 0],cb.inputs[0]);L.new(sp.outputs[0 if rt else 2],cb.inputs[1]);L.new(cb.outputs[0],t.inputs[0]);return t.outputs[0]
        im=np.empty(4,np.float32);I=bpy.data.images.load(PH+fn+'_diff_2k.jpg',check_existing=True);px=np.empty(I.size[0]*I.size[1]*4,np.float32);I.pixels.foreach_get(px);px=px.reshape(-1,4)[::37,:3]**2.2;mn=px.mean(0);lum=mn@[.21,.72,.07];tl=np.array(A)@[.21,.72,.07]
        gn=np.array(A)/mn*(1-keep)+keep*tl/lum;photo=mix(1.,img('_diff','sRGB'),tuple(float(v) for v in gn),'MULTIPLY')
        dirt=mix(ramp(noise((2.2,1,.10),1.7,5),.52,.85,(0,0,0),(.34,.34,.34)),photo,tuple(v*.38 for v in A));c=mix(ramp(noise((1,1,1),.55,6),.3,.75,(0,0,0),(.22,.22,.22)),dirt,tuple(v*.62 for v in A))
        try:c=mix(.8,c,img('_ao','Non-Color'),'MULTIPLY')
        except Exception:pass
    c=mix(1.,c,at.outputs['Color'],'MULTIPLY');L.new(c,b.inputs['Base Color'])
    bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.55 if kind=='stone' else .3;bp.inputs['Distance'].default_value=.012;L.new(noise((1,1,1) if kind!='wood' else (1,1,.08),30 if kind!='wood' else 50,6,.7),bp.inputs['Height']);L.new(bp.outputs[0],b.inputs['Normal'])
    if ph and dep:
        L.new(img('_disp','Non-Color'),bp.inputs['Height']);bp.inputs['Strength'].default_value=1.;bp.inputs['Distance'].default_value=dep
    if emit>0:b.inputs['Emission Color'].default_value=(*A,1);b.inputs['Emission Strength'].default_value=emit
    MATS[name]=m;return m
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);MATS.clear();S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=SPP;S.cycles.use_denoising=True;S.cycles.max_bounces=4;S.view_settings.view_transform='Standard';S.render.film_transparent=False
    w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(1,.98,.95,1);w.node_tree.nodes['Background'].inputs[1].default_value=.95
    mat('lime',(226,214,190));mat('coral',(206,186,150),.2);mat('plaster',(236,230,218),.07,col2=(196,176,142));mat('white',(238,235,228),.05);mat('band',(112,80,54),.3,kind='wood',emit=-1)
    mat('w1',(132,92,60),.3,.6,'wood');mat('w2',(108,72,46),.3,.6,'wood');mat('w3',(74,120,106),.18,.6,'wood');mat('w4',(158,116,76),.28,.6,'wood');mat('w5',(70,116,132),.18,.6,'wood')
    mat('dark',(26,20,17),.2,.9,'flat');mat('glass',(46,60,72),.25,.15,'glass');mat('metal',(150,152,152),.08,.45,'flat');mat('ac',(222,222,216),.05,.5,'flat');mat('grey',(168,160,148),.1);mat('beige',(206,192,166),.09);mat('iron',(44,42,40),.2,.5,'flat')
    mat('any',(255,255,255),.08,.8,'flat');mat('lit',(48,40,32),.2,.5,'flat');mat('lamp',(255,236,200),.02,1,'flat',emit=1.0)
    return S
def flush(g,name='o'):
    m=bpy.data.meshes.new(name);m.from_pydata(g.v,[],g.f);nm=[k for k in MATS];
    for k in nm:m.materials.append(MATS[k])
    ix={k:i for i,k in enumerate(nm)};m.polygons.foreach_set('material_index',[ix[k] for k in g.m]);a=m.color_attributes.new('tone','FLOAT_COLOR','CORNER');d=[]
    for p,c in zip(m.polygons,g.c):
        c=(c,c,c) if isinstance(c,(int,float)) else tuple((v/255)**2.2 for v in c);d+=[*c,1]*p.loop_total
    a.data.foreach_set('color',d);o=bpy.data.objects.new(name,m);bpy.context.scene.collection.objects.link(o);return o
def shoot(S,x0,x1,z0,z1,w,h,name,emis=True):
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(x1-x0,(z1-z0));o=bpy.data.objects.new('c',c);o.location=((x0+x1)/2,-9,(z0+z1)/2);o.rotation_euler=(math.pi/2,0,0);S.collection.objects.link(o);S.camera=o
    S.render.resolution_x=w;S.render.resolution_y=h;S.render.pixel_aspect_x=1;r=(x1-x0)/(z1-z0)/(w/h)
    if r>=1:S.render.pixel_aspect_x=r
    else:S.render.pixel_aspect_y=1/r
    S.render.image_settings.file_format='PNG';S.render.filepath=OUT+name+'.png';bpy.ops.render.render(write_still=True)
    # العمود الناظم
    sav=[]
    for k,mm in MATS.items():
        N=mm.node_tree.nodes;L=mm.node_tree.links;b=N['Principled BSDF'];o_=[x for x in N if x.type=='OUTPUT_MATERIAL'][0];mp=N.new('ShaderNodeVectorMath');mp.operation='MULTIPLY_ADD';mp.inputs[1].default_value=(.5,.5,.5);mp.inputs[2].default_value=(.5,.5,.5);L.new([x for x in N if x.type=='BUMP'][0].outputs[0],mp.inputs[0]);e=N.new('ShaderNodeEmission');L.new(mp.outputs[0],e.inputs[0]);L.new(e.outputs[0],o_.inputs[0]);sav.append((L,b,o_))
    sp=S.cycles.samples;S.cycles.samples=6;S.cycles.use_denoising=False;S.view_settings.view_transform='Raw';S.render.filepath=OUT+name+'_n.png';bpy.ops.render.render(write_still=True);[L.new(b.outputs[0],o_.inputs[0]) for L,b,o_ in sav];S.cycles.samples=sp;S.cycles.use_denoising=True;S.view_settings.view_transform='Standard'
    if emis:
        e=bpy.data.materials.new('E');e.use_nodes=True;N=e.node_tree.nodes;N.clear();em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(0,0,0,1);u=N.new('ShaderNodeOutputMaterial');e.node_tree.links.new(em.outputs[0],u.inputs[0]);w=e.copy();w.node_tree.nodes['Emission'].inputs[0].default_value=(1,.62,.27,1)
        for ob in S.collection.objects:
            if ob.type=='MESH':
                for i,mm in enumerate(ob.data.materials):ob.data.materials[i]=w if mm.name.split('.')[0] in('lit','lamp') else e
        S.world.node_tree.nodes['Background'].inputs[1].default_value=0;S.cycles.samples=6;S.cycles.use_denoising=False;S.render.resolution_x=w_=S.render.resolution_x//2;S.render.resolution_y//=2;S.render.filepath=OUT+name+'_e.png';bpy.ops.render.render(write_still=True)
R=random.Random(7)
def stones(g,x0,x1,z0,z1,bw,bh,m,dep=.035,skip=None):
    if m in PHOTO:return g.box(x0,x1,z0,z1,-.03,.2,m,1.,.03)
    g.box(x0,x1,z0,z1,.0,.2,m,.55);z=z0;r=0
    while z<z1-.02:
        h=min(bh*R.uniform(.92,1.08) if z1-z>bh*1.6 else z1-z,z1-z);x=x0-(R.random()*bw if r%2 else 0)
        while x<x1:
            w=bw*R.uniform(.65,1.3);a,b=max(x,x0),min(x+w,x1)
            if b-a>.05:t=R.uniform(.80,1.08);g.box(a+.006,b-.006,z+.006,z+h-.006,-R.uniform(.012,dep),.1,m,(255*t,252*t,246*t) if t<1 else 1.,.012)
            x+=w
        z+=h;r+=1
def lattice(g,x0,x1,z0,z1,y,m,gap=.075,t=.017,d=.03,diag=True):
    g.box(x0,x1,z0,z1,y+.12,y+.14,'dark' if R.random()<.55 else 'lit',1.)
    if diag:
        L=z1-z0;W=x1-x0;n=int((W+L)/gap)+1
        for s in(1,-1):
            for i in range(n+1):
                o=-L+i*gap;p0=(o,0);p1=(o+L,L);u0=max(0,-o);u1=min(L,W-o)
                if u1-u0<.02:continue
                a=(o+u0,u0);b=(o+u1,u1)
                if s<0:a=(W-a[0],a[1]);b=(W-b[0],b[1])
                k=t*.7071;q=[(a[0]-k,a[1]+k),(a[0]+k,a[1]-k),(b[0]+k,b[1]-k),(b[0]-k,b[1]+k)] if s>0 else [(a[0]+k,a[1]+k),(b[0]+k,b[1]+k),(b[0]-k,b[1]-k),(a[0]-k,a[1]-k)]
                q=[(min(max(x,0),W)+x0,min(max(z,0),L)+z0) for x,z in q]
                if s<0:q=q[::-1]
                g.poly(q[::1],y+(.0 if s>0 else .008),y+d,m,R.uniform(.85,1.05))
    else:
        for i in range(int((z1-z0)/gap)):z=z0+(i+.2)*gap;g.box(x0,x1,z,z+gap*.62,y,y+.05,m,R.uniform(.85,1.05),.008)
    f=.035
    for a in((x0-f,x1+f,z0-f,z0),(x0-f,x1+f,z1,z1+f),(x0-f,x0,z0,z1),(x1,x1+f,z0,z1)):g.box(*a,y-.022,y+.08,m,1.,.01)
def panel(g,x0,x1,z0,z1,y,m,n=1):
    g.box(x0,x1,z0,z1,y,y+.05,m,.9,.006);
    for i in range(n):
        h=(z1-z0)/n;a=z0+i*h;p=min(.055,(x1-x0)*.16);g.box(x0+p,x1-p,a+p,a+h-p,y-.026,y+.01,m,1.02,.022);cx,cz=(x0+x1)/2,a+h/2;r=min(x1-x0,h)*.17
        g.disc(cx,cz,r,y-.044,y,m,.92,12);g.disc(cx,cz,r*.5,y-.056,y,m,1.1,8)
def archpts(cx,z0,w,h,n=16,point=0):
    r=w/2;s=h-r*(1+point);P=[(cx-r,z0),(cx+r,z0)];
    for i in range(n+1):
        a=math.pi*i/n;P.append((cx+r*math.cos(a),z0+s+r*(1+point)*math.sin(a)**(1 if not point else .9)))
    return P[::-1]
def window(g,cx,z,w,h,m,y=-.19):
    g.box(cx-w/2-.10,cx+w/2+.10,z-.08,z+h+.13,y+.02,.12,m,.8,.012);g.box(cx-w/2-.17,cx+w/2+.17,z+h+.10,z+h+.19,y-.14,.1,m,1,.02);g.box(cx-w/2-.15,cx+w/2+.15,z-.14,z-.06,y-.09,.1,m,.95,.015)
    for i in range(int(w/.09)):g.box(cx-w/2-.1+i*.105,cx-w/2-.04+i*.105,z+h+.02,z+h+.10,y-.07,y+.05,m,.9,.01)
    k=h*.30;op=R.random()<.22
    for s in(-1,1):
        a,b=(cx-w/2+.02,cx-.015) if s<0 else (cx+.015,cx+w/2-.02);panel(g,a,b,z,z+k,y,m,1)
        if op and s>0:g.box(a,b,z+k,z+h,y+.10,y+.12,'dark')
        else:lattice(g,a+.045,b-.045,z+k+.05,z+h-.05,y,m,R.choice([.062,.075]),diag=R.random()<.72)
def old(style,name,W=2304,H=1036):
    S=reset();g=G();bw=4;L=16;fh=3.6
    if style=='lime':stones(g,-.5,L+.5,-.3,2*fh+.3,.62,.30,'lime')
    elif style=='coral':stones(g,-.5,L+.5,-.3,2*fh+.3,.46,.24,'coral',.055)
    else:g.box(-.5,L+.5,-.3,2*fh+.3,-.03,.2,'plaster')
    for f in range(2):
        z=f*fh
        for zz in ((.02,) if style=='plaster' else (.02,1.72)):
            x=-.3
            while x<L+.3:w=R.uniform(1.6,3.2);g.box(x,x+w-.01,z+zz,z+zz+.13,-.065,.05,'band',R.uniform(.75,1.05),.012);x+=w
        for b in range(4):
            cx=(b+.5)*bw;m=R.choice(['w1','w2','w4','w3' if style!='coral' else 'w1'])
            if style=='plaster' and R.random()<.3:g.box(cx-.72,cx+.72,z+.75,z+2.95,-.05,0,'white',1,.02)
            window(g,cx,z+.95,R.uniform(1.1,1.35),1.75,m)
            if R.random()<.4:g.box(cx+1.05,cx+1.7,z+1.2,z+1.6,-.35,.05,'ac',1,.03);g.disc(cx+1.3,z+1.4,.15,-.36,-.3,'iron');[g.box(cx+1.5,cx+1.67,z+1.25+i*.05,z+1.27+i*.05,-.36,-.3,'iron') for i in range(6)]
            if R.random()<.5:x=cx+1.86;g.box(x,x+.05,z-.1,z+fh+.1,-.09,-.03,'grey' if R.random()<.5 else 'iron')
    flush(g);shoot(S,0,L,0,2*fh,W,H,name)
def door(g,cx,m,w=1.5,h=2.9,st='lime'):
    g.poly(archpts(cx,-.1,w+.66,h+.42),-.07,.1,'white',.97);g.poly(archpts(cx,-.1,w+.24,h+.2),-.12,.1,m,.8);g.poly(archpts(cx,-.1,w,h),-.05-.075,.1,'dark')
    t=h-w/2-.02;g.box(cx-w/2,cx+w/2,t-.05,t+.07,-.18,.1,m,1,.015)
    for i in range(1,8):
        a=math.pi*i/8;r=w/2-.03;c,s=math.cos(a),math.sin(a);n=.018;g.poly([(cx-s*n,t+.07+c*n),(cx+r*c-s*n,t+.07+r*s+c*n),(cx+r*c+s*n,t+.07+r*s-c*n),(cx+s*n,t+.07-c*n)],-.16,-.1,m,1.)
    g.disc(cx,t+.07,.2,-.175,-.1,m)
    for s in(-1,1):
        a,b=(cx-w/2+.02,cx-.012) if s<0 else (cx+.012,cx+w/2-.02);panel(g,a,b,.0,t-.06,-.13,m,4)
        for i in range(5):
            for zz in(.03+i*(t-.1)/4,):g.disc((a+b)/2+(-.18 if i%2 else .18),zz,.018,-.16,-.13,'iron')
    g.box(cx-.045,cx+.045,0,t-.06,-.17,-.1,m,1.05,.015);g.disc(cx+.14,1.25,.06,-.2,-.13,'iron')
def houseground(name):
    S=reset();g=G();H=4.2;stones(g,-.5,32.5,-.2,H+.2,.66,.32,'lime',.05);x=-.3
    while x<32:w=R.uniform(1.8,3.4);g.box(x,x+w-.01,H-.18,H-.04,-.07,.05,'band',R.uniform(.75,1.05),.012);x+=w
    for b in range(8):
        cx=(b+.5)*4
        if b%2==0:door(g,cx,['w1','w5','w2','w3'][b//2])
        else:window(g,cx,1.25,1.15,1.7,R.choice(['w1','w2','w4']))
        if R.random()<.6:g.box(cx+1.55,cx+1.85,1.3,1.75,-.12,.05,'metal' if R.random()<.5 else 'grey',.9,.02)
        for k in range(R.randint(0,2)):x=cx+R.uniform(1.4,1.95);g.box(x,x+.035,-.1,H-.2,-.07,-.03,'grey')
    flush(g);shoot(S,0,32,0,H,4096,538,name)
OPEN=[]
GOODS=[(178,44,38),(38,72,120),(214,164,60),(60,104,74),(120,50,84),(236,226,206),(72,48,34),(196,104,48),(40,40,46),(150,170,176)]
def shops(name,kind):
    S=reset();g=G();H=4.2
    if kind=='old':stones(g,-.5,32.5,3.05,H+.2,.6,.3,'coral',.04)
    for b in range(8):
        cx=(b+.5)*4;w=3.3;t=3.0
        if kind=='old':
            for x in(b*4-.36,b*4+.36-.0):pass
            stones(g,b*4-.36,b*4+.36,-.1,3.06,.4,.3,'coral',.05)
        else:g.box(b*4-.36,b*4+.36,-.1,H,-.12,.1,'beige',.95,.02);g.box(b*4-.4,b*4+4.4,3.75,H+.1,-.25,.1,'beige',1,.02)
        op=R.random()<(.62 if kind=='old' else .72);y=1.5
        if op:
            OPEN.append((name,b));g.box(cx-w/2,cx+w/2,0,t,y,y+.05,'white',.7);g.box(cx-w/2,cx+w/2,t-.12,t-.06,.2,.5,'lamp');g.box(cx-w/2+.1,cx+w/2-.1,t-.10,t-.05,.9,1.1,'lamp');g.box(cx-w/2-.02,cx+w/2,-.05,.06,-.05,y,'grey',.8)
            ty=R.random()
            if ty<.45: # أقمشة وملابس معلّقة
                for r in range(2):
                    g.box(cx-w/2,cx+w/2,t-.5-r*1.25,t-.47-r*1.25,.5,.53,'iron');x=cx-w/2+.08
                    while x<cx+w/2-.25:ww=R.uniform(.14,.3);h=R.uniform(.8,1.1);c=R.choice(GOODS);k=R.uniform(.6,1.1);yy=R.uniform(.35,.6);g.poly([(x+ww*.2,t-.5-r*1.25),(x+ww*.8,t-.5-r*1.25),(x+ww,t-.62-r*1.25),(x+ww*1.02,t-.5-h-r*1.25),(x-.02*ww,t-.5-h-r*1.25),(x,t-.62-r*1.25)][::-1],yy,yy+.05,'any',tuple(v*k for v in c));x+=ww*R.uniform(.72,1.05)
            else:
                for r in range(6):
                    z=.35+r*.42;yy=.7+(.1*r if r<3 else .4);g.box(cx-w/2,cx+w/2,z-.03,z,yy-.02,y,'w4',.8);x=cx-w/2+.05
                    while x<cx+w/2-.12:ww=R.uniform(.07,.22);h=R.uniform(.14,.34);c=R.choice(GOODS) if ty<.8 else R.choice([(212,168,70),(224,186,96),(238,214,150),(120,30,40)]);k=R.uniform(.65,1.15);g.box(x,x+ww,z,z+h,yy,yy+.2,'any',tuple(min(255,v*k) for v in c),.012);x+=ww+.015
            if R.random()<.5:
                for i in range(4):c=R.choice(GOODS);a=cx-w/2+.1+i*.75;g.box(a,a+.62,0,.5,-.02,.4,'w4',.9,.01);g.box(a+.04,a+.58,.48,.62,.0,.36,'any',c,.05)
        elif kind=='old':
            g.box(cx-w/2,cx+w/2,0,t,.09,.12,'dark')
            for s in range(6):a=cx-w/2+s*w/6;panel(g,a+.01,a+w/6-.01,0,t-.1,.02,R.choice(['w1','w2','w2','w4']) if s==0 else mm,5);mm=g.m[-1]
        else:
            for i in range(38):g.box(cx-w/2,cx+w/2,i*t/38,(i+.86)*t/38,.05,.1,'metal',R.uniform(.88,1),.02)
        g.box(cx-w/2-.1,cx+w/2+.1,t-.04,t+.06,-.14,.3,'iron' if kind!='old' else 'w2',1,.01)
        c=[(92,58,36),(32,92,82),(128,38,32),(34,66,104),(48,46,46),(122,88,34),(238,232,220),(66,38,60)][(b*3+(kind=='old'))%8];g.box(cx-w/2-.05,cx+w/2+.05,t+.10,t+.66,-.24,-.05,'any',c,.02)
    flush(g);shoot(S,0,32,0,H,4096,538,name)
def rawshan(name):
    """الواجهة 0..2.6 والجانب 2.8..3.6"""
    S=reset();g=G();m='w1'
    def face(x0,x1,n):
        g.box(x0,x1,0,3.6,0,.2,m,.7);W=x1-x0;cw=W/n
        for z,h,o in((0,.16,.14),(.16,.10,.08),(2.98,.10,.07),(3.08,.09,.13),(3.17,.12,.2)):g.box(x0,x1,z,z+h,-o,.1,m,1,.02)
        for i in range(int(W/.085)):a=x0+i*.085;g.box(a+.012,a+.072,2.84,2.98,-.10,.05,m,.95,.012);g.disc(a+.042,2.83,.034,-.09,.05,m,1,8)
        for i in range(int(W/.15)):a=x0+i*.15;g.box(a+.02,a+.13,3.29,3.42,-.13,.05,m,1,.015);g.poly([(a+.02,3.42),(a+.075,3.56),(a+.13,3.42)],-.12,.05,m,1.)
        for i in range(n):
            a=x0+i*cw;b=a+cw;panel(g,a+.05,b-.05,.30,1.02,-.03,m,1)
            for q in range(2):panel(g,a+.05+q*(cw-.1)/2,a+.05+(q+1)*(cw-.1)/2-.01,1.04,1.24,-.03,m,1)
            lattice(g,a+.09,b-.09,1.34,2.06,-.03,m,.052,.012);cx=(a+b)/2;g.box(a+.04,b-.04,2.10,2.80,-.02,.05,m,.85);p=archpts(cx,2.16,cw-.24,.58,12,.25);g.poly(p,-.035,-.02,'dark' if R.random()<.5 else 'lit')
            for k in range(6):x=cx-(cw-.24)/2+(k+.5)*(cw-.24)/6;g.box(x-.011,x+.011,2.16,2.16+.30+.24*math.sin(math.pi*(k+.5)/6),-.05,-.02,m,1,.003)
            g.box(cx-(cw-.24)/2,cx+(cw-.24)/2,2.30,2.325,-.05,-.02,m)
            for x in(a,b-.04):g.box(x,x+.04,.26,2.84,-.085,.05,m,1.05,.012);[g.disc(x+.02,z,.032,-.10,0,m,1.1,8) for z in(.3,1.28,2.08,2.8)]
    face(0,2.6,3);g.box(2.6,2.8,0,3.6,0,.2,m,.6);face(2.8,3.6,1);flush(g);shoot(S,0,3.6,0,3.6,1024,1024,name)
def paving(name,kind):
    S=reset();g=G();mat('basalt',(158,155,150),.2,.6);mat('slab',(190,178,156),.12);N=4;g.box(-1,N+1,-1,N+1,.02,.2,'dark')
    if kind=='sett':
        rows=16;h=N/rows
        for r in range(rows):
            R2=random.Random(r);xs=[0]
            while xs[-1]<N-.42:xs.append(xs[-1]+R2.uniform(.28,.52))
            xs=[x*N/(xs[-1]+R2.uniform(.3,.45)) for x in xs];off=R2.random()*.4;xs=xs+[N]
            for a,b in zip(xs[:-1],xs[1:]):
                t=R2.uniform(.72,1.25);w=R2.uniform(-.05,.05)
                for sh in(-N,0,N):
                    for sv in(-N,0,N):
                        x0=a+off+sh;z0=r*h+sv
                        if x0>N+.6 or x0+b-a<-.6 or z0>N+.4 or z0<-.6:continue
                        g.box(x0+.012,x0+b-a-.012,z0+.012,z0+h-.012,-R2.random()*0-.02*((r*7+int(a*9))%5)/5-.015,.1,'basalt',(min(255,255*t),min(255,255*t*(1-w*.3)),min(255,255*t*(.98-w))),.022)
    else:
        for i in range(5):
            for j in range(5):
                for sh in(-N,0,N):
                    for sv in(-N,0,N):
                        a=.8;x=i*a+sh;z=j*a+sv
                        if -.9<x<N+.1 and -.9<z<N+.1:t=random.Random(i*7+j).uniform(.86,1.06);g.box(x+.006,x+a-.006,z+.006,z+a-.006,-.02,.1,'slab',(min(255,255*t),min(255,250*t),min(255,242*t)),.008)
    flush(g);shoot(S,0,N,0,N,1024,1024,name,False)
def modern(name,kind):
    S=reset();g=G();fh=3.6;L=16
    mat('pink',(204,178,160),.06,.5);mat('blue',(58,104,140),.12,.12,'glass');mat('brick',(38,37,38),.25,.4);mat('conc',(196,190,180),.09);mat('slat',(200,203,204),.05,.35,'flat');mat('post',(218,196,158),.09)
    lit=lambda p=.18:'lit' if R.random()<p else 'glass'
    if kind=='flat':
        g.box(-.5,L+.5,-.3,7.5,0,.2,'grey')
        for f in range(2):
            z=f*fh;g.box(-.5,L+.5,z-.06,z+.1,-.08,.1,'conc',.95,.01)
            for b in range(4):
                cx=(b+.5)*4;w=R.choice([1.5,1.9]);g.box(cx-w/2-.09,cx+w/2+.09,z+.95,z+2.55,-.05,.1,'conc',1.05,.015);g.box(cx-w/2,cx+w/2,z+1.04,z+2.46,-.055,.1,lit());[g.box(x-.025,x+.025,z+1.04,z+2.46,-.085,0,'metal',1,.006) for x in(cx-w/2+.02,cx,cx+w/2-.02)];g.box(cx-w/2,cx+w/2,z+1.95,z+1.99,-.085,0,'metal')
                if R.random()<.65:x=cx+R.choice([-1.75,1.05]);g.box(x,x+.72,z+.5,z+.98,-.42,.0,'ac',R.uniform(.8,1),.03);g.disc(x+.25,z+.74,.19,-.43,-.4,'iron');g.box(x-.03,x+.75,z+.44,z+.49,-.44,0,'iron')
                if R.random()<.4:g.box(cx-1.9,cx-1.86,z-.2,z+3.8,-.08,0,'iron')
    if kind=='balc':
        g.box(-.5,L+.5,-.3,7.5,0,.2,'beige')
        for f in range(2):
            z=f*fh
            for b in range(4):
                cx=(b+.5)*4
                if b%2==0:
                    g.box(cx-1.6,cx+1.6,z+.1,z+3.0,.35,.4,'grey',.75);g.box(cx-1.6,cx+1.6,z+.1,z+3.0,-.02,.0,'dark');g.box(cx-.9,cx+.9,z+.1,z+2.4,-.03,0,lit(.3));g.box(cx-.02,cx+.02,z+.1,z+2.4,-.05,0,'metal');g.box(cx-1.75,cx+1.75,z-.05,z+.12,-.8,0,'conc',1,.02)
                    [g.box(cx-1.7+i*.115,cx-1.67+i*.115,z+.12,z+1.1,-.78,-.75,'iron') for i in range(30)];g.box(cx-1.73,cx+1.73,z+1.08,z+1.15,-.8,-.72,'iron')
                    if R.random()<.5:x=cx-1.4;[g.box(x+i*.4,x+i*.4+.33,z+.55,z+1.3,-.82,-.79,'any',R.choice(GOODS),.01) for i in range(R.randint(2,6))]
                else:g.box(cx-.75,cx+.75,z+1,z+2.4,-.04,0,lit());g.box(cx-.82,cx+.82,z+2.4,z+2.52,-.3,0,'conc',1,.02);[g.box(cx-.75+i*.5,cx-.71+i*.5,z+1,z+2.4,-.07,0,'metal') for i in range(4)];g.box(cx-.36,cx+.36,z+.42,z+.92,-.4,0,'ac',.9,.03);g.disc(cx-.1,z+.67,.19,-.41,-.38,'iron')
    if kind=='queen': # أضلاع رأسية بيضاء وزجاج داكن
        g.box(-.5,L+.5,-.3,7.5,.1,.3,'glass')
        for f in range(2):z=f*fh;g.box(-.5,L+.5,z-.12,z+.62,-.12,.2,'conc',.96,.02);[g.box(i*1.0+.06,i+.94,z+.7,z+3.44,.02,.2,lit(.14)) for i in range(16)]
        for i in range(17):g.box(i-.1,i+.1,-.3,7.5,-.5,.2,'conc',1.05,.03)
    if kind=='pink':
        for f in range(4):
            z=f*1.8;k=f%2
            for i in range(14 if 1 else 0):
                x=i*1.1428;
                if k==1:g.box(x+.01,x+1.13,z+.01,z+1.79,-.02,.1,'blue' if R.random()<.88 else 'lit',R.uniform(.8,1.1),.01);g.box(x-.03,x+.03,z,z+1.8,-.05,0,'metal')
                else:g.box(x+.008,x+1.135,z+.008,z+.892,-.05,.1,'pink',R.uniform(.92,1.04),.008);g.box(x+.008,x+1.135,z+.908,z+1.792,-.05,.1,'pink',R.uniform(.92,1.04),.008)
    if kind=='brick':
        z=-.02;r=0
        while z<7.3:
            x=-.3-(r%2)*.13
            while x<L+.3:g.box(x+.006,x+.254,z+.006,z+.084,-R.uniform(.015,.05),.1,'brick',R.uniform(.7,1.5),.01);x+=.26
            z+=.09;r+=1
        g.box(-.5,L+.5,-.3,7.6,0,.2,'brick',.4)
    if kind=='slat':
        g.box(-.5,L+.5,-.3,7.5,.1,.3,'grey',.6)
        for i in range(24):
            for j in range(4):g.box(j*4+.012,j*4+3.988,i*.3+.01,i*.3+.285,-.04-.03*(i%2),.12,'slat',R.uniform(.94,1.03),.02)
    if kind=='postw':
        g.box(-.5,L+.5,-.3,7.5,0,.2,'post')
        for f in range(2):
            z=f*fh;g.box(-.5,L+.5,z-.1,z+.18,-.16,.1,'post',1.05,.02)
            for i in range(8):
                cx=i*2+1;p=[(cx-.62,z+.55),(cx+.62,z+.55),(cx+.62,z+1.9),(cx,z+2.95),(cx-.62,z+1.9)][::-1];q=[(cx+(x-cx)*1.2,z+1.7+(y-z-1.7)*1.12) for x,y in p];g.poly(q,-.1,.1,'post',1.08);g.poly(p,-.105,.1,'glass' if R.random()<.8 else 'lit');g.box(cx-.03,cx+.03,z+.55,z+2.6,-.14,-.1,'iron');g.box(cx-.62,cx+.62,z+1.86,z+1.92,-.14,-.1,'iron')
    flush(g);shoot(S,0,L,0,7.2,1536,692,name)
if __name__=='__main__':
    SPP=int(os.environ.get('SPP',36));J=dict(w0=lambda:old('plaster','w0'),w1=lambda:old('lime','w1'),w3=lambda:old('coral','w3'),g0=lambda:houseground('g0'),g1=lambda:shops('g1','old'),g2=lambda:shops('g2','new'),ros=lambda:rawshan('ros'),sett=lambda:paving('sett','sett'),slab=lambda:paving('slab','slab'),
      w4=lambda:modern('w4','flat'),w5=lambda:modern('w5','balc'),queen=lambda:modern('queen','queen'),pink=lambda:modern('pink','pink'),brick=lambda:modern('brick','brick'),slat=lambda:modern('slat','slat'),postw=lambda:modern('postw','postw'))
    import time
    for k in(sys.argv[1:] or J):t=time.time();J[k]();open(OUT+'open.txt','a').write(''.join(f'{a} {b}\n' for a,b in OPEN));OPEN.clear();print('done',k,round(time.time()-t),flush=True)
