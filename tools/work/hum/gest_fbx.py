"""يستخرج هيكل Rocketbox وحركاته إلى /tmp/gest/*.npz  (الرخصة MIT). RB=مجلد نسخة Microsoft-Rocketbox"""
import bpy,sys,os,numpy as np
RB=os.environ.get('RB','/home/claude/rb/r')+'/Assets/';O='/tmp/gest/';os.makedirs(O,exist_ok=True)
def imp(f):
    bpy.ops.wm.read_factory_settings(use_empty=True);bpy.context.scene.render.fps=30;bpy.ops.import_scene.fbx(filepath=f);return next(o for o in bpy.data.objects if o.type=='ARMATURE')
def nm(b):
    n=b.split('Bip01',1)[-1].strip();return n or 'Root'
if __name__=='__main__':
    for g,a in(('m','Male_Adult_01'),('f','Female_Adult_01')):
        A=imp(RB+f'Avatars/Adults/{a}/Export/{a}.fbx');B=[b.name for b in A.data.bones];M=np.array([A.matrix_world@b.matrix_local for b in A.data.bones])
        me=max((o for o in bpy.data.objects if o.type=='MESH'),key=lambda o:len(o.data.vertices));W=np.array([me.matrix_world@v.co for v in me.data.vertices]);w=np.zeros((len(W),len(B)));gn=[q.name for q in me.vertex_groups]
        for v in me.data.vertices:
            for q in v.groups:
                if gn[q.group] in B:w[v.index,B.index(gn[q.group])]=q.weight
        F=[tuple(p.vertices) for p in me.data.polygons];T=np.array([(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]);np.savez(O+g+'_av.npz',B=[nm(b) for b in B],par=[B.index(b.parent.name) if b.parent else -1 for b in A.data.bones],M=M,V=W,w=w,T=T);print(a,len(B),W.min(0),W.max(0),[nm(b) for b in B])
    D=RB+'Animations/all_animations_max_motextr_static/'
    for f in sorted(os.listdir(D)):
        A=imp(D+f);ac=A.animation_data.action if A.animation_data else None;r=ac.frame_range if ac else (0,0);s=bpy.context.scene;L=[]
        for k in range(int(r[0]),int(r[1])+1):s.frame_set(k);L.append([A.matrix_world@b.matrix for b in A.pose.bones])
        L=np.array(L,'f4');np.savez(O+f.split('.')[0]+'.npz',B=[nm(b.name) for b in A.pose.bones],L=L);print(f,L.shape,L[0,:,2,3].max(),flush=True)
