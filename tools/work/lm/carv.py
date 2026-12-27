import sys,bpy,numpy as np,math
from cars import *;from core import lin
ks=sys.argv[1].split(',');lod=int(sys.argv[2]) if len(sys.argv)>2 else 0
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
MT=[]
for i,c in enumerate(CL):
    m=bpy.data.materials.new(c);m.use_nodes=True;p=m.node_tree.nodes['Principled BSDF'];col=lin(COL[c]) if c!='paint' else (.62,.63,.64);p.inputs['Base Color'].default_value=(*col,1);p.inputs['Roughness'].default_value=dict(glass=.04,chrome=.12,rim=.28,paint=.3,head=.08,tail=.1,drl=.2).get(c,.6);p.inputs['Metallic'].default_value=1 if c in('chrome','rim') else 0
    if c=='paint':p.inputs['Coat Weight'].default_value=1;p.inputs['Coat Roughness'].default_value=.03
    nt=m.node_tree;gm=nt.nodes.new('ShaderNodeNewGeometry');mx=nt.nodes.new('ShaderNodeMixShader');em=nt.nodes.new('ShaderNodeBsdfTransparent');ou=nt.nodes['Material Output'];nt.links.new(gm.outputs['Backfacing'],mx.inputs[0]);nt.links.new(p.outputs[0],mx.inputs[1]);nt.links.new(em.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],ou.inputs[0])
    if c in('int','drv'):at=nt.nodes.new('ShaderNodeVertexColor');at.layer_name='C';nt.links.new(at.outputs[0],p.inputs['Base Color'])
    if c=='glass':
        m2=nt.nodes.new('ShaderNodeMixShader');tr=nt.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.55,.6,.6,1);m2.inputs[0].default_value=.30;nt.links.new(tr.outputs[0],m2.inputs[1]);nt.links.new(p.outputs[0],m2.inputs[2]);nt.links.new(m2.outputs[0],mx.inputs[1])
    MT.append(m)
off=0
for q,k in enumerate(ks):
    b=car(k,lod);V=[];F=[];M_=[]
    for P,m,c,w in b.F:F.append(range(len(V),len(V)+len(P)));V+=P;M_.append(m)
    me=bpy.data.meshes.new(k);me.from_pydata([(x,y,z) for x,y,z in V],[],[list(f) for f in F]);
    for m in MT:me.materials.append(m)
    ca=me.color_attributes.new('C','FLOAT_COLOR','CORNER');ca.data.foreach_set('color',np.array([v for P,m,c,w in b.F for _ in P for v in (*lin(c),1.)],'f4'));me.polygons.foreach_set('material_index',M_);o=bpy.data.objects.new(k,me);sc.collection.objects.link(o)
    import bmesh;bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.0006);bm.to_mesh(me);tri=sum(len(f.verts)-2 for f in bm.faces);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));me.set_sharp_from_angle(angle=math.radians(38));print(k,'tris',tri);o.location.y=-q*2.6
bpy.ops.mesh.primitive_plane_add(size=80);g=bpy.data.materials.new('g');g.use_nodes=True;g.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.10,.10,.11,1);bpy.context.object.data.materials.append(g)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;s=nt.nodes.new('ShaderNodeTexSky')
try:s.sky_type='NISHITA'
except Exception:pass
s.sun_elevation=.7;s.sun_rotation=2.4;nt.links.new(s.outputs[0],nt.nodes['Background'].inputs[0]);nt.nodes['Background'].inputs[1].default_value=.12
sc.render.engine='CYCLES';sc.cycles.samples=24;sc.cycles.use_denoising=True;sc.render.resolution_x=900;sc.render.resolution_y=520;sc.view_settings.view_transform='AgX'
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.lens=42
from mathutils import Vector
for i,(p,t) in enumerate((((4.9,3.6,1.5),(.3,0,.68)),((-4.9,3.6,1.7),(-.3,0,.68)))):
    cam.location=p;cam.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler();sc.render.filepath=f'/tmp/cv{i}.png';bpy.ops.render.render(write_still=True)
