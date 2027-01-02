#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
#include <unordered_set>
#include <set>
#include <cstdint>
using namespace std;
map<pair<int,int>,array<int,3>> adj;
map<array<int,5>,bool> tri;
using P=array<int,8>; // four rank slots followed by three seam slots and depth
struct Hash{size_t operator()(const P&x)const{uint64_t h=1469598103934665603ULL;for(int v:x){h^=v;h*=1099511628211ULL;}return h;}};
unordered_set<P,Hash> pref;
int main(int argc,char**argv){
 assert(argc==7);int pat=stoi(argv[4]),pos=stoi(argv[5]),maxdepth=stoi(argv[6]);assert(0<=pat&&pat<=1&&0<=pos&&pos<=2&&1<=maxdepth&&maxdepth<=3);
 ifstream a(argv[1]),b(argv[2]),f(argv[3]);string hdr;getline(a,hdr);int l,r,x,y,z;while(a>>l>>r>>x>>y>>z)assert(adj.emplace(make_pair(l,r),array<int,3>{x,y,z}).second);assert(a.eof());getline(b,hdr);int c,j,k,v;while(b>>l>>r>>c>>j>>k>>v)assert(tri.emplace(array<int,5>{l,r,c,j,k},bool(v)).second);assert(b.eof());
 array<int,6>t;
 uint64_t tuples=0,orders=0;
 while(f>>t[0]>>t[1]>>t[2]>>t[3]>>t[4]>>t[5]){
  assert(is_sorted(t.begin(),t.end()));++tuples;array<int,6>p=t;array<int,5> seam=pat?array<int,5>{3,3,3,4,4}:array<int,5>{3,3,3,3,5};
  do{
   if(p[pos]!=t[0])continue;
   array<array<int,3>,5> edge;
   int must=0,canAlt=0,alt=pat?4:5;bool impossible=false;
   for(int i=0;i<5;++i){auto it=adj.find({p[i],p[i+1]});edge[i]=it==adj.end()?array<int,3>{1,1,1}:it->second;auto e=edge[i];if(!e[0]&&!e[alt-3]){impossible=true;break;}must+=!e[0];canAlt+=e[alt-3];}
   if(impossible||must>(pat?2:1)||canAlt<(pat?2:1))continue;
   auto j=seam;
   do{
    bool ok=true;for(int i=0;i<5;++i)if(!edge[i][j[i]-3]){ok=false;break;}
    if(!ok)continue;
    for(int i=0;i<4;++i){auto it=tri.find({p[i],p[i+1],p[i+2],j[i],j[i+1]});if(it!=tri.end()&&!it->second){ok=false;break;}}
    if(!ok)continue;++orders;
    array<int,6>ranks{};array<int,5>js{};int nr=0,ns=0;
    ranks[nr++]=p[pos];for(int i=pos-1;i>=0;--i){ranks[nr++]=p[i];js[ns++]=j[i];}for(int i=pos+1;i<6;++i){ranks[nr++]=p[i];js[ns++]=j[i-1];}
    for(int depth=1;depth<=maxdepth;++depth){P key{};for(int i=0;i<=depth;++i)key[i]=ranks[i];for(int i=0;i<depth;++i)key[4+i]=js[i];key[7]=depth;pref.insert(key);}
   }while(next_permutation(j.begin(),j.end()));
  }while(next_permutation(p.begin(),p.end()));
 }
 assert(f.eof());cerr<<"tuples "<<tuples<<" viable rank-seam orders "<<orders<<" prefix entries "<<pref.size()<<'\n';
 set<P> sorted(pref.begin(),pref.end());for(auto t:sorted){for(int i=0;i<8;++i)cout<<(i?"\t":"")<<t[i];cout<<"\n";}
}
