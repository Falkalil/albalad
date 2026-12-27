// محاكاة قماش XPBD: gcc -O3 -march=native -ffast-math -shared -fPIC
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float f;
static int *head,*nxt;static int G=64;static f cs=.05f,ox,oy,oz;
static int cell(f x,f y,f z){int a=(int)floorf((x-ox)/cs),b=(int)floorf((y-oy)/cs),c=(int)floorf((z-oz)/cs);if(a<0||b<0||c<0||a>=G||b>=G||c>=G)return -1;return (a*G+b)*G+c;}
void run(int n,f*x,const f*T,const f*pin,int ne,const int*E,const f*L,int nb,const int*B,const f*LB,f kb,int m,const f*C,const f*N,int nk,const int*seq,const f*dur,int sub,int it,f thick,f damp,f fric,int ns,const int*save,f*out){
  f*v=calloc(3*n,4),*p=malloc(12*n),*tg=malloc(12*n),*b=malloc(12*m),*bn=malloc(12*m),*bv=malloc(12*m);head=malloc(4*G*G*G);nxt=malloc(4*m);
  for(int k=0;k+1<nk;k++){const f*A0=T+3L*n*seq[k],*A1=T+3L*n*seq[k+1],*C0=C+3L*m*seq[k],*C1=C+3L*m*seq[k+1],*N0=N+3L*m*seq[k],*N1=N+3L*m*seq[k+1];int S=(int)ceilf(dur[k]*sub/.065f);if(S<2)S=2;f dt=dur[k]/S;
    for(int s=1;s<=S;s++){f u=(f)s/S;
      for(int i=0;i<3*n;i++)tg[i]=A0[i]+(A1[i]-A0[i])*u;
      ox=oy=oz=1e9;for(int i=0;i<m;i++){for(int c=0;c<3;c++){int j=3*i+c;b[j]=C0[j]+(C1[j]-C0[j])*u;bv[j]=(C1[j]-C0[j])/S;bn[j]=N0[j]+(N1[j]-N0[j])*u;}if(b[3*i]<ox)ox=b[3*i];if(b[3*i+1]<oy)oy=b[3*i+1];if(b[3*i+2]<oz)oz=b[3*i+2];}ox-=.3f;oy-=.1f;oz-=.3f;
      memset(head,-1,4*G*G*G);for(int i=0;i<m;i++){int c=cell(b[3*i],b[3*i+1],b[3*i+2]);if(c<0){nxt[i]=-1;continue;}nxt[i]=head[c];head[c]=i;}
      f dm=expf(-damp*dt);memcpy(p,x,12*n);for(int i=0;i<n;i++){v[3*i+1]-=9.81f*dt;for(int c=0;c<3;c++){v[3*i+c]*=dm;x[3*i+c]+=v[3*i+c]*dt;}}
      for(int q=0;q<it;q++){
        for(int e=0;e<ne;e++){int a=3*E[2*e],d=3*E[2*e+1];f wa=1-pin[a/3],wd=1-pin[d/3],w=wa+wd;if(w<1e-4f)continue;f X=x[d]-x[a],Y=x[d+1]-x[a+1],Z=x[d+2]-x[a+2],l=sqrtf(X*X+Y*Y+Z*Z)+1e-9f,g=(l-L[e])/l/w;if(l<L[e])g*=.35f;x[a]+=X*g*wa;x[a+1]+=Y*g*wa;x[a+2]+=Z*g*wa;x[d]-=X*g*wd;x[d+1]-=Y*g*wd;x[d+2]-=Z*g*wd;}
        for(int e=0;e<nb;e++){int a=3*B[2*e],d=3*B[2*e+1];f wa=1-pin[a/3],wd=1-pin[d/3],w=wa+wd;if(w<1e-4f)continue;f X=x[d]-x[a],Y=x[d+1]-x[a+1],Z=x[d+2]-x[a+2],l=sqrtf(X*X+Y*Y+Z*Z)+1e-9f,g=kb*(l-LB[e])/l/w;x[a]+=X*g*wa;x[a+1]+=Y*g*wa;x[a+2]+=Z*g*wa;x[d]-=X*g*wd;x[d+1]-=Y*g*wd;x[d+2]-=Z*g*wd;}
        for(int i=0;i<n;i++){f k=pin[i];if(k>0){f kk=k>=.999f?1:k*.5f;for(int c=0;c<3;c++)x[3*i+c]+=(tg[3*i+c]-x[3*i+c])*kk;}}
        if(q==it-1||q==it/2)for(int i=0;i<n;i++){if(pin[i]>.999f)continue;f*y=x+3*i;int a=(int)floorf((y[0]-ox)/cs),bb=(int)floorf((y[1]-oy)/cs),cc=(int)floorf((y[2]-oz)/cs);int bi[4]={-1,-1,-1,-1};f bd[4]={.0064f,.0064f,.0064f,.0064f};
          for(int A=a-1;A<=a+1;A++)for(int Bq=bb-1;Bq<=bb+1;Bq++)for(int Cq=cc-1;Cq<=cc+1;Cq++){if(A<0||Bq<0||Cq<0||A>=G||Bq>=G||Cq>=G)continue;for(int j=head[(A*G+Bq)*G+Cq];j>=0;j=nxt[j]){f X=y[0]-b[3*j],Y=y[1]-b[3*j+1],Z=y[2]-b[3*j+2],d=X*X+Y*Y+Z*Z;if(d<bd[3]){int s2=3;while(s2>0&&bd[s2-1]>d){bd[s2]=bd[s2-1];bi[s2]=bi[s2-1];s2--;}bd[s2]=d;bi[s2]=j;}}}
          if(bi[0]<0)continue;f D=0,W=0,nx=0,ny=0,nz=0,mx=0,my=0,mz=0;for(int t=0;t<4;t++)if(bi[t]>=0){int j=3*bi[t];f w=1/(bd[t]+1e-5f);D+=w*((y[0]-b[j])*bn[j]+(y[1]-b[j+1])*bn[j+1]+(y[2]-b[j+2])*bn[j+2]);nx+=w*bn[j];ny+=w*bn[j+1];nz+=w*bn[j+2];mx+=w*bv[j];my+=w*bv[j+1];mz+=w*bv[j+2];W+=w;}
          D/=W;f l=sqrtf(nx*nx+ny*ny+nz*nz)+1e-9f;nx/=l;ny/=l;nz/=l;if(D<thick&&D>-.06f){f h=thick-D;y[0]+=nx*h;y[1]+=ny*h;y[2]+=nz*h;f*o=p+3*i;f dx=y[0]-o[0]-mx/W,dy=y[1]-o[1]-my/W,dz=y[2]-o[2]-mz/W,dn=dx*nx+dy*ny+dz*nz;y[0]-=(dx-dn*nx)*fric;y[1]-=(dy-dn*ny)*fric;y[2]-=(dz-dn*nz)*fric;}}
      }
      for(int i=0;i<3*n;i++){v[i]=(x[i]-p[i])/dt;if(v[i]>6)v[i]=6;if(v[i]<-6)v[i]=-6;}
    }
    for(int q=0;q<ns;q++)if(save[q]==k+1)memcpy(out+3L*n*q,x,12*n);
  }
  free(v);free(p);free(tg);free(b);free(bn);free(bv);free(head);free(nxt);}
