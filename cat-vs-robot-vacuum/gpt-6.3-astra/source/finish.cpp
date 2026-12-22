#include <cmath>
#include <cstdint>
using namespace std;
static inline int sat(int i){return i<0?0:i>255?255:i;}
static unsigned hsh(unsigned n) {
 n=(n ^ (n>>16))*0x7feb352dU;
 n=(n ^ (n>>15))*0x846ca68bU;
 return n^(n>>16);
}
extern "C" void finish(unsigned char *f,unsigned char*b,unsigned char*out, int w,int h,int frame,float intensity,float k) {
 float lut[3][256];
 for(int c=0;c<3;c++) for (int l=0;l<256;l++){
 float v=l/255.f;float m=v*(1.075f-v*v*.085f);
 lut[c][l]= (m*(c==0?227:249))+ (1-m)*(c==0?13.5f:c==1?1.0f:4.f);
 }
 int seed=hsh(frame*117);
 for(int y=0;y<h;y++){
  float dy=(float)y/h-.5f;
  for(int x=0;x<w;x++){
   float dx=(float)x/w-.5f;
   int p=x+y*w;
   auto pix=f+4*p;auto blur=b+4*p;
   float dist=dx*dx+dy*dy;
   float vign=dist*(.24f+.52f*dist+.4f*intensity);
   unsigned r=hsh(p+seed);
   float paper=(int(hsh((x/3+y/3*2001)*17)>>24)-128)*.014f;
   float n=((r&255)+int((r>>8)&255)+int((r>>16)&255)-383.f)*.024f+paper;
   float luma=pix[0]*.1f+pix[1]*.55f+pix[2]*.35f;
   float haze=(blur[1]+blur[2])*0.002f;
   float halo=haze*haze*haze*haze*.21f;
   for(int c=0;c<3;c++){
    int sh=((x<w/2?1:-1)*(c-1))*(x>0&&x<w-1);
    float col=pix[c];
    float fog=blur[c];float temp=lut[c][pix[c]];
    float v=temp+(col-luma)*(.074f+.091f*intensity)+(col-fog)*.035f;
    v+=halo*(256-v)*(.52f+float(c)*.36f);
    v+=dist*.94f*(pix[sh*4+c]-col);
    v+=((c==0?31.f:9.f)-v)*vign;
    v+=((c==0?18.f:c==1?-17.f:-9.f)+float(c)*luma*.013f)*intensity;
    v+=n*k;
    out[p*3+c]=sat(int(v+.5f));
   }
  }
 }
}
