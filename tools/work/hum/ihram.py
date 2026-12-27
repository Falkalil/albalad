"""حاج بلباس الإحرام: إزار ورداء أبيضان غير مخيطين، ورأس مكشوف، ونعلان"""
import re,sys
src=open('char.py').read()
a="    else:keep|=(bw(['lowerarm']";assert src.count(a)==1
src=src.replace(a,"    elif spec.get('ihram'):keep|=(wTorso>.4)|(wArm>.3)|(wFoot>.3)|((bw(['lowerleg'])>.3)&(V[:,1]<J['foot.L____head'][1]+1.5))\n"+a)
import types;char=types.ModuleType('char');char.__file__='char.py';sys.modules['char']=char;exec(compile(src,'char.py','exec'),char.__dict__)
import cast as C,atlas,numpy as np,json,base64,bpy
from PIL import Image
SP=(0.,0.,1.,1.);char.SPX=atlas.SPX=C.SPX=SP
C.TGT.update(skin=2600,cloth2=1500,hair=900)
SA=dict(ihram=True,sex='male',robe=False,saudi=False,sandal=True,shoes=False,scan=1,talk=0,nf=(12,6,0),cloth=(243,241,235))
CAST=dict(ihram=dict(SA,id=4,fcol=(186,140,110),tone=(.74,.60,.50),skin='skin_middleage_caucasian_male',beard=.5,hair=(52,42,36),weight=.15,height=-.05,prox=[C.brow('eyebrow003'),C.hair('short04',(.75,.68,.62))],mo=('08_03','82_08')))
def grid(fr,ske,V,use,YS,ez,flare,mono,nA,th,extra=0,cw=.42):
    pass
def cloth(V,J):
    S=char.SKE;hd=char;wA,wH=hd.wArm[:13380],hd.wHand[:13380];nF=len(S);NW=12
    nA=48;th=np.linspace(0,2*np.pi,nA,endpoint=False);kk=np.array([.25,.5,.25]);out=[]
    dy=float(S[12][hd.wTorso[:13380]>.8][:,1].mean()-V[:13380][hd.wTorso[:13380]>.8][:,1].mean());J={k:np.array(v)+[0,dy,0] for k,v in J.items()};    leg=(wA+wH)<.2;ny=J['neck01____head'][1];sh=J['upperarm01.L____head'][1];wa=J['spine04____head'][1]+.75;el=J['lowerarm01.L____head'][1]
    def tm(R,n=2):
        for a,b in((0,NW),(NW,nF)):
            w=R[a:b];
            for _ in range(n):w=.25*np.roll(w,1,0)+.5*w+.25*np.roll(w,-1,0)
            R[a:b]=np.maximum(w,R[a:b]) if n else w
        return R
    def build(use,YS,ez,flare,drop,cy,fold,band_=.4,sm=3):
        nH=len(YS);Rf=[];Cf=[]
        for vb in S:
            vv=vb[use];k=(vv[:,1]>cy-1)&(vv[:,1]<cy+1);c=np.array([vv[k][:,0].mean(),vv[k][:,2].mean()]);yg=np.linspace(YS.min()-.1,YS.max()+.1,60);G=np.array([char.hullradius(char.band(vv,y,band_),c,th) for y in yg]);Rf.append([[np.interp(YS[q,a],yg,G[:,a]) for a in range(nA)] for q in range(nH)]);Cf.append(c)
        R=np.array(Rf)+.05;Cf=np.array(Cf);t=np.linspace(0,1,nH)
        for h in range(1,nH):R[:,h]=np.maximum(R[:,h],R[:,h-1]*(1-drop))
        R+=ez*np.clip(t*4,0,1)[None,:,None]+flare*(np.clip((t-.3)/.7,0,1)**1.3)[None,:,None]
        for _ in range(sm):R=np.maximum(R,.25*np.roll(R,1,2)+.5*R+.25*np.roll(R,-1,2))
        R=tm(R);ph=np.arange(nF)/NW
        for f in range(nF):
            z=2*np.pi*ph[f] if f<NW else 0
            R[f]+=fold*((.10*np.sin(5*th+1.1)+.09*np.sin(9*th+.4+.7*np.sin(z))+.05*np.sin(16*th+2)+.03*np.sin(23*th+t[:,None]*3))*(np.clip(t-.08,0,1)[:,None]**.8))
        P=np.array([np.stack([Cf[f][0]+np.sin(th)[None]*R[f],YS+.05*np.sin(4*th+1)[None]*t[:,None],Cf[f][1]+np.cos(th)[None]*R[f]],2) for f in range(nF)])
        return P,R,Cf
    def mesh(P,n):
        nF,nH,nA_=P.shape[:3];P=np.concatenate([P,P[:,:,:1]],2);m=nA_+1;F=np.array([[h*m+a,(h+1)*m+a,(h+1)*m+a+1,h*m+a+1] for h in range(nH-1) for a in range(m-1)]);u=np.stack([np.tile(np.linspace(0,1,m),nH),np.repeat(np.linspace(0,1,nH),m)],1);return dict(n=n,P=P[0].reshape(-1,3),frames=P.reshape(nF,-1,3),F=F,uv=u,part='cloth2',dec=1,W=None)
    t=np.linspace(0,1,18)[:,None];YS=np.repeat(wa+(1.55-wa)*t**.95,nA,1);P,_,_=build(leg,YS,.16,.30,.012,wa-1,1.);
    # لفة الإزار عند الخصر
    P[:,0]=P[:,0]*1.;out.append(mesh(P,'izar'))
    top=ny+.12;side=np.abs(np.sin(th))**1.5;bot=(wa-2.3)*(1-side)+(el-.75)*side
    q=np.linspace(0,1,20);q=np.where(q<.35,q*.62,.217+(q-.35)/.65*.783)[:,None];YS=top+(bot[None]-top)*q
    use=(wH<.2)&(hd.bw(['lowerarm'])[:13380]<.35)&(hd.wHead[:13380]<.3);P2,R2,C2=build(use,YS,.05,.10,.004,sh-1.5,.75,.22,2);out.append(mesh(P2,'rida'))
    # الطرف الملقى على الكتف الأيسر
    ns,nw=26,6;fr=[]
    for f in range(nF):
        rows=[]
        for i in range(ns):
            s=i/(ns-1);A=-1.15+(1.35+1.75)*s;yc=np.interp(s,[0,.55,.72,1],[wa+.4,sh+.2,sh+.45,wa+2.2])
            r=[]
            for j in range(nw):
                w=(j/(nw-1)-.5)*2;a=A+w*.30*(1-.4*s);y=yc-w*1.35*(1-.45*np.exp(-((s-.65)/.2)**2));y=min(y,top-.12);ia=(a%(2*np.pi))/(2*np.pi)*nA;i0=int(ia)%nA;fa=ia-int(ia)
                rr=[np.interp(-y,-YS[:,k],R2[f][:,k]) for k in(i0,(i0+1)%nA)];R_=rr[0]*(1-fa)+rr[1]*fa+.13+.05*np.sin(j*2.4+s*5);r.append([C2[f][0]+np.sin(a)*R_,y,C2[f][1]+np.cos(a)*R_])
            rows.append(r)
        fr.append(rows)
    P3=np.array(fr);F=np.array([[a*nw+b,a*nw+b+1,(a+1)*nw+b+1,(a+1)*nw+b] for a in range(ns-1) for b in range(nw-1)]);F=F[:,::-1];uv=np.stack([np.repeat(np.linspace(.1,.8,ns),nw),np.tile(np.linspace(.1,.9,nw),ns)],1);out.append(dict(n='end',P=P3[0].reshape(-1,3),frames=P3.reshape(nF,-1,3),F=F,uv=uv,part='cloth2',dec=1,W=None));return out
if __name__=='__main__':
    bpy.ops.wm.read_factory_settings(use_empty=True);n='ihram';sp=dict(CAST[n],nwalk=12);sp['extra']=[]
    parts,V,J=char.make(sp,None);INFO=char.INFO;parts+=cloth(V,J);sp['robe']=True;im,R=atlas.build(sp,V,J,1536);k=1.5;x,y,w,h,_=R['eyes'];e=im.crop([int(v*k) for v in(x,y,x+w,y+h)]);im.paste(e.resize((106,114)),(926,651));R['eyes']=(617.5,434,70.5,76,None);R['cloth2']=(706,412,300,280,None)
    im.save('/tmp/ih.png');import cv2
    g=np.asarray(im.convert('L'),'f4');g=g-cv2.GaussianBlur(g,(0,0),8);g=cv2.resize(g,(768,768),interpolation=cv2.INTER_AREA);gx=cv2.Sobel(g,cv2.CV_32F,1,0)*.35;gy=cv2.Sobel(g,cv2.CV_32F,0,1)*.35;nm=np.stack([np.clip(128-gx,90,166),np.clip(128+gy,90,166),np.full_like(g,222)],2);Image.fromarray(nm.astype('u1')).save('/tmp/ih_n.webp',quality=86)
    im.convert('RGB').save('/tmp/ih.webp',quality=86)
    PP=[];UU=[];FF=[];base=0
    for q in parts:
        uv=atlas.touv(q['uv'],R[q['part']],mh=q['part'] not in('cloth','cloth2','leather','strap'));P=q['frames'][0];Fq=q['F']
        if q.get('raw'):tri=np.concatenate([Fq[:,[0,1,2]],Fq[:,[0,2,3]]]);Q,U,Ft,pf=P,uv,tri,q['frames']
        else:Q,U,Ft,tri=C.decim(P,Fq,uv,C.TGT[q['part']]);I,wt=C.bind(Q,P,tri);pf=(q['frames'][:,I]*wt[None,:,:,None]).sum(2)
        print(q['n'],len(Ft));PP.append(pf);UU.append(U);FF.append(Ft+base);base+=len(Q)
    P=np.concatenate(PP,1)*.1;U=np.concatenate(UU);Fc=np.concatenate(FF);lo=P.min((0,1));hi=P.max((0,1));q=np.round((P-lo)/(hi-lo)*65535).astype('<u2');b=lambda a:base64.b64encode(a.tobytes()).decode()
    json.dump(dict(rb=1,ci=[[c['n'],float(c['T']),float(c['stride'])] for c in INFO],n=len(INFO),v=P.shape[1],f=P.shape[0],t=len(Fc),lo=lo.tolist(),hi=hi.tolist(),stride=float(INFO[0]['stride']),h=float(P[-1][:,1].max()),pos=b(q),uv=b(np.round(np.clip(U,0,1)*65535).astype('<u2')),idx=b(Fc.astype('<u2'))),open('out/ihram.json','w'));print(P.shape,lo,hi,len(Fc),INFO)
    # صورة فحص
    np.savez('/tmp/ih.npz',P=P,F=Fc,U=U)
