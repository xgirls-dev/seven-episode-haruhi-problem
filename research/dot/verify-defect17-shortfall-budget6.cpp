#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
using Perm=array<int,7>;
using Mask=array<uint64_t,12>;
int enc(const Perm& p){int n=0;for(int d:p)n=7*n+d;return n;}
int enc(const string& p){int n=0;for(char d:p)n=7*n+d-'0';return n;}
int cls(Perm p){rotate(p.begin(),find(p.begin(),p.end(),0),p.end());return enc(p);}
bool overlap(const Mask&a,const Mask&b){for(int i=0;i<12;i++)if(a[i]&b[i])return true;return false;}
struct Chain{int h,d,exit;vector<int> classes;};
struct Edge{uint16_t i,t;};
int main(int argc,char**argv){
 if(argc!=4&&argc!=6)return 2;const int delta=stoi(argv[2]);const string mode=argv[3];if(delta<3||delta>6||(mode!="literal"&&mode!="bits"))return 2;const bool literal=mode=="literal";
 const bool third=getenv("HARUHI_SPLIT_THIRD")!=nullptr;
 const int rootOffset=argc==6?stoi(argv[4]):0,stride=argc==6?stoi(argv[5]):1;if(rootOffset<0||stride<1||rootOffset>=stride)return 2;
 ifstream f(argv[1]);if(!f)return 2;
 int caps[11][43];for(auto&r:caps)for(auto&x:r)f>>x;
 vector<Perm> ps,cs;Perm p{0,1,2,3,4,5,6};do{ps.push_back(p);if(!p[0])cs.push_back(p);}while(next_permutation(p.begin(),p.end()));
 vector<int> praw(823543,-1),craw(823543,-1);
 for(int t=0;t<5040;t++)praw[enc(ps[t])]=t;
 for(int j=0;j<720;j++)craw[enc(cs[j])]=j;
 vector<array<uint16_t,720>> cm(5040);
 vector<array<uint16_t,5040>> mul(5040);
 for(int t=0;t<5040;t++){
  for(int r=0;r<5040;r++){
   Perm q;for(int a=0;a<7;a++)q[a]=ps[t][ps[r][a]];mul[t][r]=praw[enc(q)];
  }
  for(int r=0;r<720;r++){
   Perm q;for(int a=0;a<7;a++)q[a]=ps[t][cs[r][a]];cm[t][r]=craw[cls(q)];
  }
 }
 int n;f>>n;
 vector<Chain> cat(n);
 for(auto&g:cat){int m;string exit;f>>g.h>>g.d>>exit>>m;g.exit=praw[enc(exit)];g.classes.resize(m);
 for(int& k:g.classes){string w;f>>w;Perm q;for(int a=0;a<7;a++)q[a]=w[a]-'0';k=craw[cls(q)];}}
 assert(f&&n==(delta==3?198:delta==4?652:delta==5?2307:7807));
 vector<int> denseId(n,-1);
 int ndense=0;
 if(!literal)for(int i=0;i<n;i++)if(cat[i].d<=4)denseId[i]=ndense++;
 vector<array<Mask,5040>> dense(ndense);
 auto buildPose=[&](int i,int t){
  Mask m{};for(int c:cat[i].classes){const int b=cm[t][c];m[b>>6]|=1ull<<(b&63);}return m;
 };
 vector<Mask> identity(n);
 for(int i=0;i<n;i++)identity[i]=buildPose(i,0);
 if(!literal)for(int i=0;i<n;i++)if(denseId[i]>=0)for(int t=0;t<5040;t++)dense[denseId[i]][t]=buildPose(i,t);
 struct CacheEntry{uint32_t key=0;Mask mask{};};
 constexpr size_t cap=1<<19;
 vector<CacheEntry> cache(literal?0:cap);
 auto get=[&](int i,int t)->const Mask&{
  if(!t)return identity[i];
  if(denseId[i]>=0)return dense[denseId[i]][t];
  const uint32_t u=(uint32_t(i)<<13)|uint32_t(t),key=u+1;
  uint32_t h=key;h^=h>>16;h*=0x7feb352d;h^=h>>15;h*=0x846ca68b;h^=h>>16;
  auto& a=cache[h&(cap-1)];
  if(a.key!=key){a.key=key;a.mask=buildPose(i,t);}
  return a.mask;
 };
 vector<array<int,2>> shapes;int shapeID[43][7];for(auto& row:shapeID)for(auto& x:row)x=-1;
 for(const auto& g:cat)if(shapeID[g.h][g.d]<0){shapeID[g.h][g.d]=shapes.size();shapes.push_back({g.h,g.d});}
 vector<vector<vector<Edge>>> joins(n,vector<vector<Edge>>(shapes.size()));
 if(!literal)for(int i=0;i<n;i++){
  const Perm e=ps[cat[i].exit];Perm q;
  copy(e.begin()+4,e.end(),q.begin());copy(e.begin(),e.begin()+4,q.begin()+3);sort(q.begin()+3,q.end());
  do{const int t=praw[enc(q)];for(int j=0;j<n;j++)if(cat[i].d+cat[j].d<=delta&&!overlap(identity[i],get(j,t)))joins[i][shapeID[cat[j].h][cat[j].d]].push_back({uint16_t(j),uint16_t(t)});}while(next_permutation(q.begin()+3,q.end()));
 }

 vector<array<int,24>> links(5040);
 for(int e=0;e<5040;e++){
  Perm p;const auto& q=ps[e];copy(q.begin()+4,q.end(),p.begin());copy(q.begin(),q.begin()+4,p.begin()+3);sort(p.begin()+3,p.end());
  int j=0;do{links[e][j++]=praw[enc(p)];}while(next_permutation(p.begin()+3,p.end()));assert(j==24);
 }
 // Independent literal search: filter by arithmetic only, then place in the absolute frame.
 vector<vector<vector<int>>> fit(103,vector<vector<int>>(delta+1));
 for(int h=0;h<=102;h++)for(int d=0;d<=delta;d++)for(int i=0;i<n;i++)
  if(cat[i].h<=h&&cat[i].d<=d)fit[h][d].push_back(i);
 const int entryClass=craw[cls(ps[0])];
 auto roll=[](uint64_t seed,int chain,int phase){
  uint64_t x=seed*0x9e3779b97f4a7c15ull+((uint64_t(chain)<<13)|uint64_t(phase))+1;
  x=(x^(x>>30))*0xbf58476d1ce4e5b9ull;
  x=(x^(x>>27))*0x94d049bb133111ebull;
  return x^(x>>31);
 };
 auto mine=[&](uint64_t key){return key%uint64_t(stride)==uint64_t(rootOffset);};

 uint64_t visits=1;array<array<array<uint64_t,7>,103>,18> cells{};array<uint8_t,720> occupied{};
 auto go=[&](auto&&self,int k,int h,int d,int prev,int t,const Mask&mask,uint64_t key)->void{
  if(!third||k>=3||mine(key)){
   ++visits;
   assert(k<=18&&h<=102&&d<=6);cells[k-1][h][d]++;
  }
  if(literal){
   const int end=mul[t][cat[prev].exit];
   const int room=102-h-6*k;if(room<0)return;
   for(int p:links[end]){
    const auto& m=cm[p];if(occupied[m[entryClass]])continue;
    for(int i:fit[room][delta-d]){
     const uint64_t child=third&&k<=2?roll(key,i,p):0;
     if(third&&k==2&&!mine(child))continue;
     const auto& g=cat[i];bool bad=false;for(int c:g.classes)if(occupied[m[c]]){bad=true;break;}
     if(bad)continue;
     for(int c:g.classes)occupied[m[c]]=1;
     self(self,k+1,h+g.h,d+g.d,i,p,mask,child);
     for(int c:g.classes)occupied[m[c]]=0;
    }
   }
  }else for(size_t s=0;s<shapes.size();s++){
   const auto[gh,gd]=shapes[s];if(h+gh+6*k>102||d+gd>delta)continue;
   for(auto e:joins[prev][s]){
    int p=mul[t][e.t];const uint64_t child=third&&k<=2?roll(key,e.i,p):0;
    if(third&&k==2&&!mine(child))continue;
    const auto& m=get(e.i,p);if(overlap(mask,m))continue;
    Mask u=mask;for(int j=0;j<12;j++)u[j]|=m[j];
    self(self,k+1,h+gh,d+gd,e.i,p,u,child);
   }
  }
 };
 for(int i=third?0:rootOffset;i<n;i+=third?1:stride)if(cat[i].d<=delta){
  if(literal)for(int c:cat[i].classes)occupied[c]=1;
  go(go,1,cat[i].h,cat[i].d,i,0,identity[i],third?roll(1,i,0):0);
  if(i%1000==rootOffset)cerr<<"root "<<i<<" visits "<<visits<<endl;
  if(literal)for(int c:cat[i].classes)occupied[c]=0;
 }
 map<string,uint64_t> hist;
 for(int k=1;k<=18;k++)for(int h=0;h<=102;h++)for(int d=0;d<=delta;d++)if(cells[k-1][h][d])
  hist[to_string(k)+":"+to_string(h)+":"+to_string(d)]=cells[k-1][h][d];
 cout<<visits<<" "<<hist.size()<<endl;uint32_t hash=2166136261;bool first=true;
 for(const auto&[k,v]:hist){string z=k+"="+to_string(v);if(!first)hash=(hash^10)*16777619;first=false;for(char c:z)hash=(hash^c)*16777619;cout<<z<<'\n';}
 cout<<hex<<hash<<endl;
}
