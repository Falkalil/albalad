import sys;sys.path.insert(0,'/home/claude/work/hum');import numpy as np,cv2
from info import load;from face import rast
from PIL import Image
for n in('sedan','suv','pickup'):
    P,N,U,F,c,r,nm,node,m=load(n+'.glb');S=1024;v,k=rast((U*S)[F],np.concatenate([P,N],1)[F],S,S);np.savez(n+'_r.npz',v=v,k=k);C=np.array(c.resize((S,S),Image.LANCZOS),float);R=np.array(r.resize((S,S)),float)
    X,Y,Z=v[...,0],v[...,1],v[...,2];nx,ny,nz=v[...,3],v[...,4],v[...,5];f=k
    def s(t,q):q=q&f;print(' ',t,q.sum(),C[q].mean(0).round(),C[q].std(0).round(),'rough',R[q].mean(0).round())
    print(n)
    if n=='sedan':s('side',(abs(X)>.36)&(abs(Y)<.05)&(abs(Z)<.3));s('hood',(ny>.9)&(Z>.5)&(Z<.8));s('glass',(abs(X)<.2)&(Z>.2)&(Z<.45)&(ny>.3)&(Y>.15));s('sideglass',(abs(nx)>.7)&(Y>.16)&(Y<.24)&(abs(Z)<.2));s('rear',(nz<-.8)&(abs(X)<.2)&(Y<.0));s('grille',(nz>.7)&(abs(X)<.18)&(abs(X)>.03)&(Y>-.02)&(Y<.05))
    if n=='suv':s('side',(abs(X)>.36)&(abs(Y-.05)<.05)&(abs(Z)<.3));s('hood',(ny>.9)&(Z>.5)&(Z<.8));s('glass',(abs(X)<.2)&(Z>.2)&(Z<.5)&(ny>.3)&(Y>.18)&(Y<.33));s('sideglass',(abs(nx)>.7)&(Y>.2)&(Y<.3)&(abs(Z)<.2));s('rear',(nz<-.8)&(abs(X)<.2)&(Y<.1));s('roof',(ny>.95)&(Y>.33));s('grille',(nz>.7)&(abs(X)<.18)&(Y>.02)&(Y<.10))
    if n=='pickup':s('side',(abs(X)>.33)&(abs(Y-.0)<.05)&(abs(Z)<.3));s('hood',(ny>.9)&(Z>.5)&(Z<.8));s('glass',(abs(X)<.2)&(Z>.0)&(Z<.5)&(ny>.2)&(Y>.18)&(Y<.33));s('roof',(ny>.95)&(Y>.33))
    # منظر أمامي وخلفي إحداثي
    for sg in(1,-1):
        im=np.zeros((520,900,3),'u1')+90;q=(nz*sg>.25)&f&(Z*sg>.5);px=((X[q]*sg+.45)*1000).astype(int).clip(0,899);py=((.33-Y[q])*780).astype(int).clip(0,519);im[py,px]=C[q];im=cv2.dilate(im,np.ones((3,3)));
        for y in np.arange(-.3,.33,.1):cv2.putText(im,f'{y:.1f}',(0,int((.33-y)*780)),0,.45,(255,0,0));cv2.line(im,(0,int((.33-y)*780)),(14,int((.33-y)*780)),(255,0,0))
        for x in np.arange(-.4,.41,.1):cv2.putText(im,f'{x*sg:.1f}',(int((x+.45)*1000),515),0,.45,(255,255,0))
        Image.fromarray(im).save(f'{n}_{"f" if sg>0 else "b"}.png')
W=Image.new('RGB',(1800,1560))
for i,n in enumerate(('sedan','suv','pickup')):W.paste(Image.open(n+'_f.png'),(0,i*520));W.paste(Image.open(n+'_b.png'),(900,i*520))
W.save('/tmp/h1.png')
