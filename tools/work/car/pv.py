import sys;sys.path.insert(0,'../hum');import prev,bpy,numpy as np
S=prev.scene(1500,820,24);COL=[(.62,.63,.65),(.015,.018,.022),(.02,.02,.022),(.7,.7,.72),(.9,.9,.88),(.35,.01,.01),(.018,.018,.02),(.55,.56,.58),(.85,.85,.82)]
from mathutils import Matrix
for k,(n,x,y,r) in enumerate((('sedan',0,0,.6),('suv',5.2,.3,.6),('sedan',.3,5.6,3.6),('suv',5.8,5.9,3.7))):
    d=np.load(n+'.npz');P,C=d['P'],d['C'];m=bpy.data.meshes.new('m');m.from_pydata(P.tolist(),[],[[i,i+1,i+2] for i in range(0,len(P),3)]);m.normals_split_custom_set(d['N'].tolist())
    for i,c in enumerate(COL):
        M=bpy.data.materials.new('x');M.use_nodes=True;b=M.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*(c if i or k%2==0 else (.75,.75,.73)),1);b.inputs['Roughness'].default_value=[.22,.05,.6,.2,.1,.15,.85,.3,.5][i];b.inputs['Metallic'].default_value=[.3 if k%2==0 else 0,0,0,1,0,0,0,.9,0][i];m.materials.append(M)
    m.polygons.foreach_set('material_index',C[::3].astype(int));o=bpy.data.objects.new('m',m);o.matrix_world=Matrix.Translation((x,y,0))@Matrix.Rotation(-r,4,'Z');S.collection.objects.link(o)
prev.mesh(np.array([[-400,0,-400],[400,0,-400],[400,0,400],[-400,0,400]]),[[0,1,2,3]],col=(.12,.12,.12,1));prev.cam((3,-9.5,3.0),(3,1.6,.6),40);prev.render('/tmp/c1.png')
