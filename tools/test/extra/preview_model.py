import os;ROOT=os.path.abspath(__file__).split('/tools/test/')[0]
# pvl.py names out : معاينة نماذج json
import sys;sys.path.insert(0,'/home/claude/work/lm')
import bpy,json,base64,numpy as np,math
from mathutils import Vector
J=json.load(open(sys.argv[3] if len(sys.argv)>3 else ROOT+'/t/lm_era.json'));ks=sys.argv[1].split(',');bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
mt=bpy.data.materials.new('m');mt.use_nodes=True;n=mt.node_tree;b=n.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=.8;a=n.nodes.new('ShaderNodeVertexColor');a.layer_name='C';n.links.new(a.outputs[0],b.inputs['Base Color'])
X=0;H=0
for k in ks:
    parts=[(k,0,0,0,0)] if k!='camel' and k!='camelS' else [('cbody',0,0,0,0),('shug' if k=='camelS' else 'cload',0,0,0,0)]+[(f,x,s*.17,z,an) for s in(-1,1) for f,x,z,an in(('lfu',.44,1.24,.25*s),('lbu',-.50,1.26,-.25*s))]+[('lfl',.44+.60*math.sin(.25*s)*-1,s*.17,1.24-.60*math.cos(.25),0) for s in(-1,1)]+[('lfl',-.50+.62*math.sin(.25*s),s*.17,1.26-.62*math.cos(.25),0) for s in(-1,1)]
    lo=np.min([J[p[0]]['lo'] for p in parts],0);hi=np.max([J[p[0]]['hi'] for p in parts],0);w=max(hi[0]-lo[0],hi[2]-lo[2]);X+=w*.55
    for p,px,py,pz,an in parts:
        d=J[p]
        for g in d['g']:
            q=lambda s,t:np.frombuffer(base64.b64decode(g[s]),t);P=q('p','<u2').reshape(-1,3)/65535*(np.array(d['hi'])-d['lo'])+d['lo'];C=(q('c','u1').reshape(-1,3)/255.)**2;I=q('i','<u4' if g['w'] else '<u2').reshape(-1,3);P=np.stack([P[:,0],-P[:,2],P[:,1]],1);c,s=math.cos(an),math.sin(an);P=np.stack([P[:,0]*c+P[:,2]*s+px,P[:,1]+py,-P[:,0]*s+P[:,2]*c+pz],1);t=.6;P=np.stack([P[:,0]*math.cos(t)-P[:,1]*math.sin(t)+X,P[:,0]*math.sin(t)+P[:,1]*math.cos(t),P[:,2]],1)
            m=bpy.data.meshes.new('x');m.from_pydata(P.tolist(),[],I.tolist());cl=m.color_attributes.new('C','FLOAT_COLOR','POINT');cl.data.foreach_set('color',np.c_[C,np.ones(len(C))].ravel().astype('f4'));m.materials.append(mt);o=bpy.data.objects.new('x',m);sc.collection.objects.link(o);m.polygons.foreach_set('use_smooth',[True]*len(m.polygons));m.normals_split_custom_set_from_vertices((lambda N:np.stack([N[:,0]*math.cos(t)+N[:,2]*math.sin(t),N[:,0]*math.sin(t)-N[:,2]*math.cos(t),N[:,1]],1))(q('n','i1').reshape(-1,3)/127.).tolist())
    X+=w*.55;H=max(H,hi[1])
c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=X*1.02;co=bpy.data.objects.new('c',c);co.location=(X/2,-30,H/2+8);co.rotation_euler=(math.pi/2-.26,0,0);sc.collection.objects.link(co);sc.camera=co
s=bpy.data.lights.new('s','SUN');s.energy=3;so=bpy.data.objects.new('s',s);so.rotation_euler=(.7,.5,0);sc.collection.objects.link(so);w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.5,.55,.6,1)
sc.render.engine='CYCLES';sc.cycles.samples=20;sc.render.resolution_x=1400;sc.render.resolution_y=int(1400*min(.8,(H+1.4)/X));sc.view_settings.view_transform='Standard';sc.render.filepath=sys.argv[2];bpy.ops.render.render(write_still=True)
