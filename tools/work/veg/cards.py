# بطاقات أوراق تُصوَّر من نماذج حقيقية في بلندر بخلفية شفافة
import bpy,math,random,sys
from mathutils import Vector,Matrix,Euler
sys.path.insert(0,'/home/claude/work/lm')
random.seed(5)
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=48;s.render.film_transparent=True;s.view_settings.view_transform='Standard'
    s.world=bpy.data.worlds.new('w');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.9,.95,1,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.75
    l=bpy.data.lights.new('s','SUN');l.energy=2.6;l.angle=.3;o=bpy.data.objects.new('s',l);o.rotation_euler=(.5,.45,0);s.collection.objects.link(o);return s
def mat(name,a,b,tr=.35):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;L=m.node_tree.links;p=n['Principled BSDF'];p.inputs['Roughness'].default_value=.5
    oi=n.new('ShaderNodeObjectInfo');at=n.new('ShaderNodeAttribute');at.attribute_name='rv';r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(*a,1);r.color_ramp.elements[1].color=(*b,1);L.new(at.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],p.inputs['Base Color'])
    t=n.new('ShaderNodeBsdfTranslucent');L.new(r.outputs[0],t.inputs[0]);mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=tr;L.new(p.outputs[0],mx.inputs[1]);L.new(t.outputs[0],mx.inputs[2]);L.new(mx.outputs[0],n['Material Output'].inputs[0]);return m
class B:
    def __init__(s):s.v=[];s.f=[];s.r=[];s.m=[]
    def leaf(s,M,l,w,mi,cup=.18,n=6,tip=1.3,rv=None):
        rv=random.random() if rv is None else rv;b=len(s.v)
        for i in range(n+1):
            t=i/n;ww=w*math.sin(math.pi*t**.75)**.85*(1-.25*t) if 0<t<1 else 0;z=-.25*l*t*t
            for x,k in((-ww,1),(0,0),(ww,1)):s.v.append(M@Vector((x,l*t,z+cup*abs(x))))
        for i in range(n):
            for k in(0,1):a=b+i*3+k;s.f.append((a,a+1,a+4,a+3));s.r.append(rv);s.m.append(mi)
    def stem(s,pts,r,mi,n=5):
        b=len(s.v)
        for i,p in enumerate(pts):
            d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized();q=d.to_track_quat('Z','Y');k=r*(1-.7*i/len(pts))
            for j in range(n):t=2*math.pi*j/n;s.v.append(p+q@Vector((k*math.cos(t),k*math.sin(t),0)))
        for i in range(len(pts)-1):
            for j in range(n):a=b+i*n+j;c=b+i*n+(j+1)%n;s.f.append((a,c,c+n,a+n));s.r.append(.5);s.m.append(mi)
    def obj(s,mats):
        me=bpy.data.meshes.new('m');me.from_pydata([tuple(v) for v in s.v],[],s.f);at=me.attributes.new('rv','FLOAT','FACE');at.data.foreach_set('value',s.r)
        for m in mats:me.materials.append(m)
        me.polygons.foreach_set('material_index',s.m);me.polygons.foreach_set('use_smooth',[True]*len(s.f));o=bpy.data.objects.new('m',me);bpy.context.scene.collection.objects.link(o);return o
def cam(s,w,h,sx,sy,cx=0,cy=0):
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(sx,sy);o=bpy.data.objects.new('c',c);o.location=(cx,cy,10);s.collection.objects.link(o);s.camera=o;s.render.resolution_x=w;s.render.resolution_y=h
def rend(s,f):s.render.filepath=f;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA';bpy.ops.render.render(write_still=True)
def sprig(f,cols,wood,ll,lw,n,spread=1,flower=None,comp=False,seed=1):
    random.seed(seed);s=reset();b=B();mats=[mat('l',*cols),mat('w',wood,wood,0)]
    if flower:mats.append(mat('f',*flower,.45))
    cam(s,512,512,2.32,2.32)
    def twig(o,ang,L,r):
        pts=[o];a=ang;p=o.copy()
        for i in range(9):a+=random.uniform(-.13,.13);p=p+Vector((math.sin(a),math.cos(a),random.uniform(-.2,.25)))*L/9;pts.append(p.copy())
        b.stem(pts,r,1)
        for i in range(1,len(pts)):
            for sd in(-1,1):
                for q in range(n):
                    an=a-sd*random.uniform(.55,1.35);M=Matrix.Translation(pts[i]+Vector((0,0,random.uniform(-.1,.12))))@Matrix.Rotation(-an if 0 else an,4,'Z').inverted()@Euler((random.uniform(-.5,.35),random.uniform(-.6,.6),0)).to_matrix().to_4x4()
                    k=random.uniform(.7,1.15)
                    if comp:   # ورقة مركبة ريشية
                        R=ll*k*2.1;b.stem([M@Vector((0,R*t/4,-.05*t*t/16)) for t in range(5)],.006,1,3)
                        for t in range(1,8):
                            for z in(-1,1):b.leaf(M@Matrix.Translation((0,R*t/8,-.05*(t/8)**2))@Matrix.Rotation(-z*1.05,4,'Z')@Matrix.Rotation(random.uniform(-.3,.3),4,'Y'),ll*.62*(1-.35*abs(t/8-.4)),lw,0)
                        b.leaf(M@Matrix.Translation((0,R,-.05)),ll*.6,lw,0)
                    else:b.leaf(M,ll*k,lw*k,2 if flower and random.random()<.72 else 0)
        return pts
    for a in((-.75,-.3,.12,.5,.95) if spread else (0,)):
        P=twig(Vector((0,-.92,0)),a*spread,1.55*(1-.22*abs(a)),.018)
        for i in(4,6):twig(P[i],a*spread+random.choice((-1,1))*.6,.55,.010)
    b.obj(mats);rend(s,f)
sprig('a.png',((.035,.12,.018),(.13,.27,.045)),(.13,.09,.06),.17,.040,1,comp=True,seed=2)
sprig('b.png',((.025,.095,.02),(.085,.20,.045)),(.15,.12,.09),.21,.070,2,seed=3)
sprig('c.png',((.04,.14,.02),(.12,.26,.05)),(.12,.08,.05),.17,.075,2,flower=((.55,.012,.16),(.85,.06,.36)),seed=4)
sprig('d.png',((.03,.13,.022),(.11,.27,.05)),(.12,.09,.06),.13,.055,3,flower=None,seed=6)
def frond(f,fan=False):
    random.seed(9);s=reset();b=B();mats=[mat('l',(.045,.125,.03),(.12,.22,.06),.3),mat('w',(.22,.22,.08),(.22,.22,.08),0)];cam(s,256,1024,2,4 if 0 else 4)
    s.camera.data.ortho_scale=4;b.stem([Vector((0,-1.98+3.9*t/10,.03)) for t in range(11)],.030,1)
    N=62
    for i in range(N):
        t=i/N;y=-1.55+3.35*t;l=.50*(math.sin(math.pi*(.12+.80*t))**.6)*(1-.25*t)
        for z in(-1,1):M=Matrix.Translation((0,y,0))@Matrix.Rotation(-z*(1.12-.62*t+random.uniform(-.07,.07)),4,'Z')@Matrix.Rotation(z*random.uniform(-.5,.2),4,'Y');b.leaf(M,l*random.uniform(.9,1.05),.026,0,cup=.6,n=5)
    b.obj(mats);rend(s,f)
frond('fr.png')
def fan(f):
    random.seed(3);s=reset();b=B();mats=[mat('l',(.05,.15,.03),(.13,.25,.06),.3),mat('w',(.25,.23,.10),(.25,.23,.10),0)];cam(s,512,512,2,2);b.stem([Vector((0,-1+.6*t/3,0)) for t in range(4)],.03,1)
    for i in range(46):
        a=(i/45-.5)*4.6;M=Matrix.Translation((0,-.32,0))@Matrix.Rotation(-a,4,'Z')@Matrix.Rotation(random.uniform(-.3,.3),4,'Y');b.leaf(M,1.22*(1-.12*abs(a)/2.3)*random.uniform(.92,1.03),.052,0,cup=.7,n=7)
    b.obj(mats);rend(s,f)
fan('fan.png')
