from char import *;from scan import load
V=body('male','old',weight=.12);J=joints(V);h=V[:13380];hd=wHead[:13380]>.4
print('MH eye',J['eye.L____head'],'mouth',(J['oris05____tail']+J['oris01____tail'])/2,'top',h[:,1].max(),'jaw',J['jaw____head'])
q=h[hd&(abs(h[:,0])<.12)]
for y in np.arange(q[:,1].min(),q[:,1].max(),.12):
    s=q[abs(q[:,1]-y)<.08];print(round(y,2),s[:,2].max().round(2) if len(s) else None,end=' | ')
P,U,F,_=load();print('\nscan')
q=P[abs(P[:,0])<.12]
for y in np.arange(-1.6,4,.12):
    s=q[abs(q[:,1]-y)<.08];print(round(y,2),s[:,2].max().round(2) if len(s) else None,end=' | ')
for y in(.5,1,1.5,2):print('w scan',y,abs(P[abs(P[:,1]-y)<.1][:,0]).max())
for y in np.arange(6.6,8.4,.3):s=h[hd&(abs(h[:,1]-y)<.1)];print('w mh',round(y,1),abs(s[:,0]).max() if len(s) else 0)
