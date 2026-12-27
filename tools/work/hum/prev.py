import bpy,numpy as np,sys,math
def scene(w=900,h=700,s=24):
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=s;S.cycles.use_denoising=True;S.render.resolution_x=w;S.render.resolution_y=h;S.view_settings.view_transform='AgX'
    W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(.75,.85,1,1);W.node_tree.nodes['Background'].inputs[1].default_value=.9
    l=bpy.data.lights.new('s','SUN');l.energy=3.5;l.angle=.03;l.color=(1,.94,.85);o=bpy.data.objects.new('s',l);o.rotation_euler=(.8,.3,.7);S.collection.objects.link(o);return S
def mesh(P,F,uv=None,img=None,col=(.8,.8,.8,1),off=(0,0,0)):
    m=bpy.data.meshes.new('m');Q=np.stack([P[:,0],-P[:,2],P[:,1]],1)*.1+np.array(off);m.from_pydata(Q.tolist(),[],[list(map(int,f)) for f in F]);o=bpy.data.objects.new('m',m);bpy.context.scene.collection.objects.link(o)
    for p in m.polygons:p.use_smooth=True
    M=bpy.data.materials.new('m');M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.75;b.inputs['Base Color'].default_value=col
    if img is not None:
        l=m.uv_layers.new();l.data.foreach_set('uv',np.stack([uv[np.array(F).ravel(),0],uv[np.array(F).ravel(),1]],1).ravel());t=M.node_tree.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(img,check_existing=True);M.node_tree.links.new(t.outputs[0],b.inputs['Base Color'])
    m.materials.append(M);return o
def cam(loc,at,lens=50):
    from mathutils import Vector
    c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);o.location=loc;o.rotation_euler=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler();bpy.context.scene.collection.objects.link(o);bpy.context.scene.camera=o
def render(f):
    bpy.context.scene.render.filepath=f;bpy.ops.render.render(write_still=True)
