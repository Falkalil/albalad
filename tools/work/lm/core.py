import bpy,bmesh,math,json,base64,numpy as np
from mathutils import Vector,Matrix
MATS=['trav','conc','glass','metal','wood','plas','stone','emis','fabric']
def lin(h):
    if not isinstance(h,str):return tuple(h)
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)];return tuple(((c+.055)/1.055)**2.4 if c>.04045 else c/12.92 for c in v)
class M:
    def __init__(s):s.F=[]  # (pts, mat, tint, glow, uv)
    def poly(s,P,mat,c='#ffffff',g=(0,0,0),uv=None):
        s.F.append(([tuple(map(float,p)) for p in P],MATS.index(mat),lin(c),[lin(x) if isinstance(x,str) else tuple(x) for x in g] if isinstance(g,list) else [lin(g) if isinstance(g,str) else tuple(g)]*len(P),uv))
    def box(s,x0,x1,y0,y1,z0,z1,mat,c='#ffffff',g=(0,0,0),skip=''):
        p=lambda a,b,d:(a,b,d)
        f=dict(b=[p(x0,y1,z0),p(x1,y1,z0),p(x1,y0,z0),p(x0,y0,z0)],t=[p(x0,y0,z1),p(x1,y0,z1),p(x1,y1,z1),p(x0,y1,z1)],s=[p(x0,y0,z0),p(x1,y0,z0),p(x1,y0,z1),p(x0,y0,z1)],n=[p(x1,y1,z0),p(x0,y1,z0),p(x0,y1,z1),p(x1,y1,z1)],w=[p(x0,y1,z0),p(x0,y0,z0),p(x0,y0,z1),p(x0,y1,z1)],e=[p(x1,y0,z0),p(x1,y1,z0),p(x1,y1,z1),p(x1,y0,z1)])
        for k,q in f.items():
            if k not in skip:s.poly(q,mat,c,g)
    def cyl(s,x,y,z0,z1,r0,r1,n,mat,c='#ffffff',cap=True,ph=0,g=(0,0,0)):
        a=[ph+2*math.pi*i/n for i in range(n)]
        for i in range(n):
            u,v=a[i],a[(i+1)%n];s.poly([(x+r0*math.cos(u),y+r0*math.sin(u),z0),(x+r0*math.cos(v),y+r0*math.sin(v),z0),(x+r1*math.cos(v),y+r1*math.sin(v),z1),(x+r1*math.cos(u),y+r1*math.sin(u),z1)],mat,c,g)
        if cap and r1>0:s.poly([(x+r1*math.cos(u),y+r1*math.sin(u),z1) for u in a],mat,c,g)
    def lathe(s,x,y,prof,n,mat,c='#ffffff',ph=0,g=(0,0,0),rib=0):
        for (r0,z0),(r1,z1) in zip(prof,prof[1:]):
            for i in range(n):
                u,v=ph+2*math.pi*i/n,ph+2*math.pi*(i+1)/n;k0=1+(rib if i%2 else 0);k1=1+(rib if (i+1)%2 else 0)
                q=[(x+r0*k0*math.cos(u),y+r0*k0*math.sin(u),z0),(x+r0*k1*math.cos(v),y+r0*k1*math.sin(v),z0),(x+r1*k1*math.cos(v),y+r1*k1*math.sin(v),z1),(x+r1*k0*math.cos(u),y+r1*k0*math.sin(u),z1)]
                if r0<1e-4:q=q[1:]
                elif r1<1e-4:q=q[:3]
                s.poly(q,mat,c,g)
    def add(s,o,mat4=None):
        for P,m,c,g,uv in o.F:
            s.F.append(([tuple(mat4@Vector(p)) for p in P] if mat4 else P,m,c,g,uv))
    def obj(s,ob,mat,c='#ffffff',g=(0,0,0),mat4=None):
        """من كائن بلندر إلى قائمة الأوجه"""
        dg=bpy.context.evaluated_depsgraph_get();me=ob.evaluated_get(dg).to_mesh();W=(mat4 or Matrix())@ob.matrix_world
        for f in me.polygons:s.poly([W@me.vertices[i].co for i in f.vertices],mat,c,g)
        bpy.data.objects.remove(ob,do_unlink=True)
def curve(pts,r,res=6,bez=True,bres=3):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=bres;cu.resolution_u=res;cu.use_fill_caps=True
    if bez:
        sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
        for b,p in zip(sp.bezier_points,pts):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    else:
        sp=cu.splines.new('POLY');sp.points.add(len(pts)-1)
        for b,p in zip(sp.points,pts):b.co=(*p,1)
    ob=bpy.data.objects.new('c',cu);bpy.context.collection.objects.link(ob);bpy.context.view_layer.update();return ob
def bevbox(x0,x1,y0,y1,z0,z1,b=.01,seg=1):
    bpy.ops.mesh.primitive_cube_add(size=1,location=((x0+x1)/2,(y0+y1)/2,(z0+z1)/2));o=bpy.context.object;o.scale=(x1-x0,y1-y0,z1-z0);bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    md=o.modifiers.new('b','BEVEL');md.width=b;md.segments=seg;return o
def bake(m,dist=4,samples=48,maxe=9,ground=True):
    """يحوّل إلى شبكة، يقسم الأوجه الكبيرة، ويخبز تظليل الزوايا في رؤوس الشبكة"""
    bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete()
    me=bpy.data.meshes.new('m');V=[];Fs=[]
    for P,*_ in m.F:
        b=len(V);V+=P;Fs.append(list(range(b,b+len(P))))
    me.from_pydata(V,[],Fs);n=len(m.F)
    fa=me.attributes.new('fid','INT','FACE');fa.data.foreach_set('value',np.arange(n,dtype='i4'))
    ga=me.attributes.new('gl','FLOAT_VECTOR','CORNER');ga.data.foreach_set('vector',np.array([v for f in m.F for q in f[3] for v in q],'f4'))
    ob=bpy.data.objects.new('m',me);bpy.context.collection.objects.link(ob);bpy.context.view_layer.objects.active=ob;ob.select_set(True)
    bm=bmesh.new();bm.from_mesh(me)
    for _ in range(4):
        es=[e for e in bm.edges if e.calc_length()>maxe]
        if not es:break
        bmesh.ops.subdivide_edges(bm,edges=es,cuts=1,use_grid_fill=True)
    bmesh.ops.triangulate(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
    ca=me.color_attributes.new('ao','FLOAT_COLOR','CORNER');me.color_attributes.active_color=ca
    mt=bpy.data.materials.new('x');me.materials.append(mt)
    if ground:bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-.01));gp=bpy.context.object;gp.data.materials.append(mt);gp.select_set(False);ob.select_set(True);bpy.context.view_layer.objects.active=ob
    sc=bpy.context.scene;sc.render.engine='CYCLES';sc.cycles.device='CPU';sc.cycles.samples=samples
    if not sc.world:sc.world=bpy.data.worlds.new('w')
    sc.world.light_settings.distance=dist;sc.render.bake.target='VERTEX_COLORS'
    bpy.ops.object.bake(type='AO')
    nl=len(me.loops);ao=np.empty(nl*4,'f4');me.color_attributes['ao'].data.foreach_get('color',ao);ao=ao.reshape(-1,4)[:,0]
    gl=np.empty(nl*3,'f4');me.attributes['gl'].data.foreach_get('vector',gl);gl=gl.reshape(-1,3)
    vi=np.empty(nl,'i4');me.loops.foreach_get('vertex_index',vi);co=np.empty(len(me.vertices)*3,'f4');me.vertices.foreach_get('co',co);co=co.reshape(-1,3)[vi]
    fid=np.empty(len(me.polygons),'i4');me.attributes['fid'].data.foreach_get('value',fid);fid=np.repeat(fid,3)
    nr=np.empty(len(me.polygons)*3,'f4');me.polygons.foreach_get('normal',nr);nr=np.repeat(nr.reshape(-1,3),3,0)
    return dict(co=co,n=nr,ao=ao,gl=gl,fid=fid,mat=np.array([f[1] for f in m.F])[fid],col=np.array([f[2] for f in m.F],'f4')[fid])
def smooth(d,ang=40):
    """نواظم ناعمة للأسطح المستديرة"""
    key=np.round(d['co']*500).astype(np.int64);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();e=np.repeat((np.cross(d['co'][1::3]-d['co'][::3],d['co'][2::3]-d['co'][::3])),3,0);c=math.cos(math.radians(ang));o=np.argsort(inv);N=d['n'].copy()
    st=np.flatnonzero(np.r_[True,np.diff(inv[o])>0]);en=np.r_[st[1:],len(o)]
    for a,b in zip(st,en):
        i=o[a:b]
        if len(i)<2:continue
        dt=d['n'][i]@d['n'][i].T>c;v=dt@e[i];l=np.linalg.norm(v,axis=1,keepdims=True);N[i]=np.where(l>1e-9,v/np.maximum(l,1e-9),d['n'][i])
    d['n']=N;return d
b=lambda a:base64.b64encode(a.tobytes()).decode()
def pack(d,rot=0,pos=(0,0),aomin=.32,world=True):
    """محاور اللعبة: x شرق، y أعلى، z جنوب"""
    co,n=d['co'],d['n'];a=np.abs(n);ax=a.argmax(1);uv=np.where((ax==2)[:,None],co[:,:2],np.stack([np.where(ax==1,co[:,0],co[:,1]),co[:,2]],1))
    c,s=math.cos(rot),math.sin(rot);R=np.array([[c,-s,0],[s,c,0],[0,0,1]]);P=co@R.T+np.array([pos[0],pos[1],0]);N=n@R.T
    P=np.stack([P[:,0],P[:,2],-P[:,1]],1);N=np.stack([N[:,0],N[:,2],-N[:,1]],1)
    lo,hi=P.min(0),P.max(0);k=np.clip(aomin+(1-aomin)*np.clip(d['ao'],0,1),0,1)[:,None];col=np.clip(np.sqrt(np.clip(d['col']*k,0,1)),0,1);gl=np.sqrt(np.clip(d['gl']/4,0,1))
    out=dict(lo=[round(float(x),3) for x in lo],hi=[round(float(x),3) for x in hi],g=[])
    for m in np.unique(d['mat']):
        i=np.flatnonzero(d['mat']==m);raw=np.concatenate([np.round((P[i]-lo)/np.maximum(hi-lo,1e-6)*65535).astype('<i8'),np.round(N[i]*127).astype('i8'),np.round(col[i]*255).astype('i8'),np.round(gl[i]*255).astype('i8'),np.round(uv[i]*128).astype('i8')],1)
        u,inv=np.unique(raw,axis=0,return_inverse=True);inv=inv.ravel()
        out['g'].append(dict(m=MATS[m],p=b(u[:,:3].astype('<u2')),n=b(u[:,3:6].astype('i1')),c=b(u[:,6:9].astype('u1')),e=b(u[:,9:12].astype('u1')) if u[:,9:12].any() else 0,u=b(u[:,12:14].astype('<i2')),i=b(inv.astype('<u4' if len(u)>65535 else '<u2')),w=int(len(u)>65535)))
    return out
