import os,json,base64,sys,io;from atlas import *;import bpy
brow=lambda k='eyebrow002',bg=(56,43,34):dict(f='eyebrows_'+k,part='brow',tex='eyebrows_'+k+'.png',at=(400,812,90),mask=True,bg=bg)
shoe=lambda n,t=None:dict(f='shoes_shoes0%d'%n,part='shoe',tex='outfit_shoes0%d.jpg'%n,at=(214,904,118),tint=t)
hair=lambda n,t=(.35,.3,.28):dict(f='hair_'+n,part='hair',tex='hair_'+n+'.png',at=(496,710,310),mask=True,bg=(22,17,14),tint=t)
cl=lambda n,t=None:dict(f='outfit_'+n,part='suit',tex='outfit_'+n+'.jpg',at=(496,0,512),tint=t)
M=dict(sex='male',robe=True,skin='skin_young_caucasian_male',tone=(.84,.72,.62),shoes=True);F=dict(sex='female',robe=True,skin='skin_young_caucasian_female',tone=(.92,.82,.74),cloth=(24,24,28),dcol='same',drape='hijab',ease=.45,flare=.6,sleeve=.35,hem=.4,shoes=True)
SA=dict(M,saudi=True,sandal=True,shoes=False,flare=.07,ease=.34,fold=.25,hem=1.05)
CAST=dict(
 hero=dict(SA,scan=0.8,fcol=(198, 150, 120),age='old',drape='tri',agal=True,elder=True,stoop=3,beard=.55,hair=(206,200,190),weight=.12,skin='skin_old_caucasian_male',tone=(.86,.70,.585),cloth=(240,230,213),prox=[brow('eyebrow004',(172,166,158))],hq=1,nf=(24,12,16),talk=0,mo=('07_01','82_08','35_18')),
 red=dict(SA,id=4,scan=1,fcol=(186,140,110),drape='tri',agal=True,beard=.8,hair=(34,25,20),weight=.35,height=-.15,tone=(.80,.67,.56),prox=[brow('eyebrow003')],mo=('08_03','82_08','18_08')),
 white=dict(SA,id=1,scan=1,fcol=(204,160,132),drape='tri',agal=True,dcol='white',beard=.5,hair=(34,25,20),weight=.1,height=.25,skin='skin_middleage_caucasian_male',cloth=(238,235,228),prox=[brow()],mo=('35_03','77_02','19_08')),
 old=dict(SA,id=9,scan=1,fcol=(188,142,114),age='old',drape='tri',agal=False,dcol='white',beard=.9,hair=(196,191,184),weight=.3,height=-.3,skin='skin_old_caucasian_male',tone=(.86,.72,.6),prox=[brow('eyebrow004',(150,145,140))],stoop=5,mo=('37_01','82_08','19_08')),
 bare=dict(SA,id=2,scan=1,fcol=(172,126,98),cap=True,mo=('16_15','77_02','18_08'),beard=.72,hair=(30,22,18),weight=-.2,cloth=(196,184,162),tone=(.78,.64,.53),prox=[brow()]),
 youth=dict(SA,id=11,scan=1,fcol=(200,154,124),mo=('07_01','82_08','19_08'),beard=.35,hair=(26,19,15),weight=-.35,height=.35,cloth=(243,241,236),tone=(.86,.72,.62),prox=[brow('eyebrow003'),hair('short01')]),
 sheikh=dict(SA,id=12,ida=1.2,scan=1,fcol=(192,146,116),drape='tri',agal=False,beard=1.,hair=(44,32,25),weight=.75,height=.05,skin='skin_middleage_caucasian_male',tone=(.82,.69,.58),cloth=(226,220,206),prox=[brow('eyebrow006')],mo=('08_01','82_08','18_08')),
 afri=dict(SA,id=6,ida=.6,eth='african',cap=True,mo=('07_06','77_02','18_08'),beard=.3,hair=(18,15,13),weight=.05,height=.2,cloth=(206,214,220),skin='skin_middleage_african_male',tone=(.95,.92,.9),prox=[brow()]),
 boy=dict(SA,mo=('35_02','82_08','19_08'),age='child',id=5,idk=.5,height=.3,cloth=(240,238,232),prox=[brow('eyebrow005'),hair('short04')]),
 abaya=dict(F,id=3,idk=.75,mo=('49_01','77_02','18_08'),prox=[brow('eyebrow005'),shoe(2,(.3,.3,.3))]),
 niqab=dict(F,mo=('16_16','82_08','19_08'),niqab=True,weight=.35,height=-.2,ease=.6,prox=[brow('eyebrow005'),shoe(2,(.3,.3,.3))]),
 taupe=dict(F,id=7,idk=.75,skin='skin_middleage_caucasian_female',mo=('08_01','77_02','19_08'),cloth=(104,92,80),dcol=(88,77,66),height=.2,prox=[brow('eyebrow005'),shoe(2,(.5,.45,.4))]),
 mama=dict(F,id=10,idk=.75,age='old',skin='skin_middleage_caucasian_female',tone=(.86,.74,.64),weight=.5,height=-.35,mo=('37_01','82_08','19_08'),cloth=(30,32,44),dcol=(36,38,52),prox=[brow('eyebrow005'),shoe(2,(.3,.3,.3))]),
 afriw=dict(F,id=8,idk=.6,eth='african',skin='skin_young_african_female',tone=(.95,.92,.9),mo=('49_01','77_02','18_08'),cloth=(70,42,50),dcol=(92,58,62),height=.1,prox=[brow('eyebrow005'),shoe(2,(.4,.35,.3))]),
 work=dict(id=8,scan=1,fcol=(196,160,136),mo=('07_06','82_08','18_08'),sex='male',robe=False,skin='skin_middleage_caucasian_male',tone=(.62,.47,.37),beard=.35,hair=(22,17,14),weight=-.3,height=-.35,shoes=True,prox=[cl('male_worksuit01'),brow(),shoe(1),hair('short02')]),
 casual=dict(short=True,id=5,scan=1,fcol=(176,132,104),mo=('35_01','77_02','19_08'),sex='male',robe=False,skin='skin_young_caucasian_male',tone=(.70,.55,.45),beard=.6,hair=(22,17,14),shoes=True,prox=[dict(cl('male_casualsuit06'),tex='outfit_plain06.jpg'),brow(),shoe(2),hair('short04')]),
 clerk=dict(id=3,ida=1.2,scan=1,fcol=(192,148,118),mo=('07_01','82_08','19_08'),sex='male',robe=False,skin='skin_middleage_caucasian_male',tone=(.76,.61,.5),beard=.45,hair=(30,24,20),weight=.4,shoes=True,prox=[cl('male_casualsuit03'),brow('eyebrow006'),shoe(2),hair('short03')]),
 kid=dict(id=6,idk=.5,age='child',mo=('35_02','82_08','19_08'),sex='male',robe=False,skin='skin_young_caucasian_male',tone=(.86,.73,.62),hair=(22,17,14),shoes=True,prox=[cl('male_casualsuit05'),brow('eyebrow005'),shoe(2),hair('short04')]))
NW=16;FR=[(i/NW,1) for i in range(NW)]+[(0.,0.)]
TGT=dict(skin=1700,cloth=1000,cloth2=1900,drape=1100,shoe=260,hair=420,suit=1300,brow=60,eyes=100,dark=336)
HQ=dict(skin=9000,strand=99999,gold=999,cloth=4200,cloth2=6200,drape=9000,shoe=1000,brow=200,eyes=172,dark=336)
def decim(P,F,uv,target):
    tri=np.concatenate([F[:,[0,1,2]],F[:,[0,2,3]]]) if F.shape[1]==4 else F
    m=bpy.data.meshes.new('d')
    # دمج رؤوس الدرزات قبل التبسيط
    k=np.round(P,4);u,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True);inv=inv.ravel();T3=inv[tri];ok=(T3[:,0]!=T3[:,1])&(T3[:,1]!=T3[:,2])&(T3[:,0]!=T3[:,2]);tri=tri[ok];T3=T3[ok]
    m.from_pydata(P[ix].tolist(),[],T3.tolist());l=m.uv_layers.new();
    assert len(m.polygons)==len(T3);l.data.foreach_set('uv',uv[tri].ravel())
    o=bpy.data.objects.new('d',m);bpy.context.scene.collection.objects.link(o)
    if len(T3)>target:
        d=o.modifiers.new('d','DECIMATE');d.ratio=target/len(T3);d.use_collapse_triangulate=True
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh();n=len(e.vertices);Q=np.empty(n*3);e.vertices.foreach_get('co',Q);Q=Q.reshape(-1,3);nt=len(e.loops);li=np.empty(nt,int);e.loops.foreach_get('vertex_index',li);U=np.empty(nt*2);e.uv_layers[0].data.foreach_get('uv',U);U=U.reshape(-1,2)
    key=np.c_[li,np.round(U*2048).astype(int)];ku,kx,ki=np.unique(key,axis=0,return_index=True,return_inverse=True);bpy.data.objects.remove(o)
    return Q[li[kx]],U[kx],ki.reshape(-1,3),tri
def bind(Q,P,tri):
    from mathutils.bvhtree import BVHTree;from mathutils import Vector
    t=BVHTree.FromPolygons([Vector(p) for p in P],[tuple(map(int,x)) for x in tri]);I=np.zeros((len(Q),3),int);Wt=np.zeros((len(Q),3))
    for i,q in enumerate(Q):
        l,n,f,d=t.find_nearest(Vector(q));a,b,c=P[tri[f]];l=np.array(l);v0,v1,v2=b-a,c-a,l-a;d00,d01,d11,d20,d21=v0@v0,v0@v1,v1@v1,v2@v0,v2@v1;de=d00*d11-d01*d01 or 1e-12;v=(d11*d20-d01*d21)/de;w=(d00*d21-d01*d20)/de;I[i]=tri[f];Wt[i]=[1-v-w,v,w]
    return I,Wt
if __name__=='__main__':
    os.makedirs('out',exist_ok=True);only=sys.argv[1:] or list(CAST);bpy.ops.wm.read_factory_settings(use_empty=True)
    for n in only:
        sp=CAST[n];sp=dict(sp,nwalk=NW,weight=sp.get('weight',0));sp['extra']=[e for e in sp.get('extra',()) if e[0] in TM['targets']];sp.setdefault('nf',(16,8,12));sp.setdefault('talk',(200,1400));sp['scan']=sp.get('scan');NW=sp['nf'][0];parts,V,J=make(sp,None);import char;INFO=char.INFO
        if sp['robe']:import sim,char;sim.BODY=char.SKE;sim.HEAD0=V[:13380][char.wHead[:13380]>.6];parts=sim.clothe(parts,J,V,INFO,tri_=sp.get('drape')=='tri',hq=bool(sp.get('hq')),agal=bool(sp.get('agal')),saudi=bool(sp.get('saudi')))
        S=3072 if sp.get('hq') else 1536;im,R=build(sp,V,J,S);im.save(f'out/{n}.jpg',quality=88 if sp.get('hq') else 80)
        if sp.get('hq') and 'bump' in sp:
            bb=sp['bump'];Lb=bb.shape[0];bb=bb[int(SPX[1]*Lb):int(SPX[3]*Lb),int(SPX[0]*Lb):int(SPX[2]*Lb)];bi=Image.new('L',(1536,1536),128);bi.paste(Image.fromarray(np.clip(128+bb*110,0,255).astype('u1')).resize((720,1200),Image.LANCZOS),(0,0));bi.save(f'out/{n}_b.jpg',quality=85)
        for lod in((0,) if sp.get('hq') else (0,1)):
            PP=[];UU=[];FF=[];base=0;RG=None
            if any(q.get('rigid') for q in parts):
                import char;hd=char.wHead[:13380]>.6;B_=char.SKE[:,hd];A0=B_[NW]-B_[NW].mean(0);RT=[]
                for x in B_:
                    U_,_,Vt=np.linalg.svd(A0.T@(x-x.mean(0)));r_=(U_@np.diag([1,1,np.sign(np.linalg.det(U_@Vt))])@Vt).T;RT.append(np.c_[r_,(x.mean(0)-r_@B_[NW].mean(0))*.1])
                RT=np.array(RT);parts=[q for q in parts if not q.get('rigid')]+[q for q in parts if q.get('rigid')];RP=[];RN=[]
            for q in parts:
                if q.get('rigid'):
                    P=q['P'] if q.get('HB') else q['frames'][NW];nn=q.get('NN');nn=nn if nn is not None else normals(P,q['F']);tri=np.concatenate([q['F'][:,[0,1,2]],q['F'][:,[0,2,3]]]);tri=tri[(tri[:,0]!=tri[:,2])&(tri[:,2]!=tri[:,1])&(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])];RP.append(P*.1);RN.append(nn);UU.append(touv(q['uv'],R[q['part']]));FF.append(tri+base);base+=len(P);continue
                uv=touv(q['uv'],R[q['part']],mh=q['part'] not in('cloth','cloth2','drape','dark','strand','gold','pocket','placket','btn','cuff','leather','strap'));P=q['frames'][0];Fq=q['F']
                if q.get('raw'):
                    tri=np.concatenate([Fq[:,[0,1,2]],Fq[:,[0,2,3]]]);tri=tri[(tri[:,0]!=tri[:,1])&(tri[:,1]!=tri[:,2])&(tri[:,0]!=tri[:,2])];Q,U,Ft,pf=P,uv,tri,q['frames']
                else:Q,U,Ft,tri=decim(P,Fq,uv,int((HQ if sp.get('hq') else TGT)[q['part']]*(.24 if lod else 1)));I,wt=bind(Q,P,tri);pf=(q['frames'][:,I]*wt[None,:,:,None]).sum(2)
                PP.append(pf);UU.append(U);FF.append(Ft+base);base+=len(Q)
            P=np.concatenate(PP,1)*.1;SF=[k*c['n']//m+o for o,c,m in zip(np.cumsum([0]+[c['n'] for c in INFO]),INFO,[max(1,c['n']//2) for c in INFO]) for k in range(m)] if lod else list(range(len(P)));P=P[SF];U=np.concatenate(UU);Fc=np.concatenate(FF);
            ft=parts[0]
            # طول الخطوة من سرعة القدم الثابتة
            gz=[0,0];
            stride=INFO[0]['stride'];lo=P.min((0,1));hi=P.max((0,1));q=np.round((P-lo)/(hi-lo)*65535).astype('<u2')
            rg={}
            if any(q.get('rigid') for q in parts):RP=np.concatenate(RP);RN=np.concatenate(RN);rl=RP.min(0);rh=RP.max(0);rg=dict(rv=len(RP),rlo=rl.round(4).tolist(),rhi=rh.round(4).tolist(),rpos=base64.b64encode(np.round((RP-rl)/(rh-rl)*65535).astype('<u2').tobytes()).decode(),rn=base64.b64encode(np.round(np.clip(RN,-1,1)*127).astype('i1').tobytes()).decode(),rt=np.round(RT.reshape(-1),5).tolist())
            json.dump(dict(**rg,ci=[[max(1,c['n']//2) if lod else c['n'],round(c['T'],3),round(c['stride'],3)] for c in INFO],n=n,v=P.shape[1],f=P.shape[0],t=len(Fc),lo=lo.round(4).tolist(),hi=hi.round(4).tolist(),stride=round(float(stride),3),h=round(float(P[-1][:,1].max()),3),pos=base64.b64encode(q.tobytes()).decode(),uv=base64.b64encode(np.round(np.clip(U,0,1)*65535).astype('<u2').tobytes()).decode(),idx=base64.b64encode(Fc.astype('<u2').tobytes()).decode()),open(f'out/{n}{"_l" if lod else ""}.json','w'));print(n,P.shape,len(Fc),'stride',round(stride,2),os.path.getsize(f'out/{n}.json')//1024,os.path.getsize(f'out/{n}.jpg')//1024,flush=True)
