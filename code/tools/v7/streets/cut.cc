// cuts a square out of one city of the open street collection: cut file.pbf lat lon half-width-in-meters out.bin
// out: int32 nodes, int32 ways, nodes*(float x,y), then for every way: int32 n, n*int32 node. a node that sits on the edge of the square is new
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <cmath>
#include <string>
#include <vector>
#include <unordered_map>
using namespace std;typedef const unsigned char*B;
static uint64_t vi(B&p){uint64_t r=0;int s=0;while(*p&128){r|=(uint64_t)(*p&127)<<s;s+=7;p++;}r|=(uint64_t)*p<<s;p++;return r;}
int main(int c,char**v){double la=atof(v[2]),lo=atof(v[3]),W=atof(v[4]),kx=111320*cos(la*M_PI/180),ky=110574;FILE*h=fopen(v[1],"rb");if(!h)return 1;fseek(h,0,2);long z=ftell(h);rewind(h);vector<unsigned char>b(z+16);if(fread(b.data(),1,z,h)!=(size_t)z)return 1;fclose(h);B p=b.data(),e=p+z;
 unordered_map<uint64_t,uint32_t>ix;vector<float>X,Y;ix.reserve(2000000);vector<pair<B,B>>ways;
 while(p<e){uint64_t t=vi(p);int k=t>>3,w=t&7;if(w==2){uint64_t l=vi(p);B s=p;p+=l;if(k==5){B g=s+l;uint64_t id=0;float a=0,o=0;while(s<g){uint64_t t2=vi(s);if((t2&7)==0)id=vi(s);else if((t2&7)==5){float x;memcpy(&x,s,4);s+=4;if((t2>>3)==2)a=x;else o=x;}else break;}ix[id]=X.size();X.push_back((o-lo)*kx);Y.push_back((a-la)*ky);}if(k==6)ways.push_back({s,p});}else if(w==0)vi(p);else break;}
 vector<float>ox,oy;unordered_map<uint32_t,int>re;vector<vector<int>>out;auto keep=[&](uint32_t i){auto f=re.find(i);if(f!=re.end())return f->second;int k=ox.size();re[i]=k;ox.push_back(X[i]);oy.push_back(Y[i]);return k;};auto in=[&](float x,float y){return fabs(x)<=W&&fabs(y)<=W;};
 for(auto&w:ways){B s=w.first;vector<uint32_t>n;while(s<w.second){uint64_t t=vi(s);if((t>>3)==1&&(t&7)==2){uint64_t l=vi(s);B g=s+l;while(s<g){auto f=ix.find(vi(s));if(f!=ix.end())n.push_back(f->second);}}else if((t&7)==0)vi(s);else break;}
  vector<int>q;for(size_t i=0;i+1<n.size();i++){float x0=X[n[i]],y0=Y[n[i]],x1=X[n[i+1]],y1=Y[n[i+1]];bool a=in(x0,y0),d=in(x1,y1);if(a&&d){if(q.empty())q.push_back(keep(n[i]));q.push_back(keep(n[i+1]));continue;}
   // a piece that crosses the edge of the square
   double t0=0,t1=1,dx=x1-x0,dy=y1-y0;bool ok=true;auto clip=[&](double p,double r){if(p==0)return r>=0;double u=r/p;if(p<0){if(u>t1)return false;if(u>t0)t0=u;}else{if(u<t0)return false;if(u<t1)t1=u;}return true;};ok=clip(-dx,x0+W)&&clip(dx,W-x0)&&clip(-dy,y0+W)&&clip(dy,W-y0);
   if(!ok||t1-t0<1e-6){if(q.size()>1)out.push_back(q);q.clear();continue;}auto mk=[&](double t){ox.push_back(x0+dx*t);oy.push_back(y0+dy*t);return (int)ox.size()-1;};
   if(a){if(q.empty())q.push_back(keep(n[i]));q.push_back(mk(t1));out.push_back(q);q.clear();}else if(d){if(q.size()>1)out.push_back(q);q.clear();q.push_back(mk(t0));q.push_back(keep(n[i+1]));}else{if(q.size()>1)out.push_back(q);q={mk(t0),mk(t1)};out.push_back(q);q.clear();}}
  if(q.size()>1)out.push_back(q);}
 FILE*f=fopen(v[5],"wb");int N=ox.size(),M=out.size();fwrite(&N,4,1,f);fwrite(&M,4,1,f);for(int i=0;i<N;i++){fwrite(&ox[i],4,1,f);fwrite(&oy[i],4,1,f);}for(auto&q:out){int n=q.size();fwrite(&n,4,1,f);fwrite(q.data(),4,n,f);}fclose(f);printf("%s nodes %d ways %d\n",v[1],N,M);}
