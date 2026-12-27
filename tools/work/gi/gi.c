// حجم الإضاءة: سماء، ارتداد شمس، مصابيح. gcc -O3 -march=native -ffast-math -fopenmp
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
typedef float f;
static const int HX=2520,HY=2140;static f *H;static unsigned char *FL;static const f X0=-660,Y0=-560,hs=.5f;
static const int NX=630,NY=535,NZ=9;static f *V[3],*V2[3];static f *D,*SV;static f sd[3];
static inline f zk(int k){return .35f*k*k+.65f*k+.4f;}
static inline f hat(f x,f y){int a=(int)((x-X0)/hs),b=(int)((y-Y0)/hs);if(a<0||b<0||a>=HX||b>=HY)return 0;return H[b*HX+a];}
// يعيد 0 سماء، 1 أرض، 2 جدار، 3 سطح
static int trace(f x,f y,f z,f dx,f dy,f dz,f mx,f*tx,f*ty,f*tz){f t=0,l=sqrtf(dx*dx+dy*dy);f st=l>1e-3f?hs*.9f/l:1.f;if(st>2)st=2;
  while(t<mx){f pt=t;t+=st;f X=x+dx*t,Y=y+dy*t,Z=z+dz*t;if(Z>45)return 0;if(X<X0||Y<Y0||X>X0+HX*hs||Y>Y0+HY*hs)return dz>=0?0:1;f h=hat(X,Y);
    if(Z<h){f hp=hat(x+dx*pt,y+dy*pt);*tx=x+dx*pt;*ty=y+dy*pt;*tz=z+dz*pt;return hp>=h-.01f?3:2;}
    if(Z<=0){f q=-z/dz;*tx=x+dx*q;*ty=y+dy*q;*tz=.02f;return 1;}}
  return 0;}
static f samp(f*A,f x,f y,f z){int a=(int)((x-X0)/2),b=(int)((y-Y0)/2);if(a<0||b<0||a>=NX||b>=NY)return .3f;f k=(-.65f+sqrtf(.4225f+1.4f*fmaxf(z-.4f,0)))/.7f;int c=(int)(k+.5f);if(c>=NZ)c=NZ-1;return A[((c*NY)+b)*NX+a];}
static unsigned rs(unsigned*s){*s^=*s<<13;*s^=*s>>17;*s^=*s<<5;return *s;}
int main(int c,char**v){int NR=atoi(v[1]);H=malloc(4L*HX*HY);FL=malloc(1L*HX*HY);FILE*fp=fopen("h.bin","rb");fread(H,4,1L*HX*HY,fp);fread(FL,1,1L*HX*HY,fp);int nl;fread(&nl,4,1,fp);f*LP=malloc(16L*nl);fread(LP,16,nl,fp);fread(sd,4,3,fp);fclose(fp);
  long N=1L*NX*NY*NZ;for(int i=0;i<3;i++){V[i]=calloc(N,4);V2[i]=calloc(N,4);}D=calloc(3*N,4);SV=calloc(N,4);f*LD=calloc(N,4);
  // فهرس المصابيح
  int GX=NX/8+1,GY=NY/8+1;int*hd=malloc(4L*GX*GY),*nx=malloc(4L*nl);memset(hd,-1,4L*GX*GY);for(int i=0;i<nl;i++){int a=(int)((LP[4*i]-X0)/16),b=(int)((LP[4*i+1]-Y0)/16);if(a<0||b<0||a>=GX||b>=GY)continue;nx[i]=hd[b*GX+a];hd[b*GX+a]=i;}
  f*R=malloc(12L*NR);for(int i=0;i<NR;i++){f z=1-2*(i+.5f)/NR,r=sqrtf(1-z*z),p=i*2.39996323f;R[3*i]=r*cosf(p);R[3*i+1]=r*sinf(p);R[3*i+2]=z;}
  for(int pass=0;pass<3;pass++){
    #pragma omp parallel for schedule(dynamic,2)
    for(int b=0;b<NY;b++)for(int a=0;a<NX;a++){f x=X0+a*2+1,y=Y0+b*2+1,h=hat(x,y);
      for(int k=0;k<NZ;k++){long o=((long)k*NY+b)*NX+a;f z=zk(k);if(z<h+.05f){V2[0][o]=-1;continue;}unsigned s=o*2654435761u+7+pass*99;rs(&s);f ro=(rs(&s)&65535)/65536.f*6.2831853f,cr=cosf(ro),sr=sinf(ro);
        f tx,ty,tz,A=0,B=0,C=0,dd[3]={0,0,0};
        if(pass==0){int n=0;for(int q=0;q<16;q++){f jx=((rs(&s)&255)/255.f-.5f)*1.8f,jy=((rs(&s)&255)/255.f-.5f)*1.8f;if(hat(x+jx,y+jy)>z)continue;n++;if(trace(x+jx,y+jy,z,sd[0],sd[1],sd[2],400,&tx,&ty,&tz)==0)SV[o]+=1;}SV[o]/=n?n:1;
          f L=0;int ga=(int)((x-X0)/16),gb=(int)((y-Y0)/16);for(int p=gb-1;p<=gb+1;p++)for(int q=ga-1;q<=ga+1;q++){if(p<0||q<0||p>=GY||q>=GX)continue;for(int i=hd[p*GX+q];i>=0;i=nx[i]){f ex=LP[4*i]-x,ey=LP[4*i+1]-y,ez=LP[4*i+2]-z,d2=ex*ex+ey*ey+ez*ez,d=sqrtf(d2);if(d>18)continue;if(trace(x,y,z,ex/d,ey/d,ez/d,d-.6f,&tx,&ty,&tz)==0||d<1)L+=LP[4*i+3]/(d2+1.2f)*(1-d/18);}}LD[o]=L*.55f;}
        for(int i=0;i<NR;i++){f rx=R[3*i]*cr-R[3*i+1]*sr,ry=R[3*i]*sr+R[3*i+1]*cr,rz=R[3*i+2];int t=trace(x,y,z,rx,ry,rz,160,&tx,&ty,&tz);f l=0;
          if(t==0){l=rz>=0?(.75f+.5f*(1-rz)):.35f;A+=l;}
          else{f al=t==1?.42f:t==2?.56f:.5f;f sk=samp(V[0],tx,ty,tz),sb=samp(V[1],tx,ty,tz),lp=samp(V[2],tx,ty,tz);if(pass==0)sk=.0f;l=al*sk*1.05f;A+=l;
            // شمس مباشرة على نقطة الارتداد
            f ux,uy,uz;f cs;if(t==2){f nxx=0,nyy=0;f e=.7f;f hx=hat(tx+e,ty)-hat(tx-e,ty),hy=hat(tx,ty+e)-hat(tx,ty-e);f m=sqrtf(hx*hx+hy*hy)+1e-6f;nxx=-hx/m;nyy=-hy/m;cs=nxx*sd[0]+nyy*sd[1];}else cs=sd[2];
            if(cs>0&&trace(tx,ty,tz+.05f,sd[0],sd[1],sd[2],400,&ux,&uy,&uz)==0)B+=al*cs;B+=al*sb;
            f em=0;if(t==2){int ha=(int)((tx-X0)/hs),hb=(int)((ty-Y0)/hs);unsigned hh=((unsigned)(tx/4+500)*73856093u)^((unsigned)(ty/4+500)*19349663u);hh^=hh>>13;int fl=0;for(int p=-1;p<=1;p++)for(int q=-1;q<=1;q++){int A_=ha+q,B_=hb+p;if(A_>=0&&B_>=0&&A_<HX&&B_<HY)fl|=FL[B_*HX+A_];}if(tz<3&&tz>.4f&&(fl&1)&&hh%10<6)em=.9f;else if(tz>4.2f&&hh%10<3)em=.10f;}
            C+=al*lp+em;}
          dd[0]+=l*rx;dd[1]+=l*ry;dd[2]+=l*rz;}
        V2[0][o]=A/NR;V2[1][o]=B/NR;V2[2][o]=C/NR+LD[o];f m=A>1e-4f?2/A:0;D[3*o]=dd[0]*m;D[3*o+1]=dd[1]*m;D[3*o+2]=dd[2]*m;}}
    for(int i=0;i<3;i++){f*t=V[i];V[i]=V2[i];V2[i]=t;}
    // تمديد إلى داخل الجدران
    #pragma omp parallel for
    for(int k=0;k<NZ;k++){for(int it=0;it<3;it++){f*q=malloc(4L*NX*NY);memcpy(q,V[0]+(long)k*NX*NY,4L*NX*NY);for(int b=1;b<NY-1;b++)for(int a=1;a<NX-1;a++){long i=(long)b*NX+a,o=(long)k*NX*NY+i;if(q[i]>=0)continue;f w=0,S[8]={0};for(int p=-1;p<=1;p++)for(int r=-1;r<=1;r++){long j=i+p*NX+r;if(q[j]<0)continue;long u=(long)k*NX*NY+j;f g=(p&&r)?.7f:1;w+=g;for(int e=0;e<3;e++){S[e]+=g*V[e][u];S[4+e]+=g*D[3*u+e];}S[3]+=g*SV[u];}if(w>0){for(int e=0;e<3;e++){V[e][o]=S[e]/w;D[3*o+e]=S[4+e]/w;}SV[o]=S[3]/w;}}free(q);}
      for(long i=0;i<1L*NX*NY;i++){long o=(long)k*NX*NY+i;if(V[0][o]<0)V[0][o]=0;}}
    fprintf(stderr,"pass %d\n",pass);}
  unsigned char*A=malloc(4*N),*B=malloc(4*N);
  #define Q(x) (unsigned char)fminf(255,fmaxf(0,(x)*255+.5f))
  for(long o=0;o<N;o++){A[4*o]=Q(sqrtf(V[0][o]));A[4*o+1]=Q(sqrtf(V[1][o]*1.6f));A[4*o+2]=Q(sqrtf(V[2][o]*.9f));A[4*o+3]=Q(SV[o]);for(int e=0;e<3;e++)B[4*o+e]=Q(D[3*o+e]*.5f+.5f);B[4*o+3]=255;}
  fp=fopen("ga.bin","wb");fwrite(A,4,N,fp);fclose(fp);fp=fopen("gb.bin","wb");fwrite(B,4,N,fp);fclose(fp);}
