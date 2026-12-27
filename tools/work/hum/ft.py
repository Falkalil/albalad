import sys;from cast import *;import prev,char
n=sys.argv[1];sp=dict(CAST[n]);sp['scan']=float(sys.argv[2]) if len(sys.argv)>2 else sp['scan'];sp.setdefault('nf',(16,1,0));V=body(sp['sex'],sp.get('age','young'),'caucasian',sp.get('weight',0),'averagemuscle',sp.get('height',0));J=joints(V)
import face;V1=face.shape(V,J,FV,None,wHead,sp['scan']);J1=joints(V1);sp['V0']=V1;sp['J0']=J1;im,R=build(sp,V1,J1,3072);im.save('/tmp/ft.png');fs=(wHead[:13380]>.3)[FV].all(1);S=prev.scene(1500,760,24)
e=proxy(V1,'eyes_low-poly');ei,eu,eF=corner_split(e['fv'].reshape(-1,4),e['fu'].reshape(-1,4),e['uv'])
ids,u,F=corner_split(FV[fs],B['faceUVs'].reshape(-1,4)[fs],B['uvs'].reshape(-1,2))
for i,ry in enumerate((0,.7,1.5)):
    c,s=np.cos(ry),np.sin(ry);M=np.array([[c,0,s],[0,1,0],[-s,0,c]])
    prev.mesh((V1[ids]-[0,7.2,0])@M.T,F,touv(u,R['skin'],mh=True)*[1,-1]+[0,1],'/tmp/ft.png',off=(i*.24,0,0));prev.mesh((e['P'][ei]-[0,7.2,0])@M.T,eF,touv(eu,R['eyes'],mh=True)*[1,-1]+[0,1],'/tmp/ft.png',off=(i*.24,0,0))
prev.cam((.24,-1.6,.02),(.24,0,-.005),75);prev.render('/tmp/h1.png')
