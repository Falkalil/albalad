import cv2,numpy as np,json,re,subprocess,math
S=1.0 # م/بكسل
X0,X1,Y0,Y1=-1120,1330,-1040,990
W,H=int((X1-X0)/S),int((Y1-Y0)/S)
out=np.zeros((H,W,3),np.uint8);have=np.zeros((H,W),bool)
def loc(la,lo):return((lo-39.1876)*103590,(la-21.4855)*110700)
mpp=156543.03392*math.cos(math.radians(21.4855))/2**17
shots=[('ne',21.489836,39.193779),('nw',21.489836,39.183063),('se',21.480631,39.193779),('sw',21.480631,39.183061)]
im={n:cv2.imread(n+'.jpg') for n,_,_ in shots}
h,w=im['nw'].shape[:2];k=1920/w;print(w,h,k)
yy,xx=np.mgrid[0:H,0:W];wx=X0+xx*S;wy=Y1-yy*S
ox=oy=0
for n,la,lo in shots:
    cx,cy=loc(la,lo);sx=(960+(wx-cx)/mpp)/k; sy=((55+992)/2-(wy-cy)/mpp)/k
    ok=(sx>2)&(sx<w-36)&(sy>46)&(sy<h-14)&~((sx<281)&(sy<388))&~((sx<80)&(sy>h-34))
    r=cv2.remap(im[n],sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR)
    m=ok&~have;out[m]=r[m];have|=m
cv2.imwrite('st.png',out);np.save('have.npy',have);print(have.mean())
