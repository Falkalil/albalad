from PIL import Image
import numpy as np,cv2
A=Image.new('RGBA',(2048,2048),(0,0,0,0))
for k,p in(('a',(0,0)),('b',(1024,0)),('c',(0,1024)),('d',(1024,1024))):A.paste(Image.open(k+'.png').convert('RGBA'),p)
a=np.asarray(A).copy();m=(a[...,3]>8).astype('u1');rgb=a[...,:3].copy()
for _ in range(5):
    w=cv2.blur(m.astype('f4'),(9,9));b=cv2.blur((rgb*m[...,None]).astype('f4'),(9,9))/np.maximum(w,1e-4)[...,None];n=(w>0)&(m==0);rgb[n]=b[n].astype('u1');m[n]=1
rgb[m==0]=(40,60,25);a[...,:3]=rgb;Image.fromarray(a).save('/home/claude/work/b5/t/veg.webp',quality=86,method=6,exact=True)
