import sys;sys.path.insert(0,'/home/claude/work/hum');import bpy,prev
S=prev.scene(1800,1200,24);k=0
for n in('sedan','suv','pickup'):
    for ry in(0,3.1416):
        b=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=n+'.glb');o=[x for x in bpy.data.objects if x not in b and x.type=='MESH'][0]
        o.rotation_mode='XYZ';o.rotation_euler=(o.rotation_euler[0],0,ry);o.location=((k//2)*1.05,0,-(k%2)*.9);k+=1
prev.cam((1.05,-9,-.2),(1.05,0,-.42),100);prev.render('/tmp/h1.png')
