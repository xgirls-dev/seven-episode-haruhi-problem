#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using P=array<int,7>; using M=array<uint64_t,12>;
struct Template{int h,d,mark,exit;vector<uint16_t> cs;};
struct Run{M bits{};int h=0,mark=0,exit=0;};
struct Placed{M bits{};int h=0,mark=0,exit=0;vector<uint16_t> cs;};
struct Key{array<uint8_t,30> counts{};uint8_t h=0,m=0;bool operator==(const Key&)const=default;};
struct Hash{size_t operator()(const Key&x)const{uint64_t h=x.h+37*x.m;for(int n:x.counts)h=(h^n)*0x100000001b3;return h;}};
int id(const P& p){int v=0;for(int a:p)v=v*7+a;return v;}
P from(const string& s){assert(s.size()==7);P p;int n=0;for(int i=0;i<7;i++){p[i]=s[i]-'0';assert(0<=p[i]&&p[i]<7);n|=1<<p[i];}assert(n==127);return p;}
P can(P p){rotate(p.begin(),find(p.begin(),p.end(),0),p.end());return p;}
template<class F> void each(const M&m,F f){for(int k=0;k<12;k++)for(uint64_t x=m[k];x;x&=x-1)f(64*k+countr_zero(x));}
void setbit(M& m,int c){assert(0<=c&&c<720);m[c>>6]|=1ull<<(c&63);}
bool overlap(const M&a,const M&b){for(int i=0;i<12;i++)if(a[i]&b[i])return true;return false;}
M unite(const M&a,const M&b){M r;for(int i=0;i<12;i++)r[i]=a[i]|b[i];return r;}
int main(int argc,char**argv){
 assert(argc==8);ifstream f(argv[1]);assert(f);
 const int da=stoi(argv[2]),db=stoi(argv[3]),par=stoi(argv[4]),lo=stoi(argv[6]),hi=stoi(argv[7]);
 const string mode=argv[5];const bool lit=mode=="literal", census=mode=="census";
 assert(lit||census||mode=="bits");assert(da<=db&&da+db==6&&(par==0||par==1)&&0<=lo&&lo<=hi&&hi<=12);
 assert(!(par&&da==1));
 array<array<int,43>,11> cap{};for(auto& r:cap)for(int& x:r)f>>x;
 vector<P> ps,classes;vector<int> pn(823543,-1),ci(823543,-1);
 P q{0,1,2,3,4,5,6};do{pn[id(q)]=ps.size();ps.push_back(q);if(!q[0]){ci[id(q)]=classes.size();classes.push_back(q);}}while(next_permutation(q.begin(),q.end()));
 assert(ps.size()==5040&&classes.size()==720);
 auto rename=[](P q,const P&p){for(int& x:q)x=p[x];return q;};
 auto triple=[](const P& p,int o){return p[o]*49+p[o+1]*7+p[o+2];};
 vector<array<uint16_t,720>> maps(5040);
 array<vector<int>,343> frames;
 vector<int> inv(5040);
 for(int t=0;t<5040;t++){
  frames[triple(ps[t],0)].push_back(t);
  P p;for(int i=0;i<7;i++)p[ps[t][i]]=i;inv[t]=pn[id(p)];
  for(int c=0;c<720;c++){int v=ci[id(can(rename(classes[c],ps[t])))];assert(v>=0);maps[t][c]=v;}
 }
 const int initial=triple(ps[0],0),afterIdentity=triple(ps[0],4);
 assert(frames[initial].size()==24&&frames[afterIdentity].size()==24);
 int n;f>>n;assert(n==25125);
 vector<Template> light,heavy;
 for(int i=0;i<n;i++){
  string x;int h,d,k;f>>h>>d>>x>>k;
  assert(0<=h&&h<=42&&0<=d&&d<=7&&k==30+11*h-6*d&&k>0);
  Template a{h,d,d>0,pn[id(from(x))],{}};
  for(int j=0;j<k;j++){f>>x;if(!j)assert(x=="0123456");int c=ci[id(can(from(x)))];assert(c>=0);a.cs.push_back(c);}
  if(!(d==0||(h%2==par&&(d==da||d==db))))continue;
  auto tmp=a.cs;sort(tmp.begin(),tmp.end());assert(adjacent_find(tmp.begin(),tmp.end())==tmp.end());
  if(d==0||d==da)light.push_back(a);
  if(d==db&&h%2==par)heavy.push_back(a);
 }
 assert(f&&!light.empty()&&!heavy.empty());
 if(da==2&&db==4&&par==1){assert(light.size()==12&&heavy.size()==231);}
 auto pose=[&](const Template& a,int t){
  Placed p; p.h=a.h;p.mark=a.mark;p.exit=pn[id(rename(ps[a.exit],ps[t]))];assert(p.exit>=0);
  for(int c:a.cs){int x=maps[t][c];setbit(p.bits,x);if(lit)p.cs.push_back(x);}return p;
 };
 vector<Placed> lightPoses;lightPoses.reserve(light.size()*5040);
 for(const auto& a:light)for(int t=0;t<5040;t++)lightPoses.push_back(pose(a,t));
 vector<Placed> heavyAtRoot,heavyAfter;
 for(const auto& a:heavy){
  heavyAtRoot.push_back(pose(a,0));
  for(int t:frames[afterIdentity])heavyAfter.push_back(pose(a,t));
 }
 array<vector<Run>,12> by;
 array<uint8_t,720> occupied{};
 array<int,12> ph{},pd{};
 auto dfs=[&](auto&&self,int depth,Run p)->void{
  by[depth].push_back(p);if(depth==11)return;
  const int past=triple(ps[p.exit],4);
  for(size_t a=0;a<light.size();a++){
   const auto& s=light[a];const int H=p.h+s.h,D=p.mark+s.mark;
   if(H>36||D>1)continue;
   bool allowed=true;
   for(int k=0;k<=depth;k++)if(5*(depth+1-k)+2*(H-ph[k])-da*(D-pd[k])>cap[depth-k][H-ph[k]]){allowed=false;break;}
   if(!allowed)continue;
   const auto step=[&](int t){
    const auto& z=lightPoses[a*5040+t];
    if(lit?any_of(z.cs.begin(),z.cs.end(),[&](int x){return occupied[x];}):overlap(z.bits,p.bits))return;
    if(lit)for(int c:z.cs)occupied[c]=1;
    ph[depth+1]=H;pd[depth+1]=D;
    self(self,depth+1,Run{unite(p.bits,z.bits),H,D,z.exit});
    if(lit)for(int c:z.cs)occupied[c]=0;
   };
   if(!depth)step(0);else for(int t:frames[past])step(t);
  }
 };
 dfs(dfs,0,Run{});
 for(int k=0;k<12;k++){uint64_t marked=0;for(auto&r:by[k])marked+=r.mark;cout<<"ROLE "<<k<<" "<<by[k].size()-marked<<" "<<marked<<endl;}
 if(census)return 0;
 vector<array<M,30>> supports(343);
 vector<array<uint8_t,720>> bins(343);
 for(int e=0;e<343;e++)if(!frames[e].empty()){
  const int a=e/49,b=e/7%7,c=e%7;
  for(int i=0;i<720;i++){
   P pp;for(int j=0;j<7;j++)pp[classes[i][j]]=j;
   const int u=(pp[b]+7-pp[a])%7,v=(pp[c]+7-pp[a])%7;
   assert(u>0&&v>0&&u!=v);
   const int k=5*(u-1)+v-1-(v>u);setbit(supports[e][k],i);
   // In the literal histogram, count unoccupied symbols proceeding around the cycle.
   int rank=0;
   for(int j=1;j<7;j++)for(int x=1;x<7;x++)if(j!=x){
    if(pp[b]==(pp[a]+j)%7&&pp[c]==(pp[a]+x)%7)bins[e][i]=rank;
    rank++;
   }
   assert(rank==30&&bins[e][i]==k);
  }
  for(const auto& x:supports[e]){int z=0;each(x,[&](int){z++;});assert(z==24);}
 }
 auto sig=[&](const M&m,int e,int h,int mark){
  Key k;k.h=h;k.m=mark;
  if(lit)each(m,[&](int c){k.counts[bins[e][c]]++;});
  else for(int j=0;j<30;j++)for(int w=0;w<12;w++)k.counts[j]+=popcount(m[w]&supports[e][j][w]);
  return k;
 };
 auto relabel=[&](const M&m,int t){M out{};each(m,[&](int c){setbit(out,maps[t][c]);});return out;};
 uint64_t invariance=0;
 for(int t=0;t<5040;t++){
  const int e=triple(ps[t],0);
  for(int c=0;c<720;c++){
   assert(bins[initial][c]==bins[e][maps[t][c]]);invariance++;
  }
 }
 cout<<"CONTROLS "<<invariance<<endl;
 M full;full.fill(~0ull);full.back()=(1ull<<16)-1;
 for(int l=lo;l<hi;l++){
  const int r=11-l;
  unordered_map<Key,vector<int>,Hash> ix;
  array<array<bool,2>,37> exists{};
  for(size_t j=0;j<by[r].size();j++){
   const auto& x=by[r][j];exists[x.h][x.mark]=true;ix[sig(x.bits,initial,x.h,x.mark)].push_back(j);
  }
  uint64_t tries=0,clear=0,coarse=0,exact=0;
  for(const auto& x:by[l]){
   const M L=relabel(x.bits,inv[x.exit]);const int mk=1-x.mark;
   if(lit){occupied.fill(0);each(L,[&](int c){occupied[c]=1;});}
   for(const auto& t:l?heavyAfter:heavyAtRoot){
    const int H=36-x.h-t.h;
    if(H<0||!exists[H][mk])continue;
    ++tries;
    if(lit?any_of(t.cs.begin(),t.cs.end(),[&](int c){return occupied[c];}):overlap(L,t.bits))continue;
    ++clear;M need;for(int w=0;w<12;w++)need[w]=full[w]&~(L[w]|t.bits[w]);
    int count=0;each(need,[&](int){count++;});assert(count==30*r+11*H-6*da*mk);
    const int end=triple(ps[t.exit],4);
    const auto it=ix.find(sig(need,end,H,mk));if(it==ix.end())continue;
    ++coarse;
    for(int k:it->second)for(int vp:frames[end]){
     const auto v=relabel(by[r][k].bits,vp);
     if(lit){
      array<uint8_t,720> listed{};each(need,[&](int c){listed[c]=1;});
      each(by[r][k].bits,[&](int c){listed[maps[vp][c]]^=1;});
      if(any_of(listed.begin(),listed.end(),[](int x){return x;}))continue;
      assert(v==need);
     }else if(v!=need)continue;
     cout<<"MATCH "<<da<<" "<<db<<" "<<par<<" "<<l<<" "<<x.h<<" "<<t.h<<" "<<H<<endl;++exact;
     if(exact>0)return 2;
    }
   }
  }
  cout<<"SPLIT "<<l<<" "<<r<<" "<<tries<<" "<<clear<<" "<<coarse<<" "<<exact<<endl;
 }
}
