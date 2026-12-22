// Spaghetti: discrete elastic strands with segment/segment contact, friction, wet cohesion, a turning fork, a plate and a mouth.
// usage: pasta in.bin out.bin
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdlib>
#include <cstring>
#include <chrono>
using namespace std; typedef double R;
struct V{R x,y,z;}; static inline V operator+(V a,V b){return{a.x+b.x,a.y+b.y,a.z+b.z};} static inline V operator-(V a,V b){return{a.x-b.x,a.y-b.y,a.z-b.z};} static inline V operator*(V a,R s){return{a.x*s,a.y*s,a.z*s};} static inline R dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;} static inline R len(V a){return sqrt(dot(a,a));}
static inline R cl(R v,R a,R b){return v<a?a:(v>b?b:v);}
struct Pose{V p; R m[9];}; static inline V rot(const R*m,V a){return{m[0]*a.x+m[1]*a.y+m[2]*a.z,m[3]*a.x+m[4]*a.y+m[5]*a.z,m[6]*a.x+m[7]*a.y+m[8]*a.z};} static inline V rotT(const R*m,V a){return{m[0]*a.x+m[3]*a.y+m[6]*a.z,m[1]*a.x+m[4]*a.y+m[7]*a.z,m[2]*a.x+m[5]*a.y+m[8]*a.z};}
static inline void segseg(V p1,V q1,V p2,V q2,R&s,R&t){V d1=q1-p1,d2=q2-p2,r=p1-p2;R a=dot(d1,d1)+1e-12,e=dot(d2,d2)+1e-12,f=dot(d2,r),c=dot(d1,r),b=dot(d1,d2),den=a*e-b*b; s=den>1e-9*a*e?cl((b*f-c*e)/den,0,1):.5; t=(b*s+f)/e; if(t<0){t=0;s=cl(-c/a,0,1);}else if(t>1){t=1;s=cl((b-c)/a,0,1);} }
float rf(FILE*f){float v; if(fread(&v,4,1,f)!=1){fprintf(stderr,"eof\n");exit(1);} return v;}
int main(int ac,char**av){
  FILE*f=fopen(av[1],"rb"); auto I=[&](){return (int)lround(rf(f));};
  int ns=I(), np=I(), nf=I(), sub=I(), rate=I(), nt=I(), nk=I(); R fps=rf(f), T0=rf(f), rad=rf(f), h=rf(f), alphaB=rf(f), mu=rf(f), muF=rf(f), muP=rf(f), coh=rf(f), drag=rf(f), tr=rf(f), wall=rf(f), Tgrab=rf(f), Trel=rf(f), Tslurp=rf(f), vsl=rf(f), pull=rf(f), Tp0=rf(f), Tp1=rf(f), Rb=rf(f), Tlock=rf(f); V C{rf(f),rf(f),rf(f)};
  int N=ns*np; vector<V> x(N),v(N,{0,0,0}),xp(N); for(auto&p:x){p.x=rf(f);p.y=rf(f);p.z=rf(f);} vector<int> elig(ns); for(auto&e:elig)e=I(); vector<R> slurpdelay(ns); for(auto&e:slurpdelay)e=rf(f);
  vector<V> tine(nt*nk); for(auto&p:tine){p.x=rf(f);p.y=rf(f);p.z=rf(f);} int nh=I(); vector<R> ph(nh); for(auto&p:ph)p=rf(f); R prm=rf(f);
  int nP=I(); vector<Pose> fk(nP),hd(nP); for(auto&q:fk){q.p={rf(f),rf(f),rf(f)};for(int i=0;i<9;i++)q.m[i]=rf(f);} for(auto&q:hd){q.p={rf(f),rf(f),rf(f)};for(int i=0;i<9;i++)q.m[i]=rf(f);} fclose(f);
  auto pose=[&](const vector<Pose>&P,R t){R u=cl((t-T0)*rate,0,nP-1.001);int i=(int)u;R w=u-i;Pose o;o.p=P[i].p*(1-w)+P[i+1].p*w;for(int k=0;k<9;k++)o.m[k]=P[i].m[k]*(1-w)+P[i+1].m[k]*w; for(int c=0;c<3;c++){R l=0;for(int r=0;r<3;r++)l+=o.m[r*3+c]*o.m[r*3+c];l=1/sqrt(l);for(int r=0;r<3;r++)o.m[r*3+c]*=l;}return o;};
  FILE*o=fopen(av[2],"wb"); R dt=1./(fps*sub); vector<char> cap(N,0); vector<V> cl0(N); vector<char> lock(N,0); vector<V> lk(N); vector<R> w(N,1.);
  auto plateh=[&](R r){R u=cl(r/prm*(nh-1),0,nh-1.001);int i=(int)u;return ph[i]+(ph[i+1]-ph[i])*(u-i);};
  R d0=2*rad; R cdamp=exp(-45.*dt); R sep=22.*dt, visc=.030, wakeV=46.*dt, stk=30.*dt; vector<pair<int,int>> pr; R cell=h+d0+1.1; const int HS=1<<17; vector<int> head(HS),nxt(N); auto hsh=[&](int a,int b,int c){return ((unsigned)(a*73856093)^(unsigned)(b*19349663)^(unsigned)(c*83492791))&(HS-1);};
  vector<V> tw(nt*nk),twp(nt*nk); auto wall0=chrono::steady_clock::now(); vector<R> capF(ns*2,0); vector<char> sl(ns,wall>0?0:1),touch(N,0); vector<int> calm(ns,0); int nAwake=ns;
  for(int fr=0;fr<nf;fr++){
    size_t cnt=0; R pen=0;
    for(int s=0;s<sub;s++){
      R t=T0+(fr+(R)(s+1)/sub)/fps; Pose F=pose(fk,t),Fp=pose(fk,t-dt),H=pose(hd,t),Hp=pose(hd,t-dt); bool forkOn=t<Trel+99;
      for(int i=0;i<nt*nk;i++){tw[i]=F.p+rot(F.m,tine[i]);twp[i]=Fp.p+rot(Fp.m,tine[i]);}
      V ax{F.m[2],F.m[5],F.m[8]}; R dmp=exp(-drag*dt); bool twirl=t>Tp0&&t<Tp1;
      // capture by the mouth
      if(t>=Tgrab&&t-dt<Tgrab){for(int i=0;i<N;i++){V q=rotT(H.m,x[i]-H.p); if(q.z<11.5&&q.z>-75&&fabs(q.x)<30&&q.y>-104&&q.y<-46){cap[i]=1;cl0[i]=q;lock[i]=0;}}
        for(int k=0;k<ns;k++){ // fill short outside gaps: a strand that leaves and comes straight back is pulled in
          int a=-1; for(int j=0;j<np;j++) if(cap[k*np+j]){ if(a>=0&&j-a>1&&j-a<16) for(int m=a+1;m<j;m++){cap[k*np+m]=1;V q=rotT(H.m,x[k*np+m]-H.p);q.z=min(q.z,8.);q.x=cl(q.x,-17,17);q.y=cl(q.y,-77,-64);cl0[k*np+m]=q;} a=j; } } }
      if(t>=Tlock&&t-dt<Tlock){int c=0;for(int k=0;k<ns;k++)if(elig[k])for(int j=0;j<np;j++){int i=k*np+j;V q=rotT(F.m,x[i]-F.p);R rr=hypot(q.x,q.y+4);if(rr<Rb&&q.z>-7&&q.z<44){lock[i]=1;lk[i]=q;c++;}} fprintf(stderr,"bundle: %d particles locked\n",c);}
      if(t>=Tgrab) for(int i=0;i<N;i++) lock[i]=0;
      for(int i=0;i<N;i++){ w[i]=(cap[i]||sl[i/np])?0:1; if(!cap[i]&&sl[i/np]){xp[i]=x[i];v[i]={0,0,0};continue;} if(cap[i]){xp[i]=x[i]; V q=cl0[i]; if(t>Tgrab){ // settle inside the closed mouth
              R k=1-exp(-(t-Tgrab)*9.); V g{q.x*(1-.35*k),q.y*(1-k)+(-70+.45*(q.y+70))*k,min(q.z,(R)2.)*(1)-0*k}; if(t-Tgrab<.35){R b=(t-Tgrab)/.35;b=b*b*(3-2*b);q=q*(1-b)+g*b;}else q=g;} x[i]=H.p+rot(H.m,q); v[i]={0,0,0}; continue;}
        v[i].y-=9810*dt; v[i]=v[i]*dmp;
        if(twirl&&elig[i/np]){V q=x[i]-F.p; R a=dot(q,ax); V rr=q-ax*a; R l=len(rr); if(a>-6&&a<46&&l<34&&l>6){R k=pull*cl((l-6)/8,0,1); v[i]=v[i]-rr*(k*dt/l); v[i]=v[i]+ax*((19-a)*pull*.012*dt);} }
        xp[i]=x[i]; x[i]=x[i]+v[i]*dt; }
      // slurp: feed the free strand through the lips
      if(t>Tslurp){ for(int k=0;k<ns;k++){ if(t<Tslurp+slurpdelay[k])continue; R tt=t-Tslurp-slurpdelay[k]; R sp=vsl*min(1.,tt/.10)*(1+2.2*tt); for(int dir=0;dir<2;dir++){ int e=-1; if(dir==0){for(int j=0;j<np-1;j++)if(cap[k*np+j]&&!cap[k*np+j+1])e=j;}else{for(int j=np-1;j>0;j--)if(cap[k*np+j]&&!cap[k*np+j-1])e=j;} if(e<0)continue; int st=dir?-1:1; int n=e+st; V lip=H.p+rot(H.m,V{cl(cl0[k*np+e].x,-14,14),-69.5,17.}); R &c=capF[k*2+dir]; c+=sp*dt; int i=k*np+n; V d=lip-x[i]; R L=len(d); R mv=min(L,sp*dt*1.0+.02); x[i]=x[i]+d*(mv/max(L,1e-9)); w[i]=.02; if(L<h*.8||c>h*1.15){cap[i]=1; cl0[i]={cl(cl0[k*np+e].x,-14,14)*.8,-70.,4.}; c=0;} } } }
      if(s%5==0){ // neighbours (only pairs that can touch before the next rebuild)
        pr.clear(); fill(head.begin(),head.end(),-1); nAwake=0;
        { V lo=tw[0],hi=tw[0]; for(auto&p:tw){lo.x=min(lo.x,p.x);lo.y=min(lo.y,p.y);lo.z=min(lo.z,p.z);hi.x=max(hi.x,p.x);hi.y=max(hi.y,p.y);hi.z=max(hi.z,p.z);} R m=9;
          for(int k=0;k<ns;k++){ R mx=0; bool nr=false; for(int j=0;j<np;j++){ int i=k*np+j; mx=max(mx,dot(v[i],v[i])); V p=x[i]; if(p.x>lo.x-m&&p.x<hi.x+m&&p.y>lo.y-m&&p.y<hi.y+m&&p.z>lo.z-m&&p.z<hi.z+m)nr=true; if(cap[i])nr=true; }
            if(nr||mx>26*26) calm[k]=0; else calm[k]++; if(t>7.1&&t<Tgrab){R my=-1e9;for(int j=0;j<np;j++)my=max(my,x[k*np+j].y); if(my<C.y+88){sl[k]=1;calm[k]=0;for(int j=0;j<np;j++)v[k*np+j]={0,0,0};continue;}} if(sl[k]&&nr)sl[k]=0; if(!sl[k]&&calm[k]>10&&!wall){sl[k]=1; for(int j=0;j<np;j++)v[k*np+j]={0,0,0};} if(!sl[k])nAwake++; } } auto mid=[&](int i){return (x[i]+x[i+1])*.5;}; 
        for(int i=0;i<N;i++){ if(i%np==np-1)continue; V m=mid(i); int q=hsh((int)floor(m.x/cell),(int)floor(m.y/cell),(int)floor(m.z/cell)); nxt[i]=head[q]; head[q]=i; }
        R lim=(d0+1.0)*(d0+1.0);
        for(int k=0;k<ns;k++){ if(sl[k])continue; for(int i=k*np;i<k*np+np-1;i++){ if(cap[i]&&cap[i+1])continue; V m=mid(i); int a=(int)floor(m.x/cell),b=(int)floor(m.y/cell),c=(int)floor(m.z/cell); int seen[27],nsn=0;
          for(int A=-1;A<=1;A++)for(int B=-1;B<=1;B++)for(int D=-1;D<=1;D++){ int hq=hsh(a+A,b+B,c+D); bool dup=false; for(int z=0;z<nsn;z++)if(seen[z]==hq)dup=true; if(dup)continue; seen[nsn++]=hq;
            for(int j=head[hq];j>=0;j=nxt[j]){ int kj=j/np; if(kj==k?(j>=i||i-j<4):(!sl[kj]&&j>i))continue; V e=mid(j)-m; if(dot(e,e)>=cell*cell)continue; R sa,sc; segseg(x[i],x[i+1],x[j],x[j+1],sa,sc); V dd=x[i]*(1-sa)+x[i+1]*sa-x[j]*(1-sc)-x[j+1]*sc; if(dot(dd,dd)<lim)pr.push_back({i,j}); } } } } }
      for(int it=0;it<2;it++){
        for(int k=0;k<ns;k++){ if(sl[k])continue; int b=k*np; auto D=[&](int i){V d=x[b+i+1]-x[b+i];R l=len(d)+1e-12,W=w[b+i]+w[b+i+1]; if(W==0)return; R g=(l-h)/l/W; x[b+i]=x[b+i]+d*(g*w[b+i]); x[b+i+1]=x[b+i+1]-d*(g*w[b+i+1]);}; if((s+it)&1)for(int i=0;i<np-1;i++)D(i); else for(int i=np-2;i>=0;i--)D(i);
          if(it==0) for(int i=1;i<np-1;i++){ V c=x[b+i-1]+x[b+i+1]-x[b+i]*2; R W=w[b+i-1]+w[b+i+1]+4*w[b+i]; if(W==0)continue; R g=1/(W+alphaB/(dt*dt)); x[b+i-1]=x[b+i-1]-c*(g*w[b+i-1]); x[b+i+1]=x[b+i+1]-c*(g*w[b+i+1]); x[b+i]=x[b+i]+c*(2*g*w[b+i]); } }
        if(it==0){ for(auto&q:pr){ int i=q.first,j=q.second; R a,c; segseg(x[i],x[i+1],x[j],x[j+1],a,c); V pa=x[i]*(1-a)+x[i+1]*a,pb=x[j]*(1-c)+x[j+1]*c,d=pa-pb; R l=len(d); if(l>d0+coh)continue; R W=w[i]*(1-a)*(1-a)+w[i+1]*a*a+w[j]*(1-c)*(1-c)+w[j+1]*c*c; if(W<1e-6||l<1e-9)continue; V n=d*(1/l); bool in=l<d0; V va=(x[i]-xp[i])*(1-a)+(x[i+1]-xp[i+1])*a-(x[j]-xp[j])*(1-c)-(x[j+1]-xp[j+1])*c; R vn=dot(va,n); V vt=va-n*vn; R tl=len(vt); R g=0,fr_=0; cnt++;
              if(in){ R dp=d0-l; R push=max(0.,-vn)+min(dp*.12,sep); push=min(push,dp); g=push/W; pen=max(pen,dp); touch[i]=touch[j]=1; { R q=tl/stk; fr_=min(1.,mu*(push+.003)/(tl+1e-12)+visc+.5*exp(-q*q)); }
                int a_=i/np,b_=j/np; if(sl[a_]!=sl[b_]){ int c_=sl[a_]?a_:b_; if(-vn>wakeV&&dp>.10&&l>.5*d0){sl[c_]=0;calm[c_]=0;} } }
              else { g=-min(.03*(l-d0),.004)/W; R q=tl/stk; fr_=visc*.5+.2*exp(-q*q); }
              V cr=n*g-vt*(fr_/W);
              x[i]=x[i]+cr*(w[i]*(1-a)); x[i+1]=x[i+1]+cr*(w[i+1]*a); x[j]=x[j]-cr*(w[j]*(1-c)); x[j+1]=x[j+1]-cr*(w[j+1]*c); }
          // fork
          V lo=tw[0],hi=tw[0]; for(auto&p:tw){lo.x=min(lo.x,p.x);lo.y=min(lo.y,p.y);lo.z=min(lo.z,p.z);hi.x=max(hi.x,p.x);hi.y=max(hi.y,p.y);hi.z=max(hi.z,p.z);} R m=tr+rad+h;
          for(int i=0;i<N;i++){ if(i%np==np-1)continue; if(cap[i]&&cap[i+1])continue; V p=x[i]; if(p.x<lo.x-m||p.x>hi.x+m||p.y<lo.y-m||p.y>hi.y+m||p.z<lo.z-m||p.z>hi.z+m)continue;
            for(int k=0;k<nt;k++)for(int g=0;g<nk-1;g++){ int u=k*nk+g; R a,c; segseg(x[i],x[i+1],tw[u],tw[u+1],a,c); V pa=x[i]*(1-a)+x[i+1]*a,pb=tw[u]*(1-c)+tw[u+1]*c,d=pa-pb; R l=len(d),D0=rad+tr; if(l>=D0||l<1e-9)continue; R W=w[i]*(1-a)*(1-a)+w[i+1]*a*a; if(W<1e-6)continue; touch[i]=1; V n=d*(1/l); V va=(x[i]-xp[i])*(1-a)+(x[i+1]-xp[i+1])*a-((tw[u]-twp[u])*(1-c)+(tw[u+1]-twp[u+1])*c); V vt=va-n*dot(va,n); R tl=len(vt); R mf=t>Tgrab?.05:muF; R dp=D0-l; V cr=n*(min(dp,.5)*.8/W)-vt*(min(1.,mf*(dp+.02)/(tl+1e-12))/W); x[i]=x[i]+cr*(w[i]*(1-a)); x[i+1]=x[i+1]+cr*(w[i+1]*a);} }
          // bundle kept together by the winding once the twirl is done
          if(t>Tlock) for(int i=0;i<N;i++) if(lock[i]){V g=F.p+rot(F.m,lk[i]); x[i]=x[i]+(g-x[i])*.35;}
          for(int i=0;i<N;i++){ if(w[i]==0)continue; V p=x[i]-C; R r=hypot(p.x,p.z); R y=r<prm?plateh(r):0.; if(p.y<y+rad){ touch[i]=1; R d=(y+rad-p.y)*.5; R sl=r<prm?(plateh(min(r+.5,prm))-plateh(max(r-.5,0.))):0; V n{-sl*p.x/max(r,1e-6),1,-sl*p.z/max(r,1e-6)}; n=n*(1/len(n)); d*=n.y; V va=x[i]-xp[i]; V vt=va-n*dot(va,n); R tl=len(vt); x[i]=x[i]+n*d-vt*min(1.,muP*(d+.004)/(tl+1e-12)); }
            if(wall>0&&r>wall&&t<Tp0){R k=(wall/r); x[i].x=C.x+p.x*(1-(1-k)*.3);x[i].z=C.z+p.z*(1-(1-k)*.3);} }
          // outside of the face: chin and lips are solid once the mouth has shut
          if(t>Tgrab) for(int i=0;i<N;i++){ if(w[i]==0)continue; V q=rotT(H.m,x[i]-H.p); if(fabs(q.x)>45||q.y<-128||q.y>-40)continue; R zs; R ax_=fabs(q.x); R prof; { static const R Y[]={-128,-119,-112,-104,-96,-90,-84,-79,-74,-70,-66,-60,-50,-40}; static const R Z[]={-22,-4,7,13,13.6,12,15.5,22.5,23.5,20.5,22,24.5,24,30}; int m=0; while(m<12&&q.y>Y[m+1])m++; R u=cl((q.y-Y[m])/(Y[m+1]-Y[m]),0,1); prof=Z[m]*(1-u)+Z[m+1]*u; } zs=prof-ax_*ax_*.0135; if(q.z<zs+rad&&q.z>zs-14){ q.z=q.z+(zs+rad-q.z)*.5; V y=H.p+rot(H.m,q); V va=x[i]-xp[i]; x[i]=y-va*.25; } }
        } }
      for(int i=0;i<N;i++){ if(cap[i])continue; if(sl[i/np])continue; v[i]=(x[i]-xp[i])*(1/dt); if(touch[i]){v[i]=v[i]*cdamp;touch[i]=0;} R l=len(v[i]); if(l>4000)v[i]=v[i]*(4000/l); }
    }
    for(int i=0;i<N;i++){float q[3]={(float)x[i].x,(float)x[i].y,(float)x[i].z};fwrite(q,4,3,o);} for(int i=0;i<N;i++){float q[3]={(float)v[i].x,(float)v[i].y,(float)v[i].z};fwrite(q,4,3,o);} fwrite(cap.data(),1,N,o);
    if(fr%24==0)fprintf(stderr,"T %.2f contacts %zu pen %.2f pairs %zu awake %d  %.1fs\n",T0+(fr+1)/fps,cnt/sub,pen,pr.size(),nAwake,chrono::duration<double>(chrono::steady_clock::now()-wall0).count());
  } fclose(o); }
