import sys;from cast import *;import prev,char,face
S=prev.scene(1800,1000,14);ids_=list(map(int,sys.argv[2].split(',')));sx=sys.argv[1];age=sys.argv[3] if len(sys.argv)>3 else 'young'
V=body(sx,age,'caucasian',.1);J=joints(V);fs=(wHead[:13380]>.3)[FV].all(1);e=proxy(V,'eyes_low-poly');ei,eu,eF=corner_split(e['fv'].reshape(-1,4),e['fu'].reshape(-1,4),e['uv'])
sp=dict(CAST['red'] if sx=='male' else CAST['abaya']);sp.update(scan=1,beard=0);sp['Vp']=face.shape(V,J,FV,None,wHead,1.) ;sp['Jp']=J;sp['V0']=V;sp['J0']=J
if sx=='female':sp.pop('scan')
im,R=build(sp,V,J,2048);im.save('/tmp/fg.png')
for i,s in enumerate(ids_):
    V1=face.shape_ict(V,J,FV,wHead,s);ids,u,F=corner_split(FV[fs],B['faceUVs'].reshape(-1,4)[fs],B['uvs'].reshape(-1,2));c_,s_=np.cos(.45),np.sin(.45);M=np.array([[c_,0,s_],[0,1,0],[-s_,0,c_]]);o=((i%6)*.2,0,-(i//6)*.27);e=proxy(V1,'eyes_low-poly')
    prev.mesh((V1[ids]-[0,7.2,0])@M.T,F,touv(u,R['skin'],mh=True)*[1,-1]+[0,1],'/tmp/fg.png',off=o);prev.mesh((e['P'][ei]-[0,7.2,0])@M.T,eF,touv(eu,R['eyes'],mh=True)*[1,-1]+[0,1],'/tmp/fg.png',off=o)
prev.cam((.5,-3,-.13),(.5,0,-.135),86);prev.render('/tmp/h1.png')
