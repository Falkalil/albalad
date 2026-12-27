"""إعادة خبز الخشونة والانسداد الضوئي لواجهات البلد من نفس المجسمات والخامات المصورة"""
import sys,os;sys.argv=[sys.argv[0]]+sys.argv[1:]
src=open('/tmp/bake2s.py').read().split("if __name__=='__main__':")
code=src[0]
exec(compile(code,'bake2','exec'),globals())
def shoot(S,x0,x1,z0,z1,w,h,name,emis=True):
    w//=2 if w>1100 else 1;h//=2 if name!='ros' and w<2400 and h>400 else 1
    if name[0]=='g':w,h=2048,269
    if name[0]=='w':w,h=1024,461
    if name=='ros':w,h=512,512
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.ortho_scale=max(x1-x0,(z1-z0));o=bpy.data.objects.new('c',c);o.location=((x0+x1)/2,-9,(z0+z1)/2);o.rotation_euler=(math.pi/2,0,0);S.collection.objects.link(o);S.camera=o
    S.render.resolution_x=w;S.render.resolution_y=h;S.render.pixel_aspect_x=1;r=(x1-x0)/(z1-z0)/(w/h)
    if r>=1:S.render.pixel_aspect_x=r
    else:S.render.pixel_aspect_y=1/r
    S.render.image_settings.file_format='PNG';S.view_settings.view_transform='Raw'
    for ps in('r','ao'):
        for k,mm in MATS.items():
            N=mm.node_tree.nodes;L=mm.node_tree.links;b=N['Principled BSDF'];o_=[x for x in N if x.type=='OUTPUT_MATERIAL'][0];e=N.new('ShaderNodeEmission')
            if ps=='r':
                v=b.inputs['Roughness'].default_value;e.inputs[0].default_value=(v,v,v,1);d=[x for x in N if x.type=='TEX_IMAGE' and '_diff' in x.image.name]
                if d and os.path.exists(PH+PHOTO[k][0]+'_rough_2k.jpg'):
                    t=N.new('ShaderNodeTexImage');t.image=bpy.data.images.load(PH+PHOTO[k][0]+'_rough_2k.jpg',check_existing=True);t.image.colorspace_settings.name='Non-Color';L.new(d[0].inputs[0].links[0].from_socket,t.inputs[0]);L.new(t.outputs[0],e.inputs[0])
                elif k in('lit','lamp'):e.inputs[0].default_value=(.2,.2,.2,1)
            else:
                a=N.new('ShaderNodeAmbientOcclusion');a.samples=16;a.inputs['Distance'].default_value=.7;bp=[x for x in N if x.type=='BUMP'];
                if bp:L.new(bp[0].outputs[0],a.inputs['Normal'])
                L.new(a.outputs['AO'],e.inputs[0])
            L.new(e.outputs[0],o_.inputs[0])
        S.world.node_tree.nodes['Background'].inputs[1].default_value=0
        S.cycles.samples=5 if ps=='r' else 10;S.cycles.use_denoising=ps=='ao';S.render.filepath=OUT+name+'_'+ps+'.png';bpy.ops.render.render(write_still=True)
exec(compile("if 1:"+src[1],'main','exec'),globals())
