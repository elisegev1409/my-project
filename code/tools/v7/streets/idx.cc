// lists every city of the open street collection: file, name, date, box, points, streets.  g++ -O2 -o idx idx.cc && ./idx folder > list.tsv
#include <cstdio>
#include <cstdint>
#include <cstring>
#include <string>
#include <vector>
#include <algorithm>
#include <dirent.h>
using namespace std;typedef const unsigned char*B;
static uint64_t vi(B&p){uint64_t r=0;int s=0;while(*p&128){r|=(uint64_t)(*p&127)<<s;s+=7;p++;}r|=(uint64_t)*p<<s;p++;return r;}
int main(int c,char**v){DIR*d=opendir(v[1]);vector<string>f;while(auto e=readdir(d))if(strstr(e->d_name,".pbf"))f.push_back(e->d_name);sort(f.begin(),f.end());
 for(auto&n:f){string q=string(v[1])+"/"+n;FILE*h=fopen(q.c_str(),"rb");fseek(h,0,2);long z=ftell(h);rewind(h);vector<unsigned char>b(z+16);if(fread(b.data(),1,z,h)!=(size_t)z)continue;fclose(h);B p=b.data(),e=p+z;string name,date;long N=0,W=0;vector<float>la,lo;
  while(p<e){uint64_t t=vi(p);int k=t>>3,w=t&7;if(w==2){uint64_t l=vi(p);B s=p;p+=l;if(k==2)name.assign((const char*)s,l);if(k==3)date.assign((const char*)s,l);if(k==6)W++;if(k==5){N++;B g=s+l;float a=0,o=0;while(s<g){uint64_t t2=vi(s);if((t2&7)==0)vi(s);else if((t2&7)==5){float x;memcpy(&x,s,4);s+=4;if((t2>>3)==2)a=x;else o=x;}else break;}la.push_back(a);lo.push_back(o);}}else if(w==0)vi(p);else break;}
  for(auto&x:name)if(x=='\t'||x=='\n')x=' ';float a0=99,a1=-99,o0=199,o1=-199;for(size_t i=0;i<la.size();i++){a0=min(a0,la[i]);a1=max(a1,la[i]);o0=min(o0,lo[i]);o1=max(o1,lo[i]);}
  printf("%s\t%s\t%s\t%ld\t%ld\t%.4f\t%.4f\t%.4f\t%.4f\n",n.c_str(),name.c_str(),date.c_str(),N,W,a0,o0,a1,o1);}
}
