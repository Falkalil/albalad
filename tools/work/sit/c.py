from base import *
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
def weld(P,I):
    _,ix,inv=np.unique(np.round(P,4),axis=0,return_index=True,return_inverse=True);inv=inv.ravel();F=inv[I];n=len(ix);e=np.concatenate([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(n,n));A=((A+A.T)>0).astype(float).tocsr();_,L=connected_components(A);return ix,inv,A,L
if __name__=='__main__':
    for k in('red','white','bare','casual','boy','girl','old','abaya'):
        d,P,I,U=load(k);p=P[12];ix,inv,A,L=weld(p,I);C=cols(k,U)[ix];print(k)
        for c in range(L.max()+1):
            m=L==c
            if m.sum()>25:q=p[ix][m];print('  ',m.sum(),q.min(0).round(2),q.max(0).round(2),C[m].mean(0).round()[::-1])
