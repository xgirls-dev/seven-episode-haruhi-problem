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
  assert(is_sorted(t.begin(),t.end()));++tuples;
  array<int,6>ranks{};array<int,5>seams{};array<int,3> budget=pat?array<int,3>{3,2,0}:array<int,3>{4,0,1};
  auto visit=[&](auto&&self,int used,int depth)->void{
   if(depth==6){
    ++orders;array<int,6>r{};array<int,5>j{};int nr=0,ns=0;
    r[nr++]=ranks[pos];for(int i=pos-1;i>=0;--i){r[nr++]=ranks[i];j[ns++]=seams[i];}for(int i=pos+1;i<6;++i){r[nr++]=ranks[i];j[ns++]=seams[i-1];}
    for(int n=1;n<=maxdepth;++n){P key{};for(int i=0;i<=n;++i)key[i]=r[i];for(int i=0;i<n;++i)key[4+i]=j[i];key[7]=n;pref.insert(key);}
    return;
   }
   int prev=-1;
   for(int i=0;i<6;++i){
    if(used>>i&1||t[i]==prev||(depth==pos&&t[i]!=t[0]))continue;prev=t[i];ranks[depth]=t[i];
    if(depth==0){self(self,used|1<<i,1);continue;}
    for(int j=0;j<3;++j){if(!budget[j])continue;
     auto e=adj.find({ranks[depth-1],t[i]});if(e!=adj.end()&&!e->second[j])continue;
     if(depth>=2){auto tr=tri.find({ranks[depth-2],ranks[depth-1],t[i],seams[depth-2],j+3});if(tr!=tri.end()&&!tr->second)continue;}
     --budget[j];seams[depth-1]=j+3;self(self,used|1<<i,depth+1);++budget[j];
    }
   }
  };
  visit(visit,0,0);
 }
 assert(f.eof());cerr<<"tuples "<<tuples<<" viable rank-seam orders "<<orders<<" prefix entries "<<pref.size()<<'\n';
 set<P> sorted(pref.begin(),pref.end());for(auto t:sorted){for(int i=0;i<8;++i)cout<<(i?"\t":"")<<t[i];cout<<"\n";}
}
