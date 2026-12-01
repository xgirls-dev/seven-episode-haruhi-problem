#include <algorithm>
#include <immintrin.h>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <cstdlib>
#include <cerrno>
#include <cstring>
#include <filesystem>
#include <fcntl.h>
#include <unistd.h>
#include <stdexcept>
#include <unordered_set>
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
using HitBlock=array<array<uint64_t,4>,720>;
__attribute__((target("avx2"))) array<uint64_t,4> scanBlock(
 const HitBlock& block,const vector<uint16_t>& occupied,const array<uint64_t,4>& init){
 auto live=_mm256_loadu_si256(reinterpret_cast<const __m256i*>(init.data()));
 size_t j=0;
 for(;j+2<=occupied.size();j+=2){
  const auto a=_mm256_loadu_si256(reinterpret_cast<const __m256i*>(block[occupied[j]].data()));
  const auto b=_mm256_loadu_si256(reinterpret_cast<const __m256i*>(block[occupied[j+1]].data()));
  live=_mm256_andnot_si256(_mm256_or_si256(a,b),live);
  if(_mm256_testz_si256(live,live))break;
 }
 if(j+1==occupied.size()){
  const auto a=_mm256_loadu_si256(reinterpret_cast<const __m256i*>(block[occupied[j]].data()));
  live=_mm256_andnot_si256(a,live);
 }
 array<uint64_t,4> out{};
 _mm256_storeu_si256(reinterpret_cast<__m256i*>(out.data()),live);
 return out;
}
int main(int argc,char**argv){
 if(argc!=8)return 2;
 ifstream f(argv[1]);const string output=argv[2],mode=argv[3];
 if(!f||(mode!="bits"&&mode!="literal"))return 2;
 const bool literal=mode=="literal";
 const int split=stoi(argv[4]),right=10-split,gap=stoi(argv[5]),step=stoi(argv[6]),debt=12-gap,maxDepth=max(split,right);
 const bool typed=step<=0,compare=getenv("HARUHI_COMPARE_PACKED")!=nullptr;
 const int scopeCheck=stoi(argv[7]);
 if(split<1||(split>5&&split!=10))return 2;
 if(scopeCheck!=10||gap<5||gap>12)return 2;
 // Profile code -100-k indexes the lexicographic odd pair and descending partition order.
 const int shapeTable[25][13]={
  {0,0,0,0,1,0,0,0,0,2,0,0,0},
  {0,0,1,1,0,0,0,0,0,2,0,0,0},
  {0,0,3,0,0,0,0,0,0,2,0,0,0},
  {0,0,0,1,0,0,0,0,0,1,1,0,0},
  {0,0,2,0,0,0,0,0,0,1,1,0,0},
  {0,0,1,0,0,0,0,0,0,1,0,1,0},
  {0,0,0,0,0,0,0,0,0,1,0,0,1},
  {1,0,1,0,0,1,0,0,0,1,0,0,0},
  {1,0,0,1,1,0,0,0,0,1,0,0,0},
  {1,0,2,0,1,0,0,0,0,1,0,0,0},
  {1,0,1,2,0,0,0,0,0,1,0,0,0},
  {1,0,3,1,0,0,0,0,0,1,0,0,0},
  {1,0,5,0,0,0,0,0,0,1,0,0,0},
  {0,0,1,0,0,0,0,0,0,0,2,0,0},
  {0,0,0,0,0,0,0,0,0,0,1,1,0},
  {1,0,0,0,0,1,0,0,0,0,1,0,0},
  {1,0,1,0,1,0,0,0,0,0,1,0,0},
  {1,0,0,2,0,0,0,0,0,0,1,0,0},
  {1,0,2,1,0,0,0,0,0,0,1,0,0},
  {1,0,4,0,0,0,0,0,0,0,1,0,0},
  {1,0,0,0,1,0,0,0,0,0,0,1,0},
  {1,0,1,1,0,0,0,0,0,0,0,1,0},
  {1,0,3,0,0,0,0,0,0,0,0,1,0},
  {1,0,0,1,0,0,0,0,0,0,0,0,1},
  {1,0,2,0,0,0,0,0,0,0,0,0,1},
 };
 const int slot=step==-35?14:-100-step;
 if(gap!=5||slot<0||slot>=25)throw runtime_error("bad two-odd maximum-five profile");
 const int deferredParity=shapeTable[slot][0];
 array<int,12> quota{};
 for(int k=0;k<12;k++)quota[k]=shapeTable[slot][1+k];
 auto shape=[](int holes,int d){return 6*(holes%2)+d;};
 auto allowed=[&](int h,int d){return d>=0&&d<=5&&(shape(h,d)==0||quota[shape(h,d)]>0);};
 if(maxDepth<1||maxDepth>10||debt<0||debt>7)return 2;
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
 vector<Chain> cat;
 for(int g=0;g<n;g++){
  Chain row;int m;string exit;f>>row.h>>row.d>>exit>>m;
  row.exit=praw[enc(exit)];row.classes.resize(m);
  for(int& k:row.classes){string w;f>>w;Perm q;for(int a=0;a<7;a++)q[a]=w[a]-'0';k=craw[cls(q)];}
  if(allowed(row.h,row.d))cat.push_back(std::move(row));
 }
 assert(f&&(n==652||n==9766||n==12771||n==2307)&&!cat.empty());n=cat.size();
 struct ShapeGroup{int begin,end,h,d,tag;};
 vector<ShapeGroup> groups;
 for(int j=0;j<n;){
  const auto& c=cat[j];
  int k=j+1;
  while(k<n&&cat[k].h==c.h&&cat[k].d==c.d)k++;
  groups.push_back({j,k,c.h,c.d,shape(c.h,c.d)});
  j=k;
 }
 // Ignore geometry for this necessary completion test, but keep exact
 // remaining part counts and possible hole sums. The deferred chain is
 // bounded from above by the pinned zero-link row caps.
 constexpr uint64_t capH=(1ull<<43)-1;
 array<uint64_t,12> sizes{};
 for(const auto& r:cat)sizes[shape(r.h,r.d)]|=1ull<<r.h;
 uint64_t deferred=0;
 for(int h=deferredParity;h<=42;h+=2){
  const int rows=5+2*h-gap;
  if(rows>0&&rows<=caps[0][h])deferred|=1ull<<h;
 }
 auto convolution=[](uint64_t a,uint64_t b){
  uint64_t r=0;
  while(b){const int k=countr_zero(b);b&=b-1;r|=a<<k;}
  return r&((1ull<<43)-1);
 };
 int states=1;array<int,12> radix{};
 for(int d=1;d<12;d++){radix[d]=states;states*=quota[d]+1;}
 vector<vector<uint64_t>> possible(11,vector<uint64_t>(states));
 for(int i=0;i<states;i++){
  uint64_t t=deferred;
  int marks=0;
  for(int d=1;d<12;d++){
   const int remain=quota[d]-(i/radix[d])%(quota[d]+1);
   marks+=remain;
   for(int j=0;j<remain;j++)t=convolution(t,sizes[d]);
  }
  for(int k=10-marks;k>=0;k--){
   possible[k][i]=t;
   t=convolution(t,sizes[0]);
  }
 }
 const bool arithPrune=!getenv("HARUHI_NO_ARITHMETIC_PRUNE");
 // All noninitial seams have the same 24 placements after relabelling
 // by the inverse of their lexicographically first allowed start.
 const bool seam=getenv("HARUHI_BUILD_SEAM_FRAME")&&!literal;
 vector<array<Mask,5040>> pose;
 if(!seam&&!literal){
  pose.resize(n);
  for(int i=0;i<n;i++)for(int t=0;t<5040;t++)for(int c:cat[i].classes){int b=cm[t][c];pose[i][t][b>>6]|=1ull<<(b&63);}
 }
 vector<array<int,24>> links(5040);
 for(int e=0;e<5040;e++){
  Perm p;const auto& q=ps[e];copy(q.begin()+4,q.end(),p.begin());copy(q.begin(),q.begin()+4,p.begin()+3);sort(p.begin()+3,p.end());
  int j=0;do{links[e][j++]=praw[enc(p)];}while(next_permutation(p.begin()+3,p.end()));assert(j==24);
 }
 array<int,24> local{};
 vector<array<Mask,24>> localPose;
 if(seam){
  int j=0;Perm p{0,1,2,3,4,5,6};
  do{local[j++]=praw[enc(p)];}while(next_permutation(p.begin()+3,p.end()));
  assert(j==24&&local[0]==0);
  for(int e=0;e<5040;e++)for(int a=0;a<24;a++)
   if(mul[links[e][0]][local[a]]!=links[e][a])throw runtime_error("seam frame changes placement order");
  localPose.resize(n);
  for(int i=0;i<n;i++)for(int a=0;a<24;a++)for(int c:cat[i].classes){
   const int b=cm[local[a]][c];localPose[i][a][b>>6]|=1ull<<(b&63);
  }
 }
 const bool incidence=seam&&getenv("HARUHI_BUILD_SEAM_INCIDENCE")&&__builtin_cpu_supports("avx2");
 auto scatter=[](int c){return (317*c)%720;};
 struct IncidenceGroup{vector<HitBlock> blocks;vector<array<uint64_t,4>> initial;};
 vector<IncidenceGroup> incidences(groups.size());
 if(incidence)for(size_t gi=0;gi<groups.size();gi++){
  const auto& g=groups[gi];if(g.end-g.begin<8)continue;
  auto& z=incidences[gi];
  const int n=24*(g.end-g.begin);
  z.blocks.resize((n+255)/256);z.initial.resize(z.blocks.size());
  for(int i=0;i<n;i++){
   z.initial[i>>8][(i>>6)&3]|=1ull<<(i&63);
   const auto& m=localPose[g.begin+i/24][i%24];
   for(int w=0;w<12;w++)for(uint64_t b=m[w];b;b&=b-1){
    const int c=scatter(64*w+countr_zero(b));
    z.blocks[i>>8][c][(i>>6)&3]|=1ull<<(i&63);
   }
  }
 }
 auto remap=[&](const Mask& mask,int t){
  Mask dst{};
  for(int w=0;w<12;w++)for(uint64_t b=mask[w];b;b&=b-1){
   const int c=cm[t][64*w+countr_zero(b)];dst[c>>6]|=1ull<<(c&63);
  }
  return dst;
 };
 struct RoleKey {
  Mask m{};array<int,11> h{},d{};
  bool operator==(const RoleKey&x)const=default;
 };
 struct RoleHash {
  size_t operator()(const RoleKey& k) const{
   uint64_t x=0xCBF29CE484222325ull;
   for(auto v:k.m)x=(x^v)*0x100000001b3ull;
   for(int v:k.h)x=(x^v)*0x100000001b3ull;
   for(int v:k.d)x=(x^v)*0x100000001b3ull;
   return x;
  }
 };
 array<array<unordered_set<RoleKey,RoleHash>,11>,2> seen;
 array<array<vector<unsigned char>,11>,2> rows;
 array<uint64_t,11> census{};
 array<int,11> hh{},dd{};
 array<uint8_t,720> occupied{};
 array<int,5040> inv{};
 for(int i=0;i<5040;i++){
  Perm u;for(int j=0;j<7;j++)u[ps[i][j]]=j;
  inv[i]=praw[enc(u)];
 }
 auto put=[](vector<unsigned char>& a,uint32_t z){
  for(int i=0;i<4;i++)a.push_back((z>>(8*i))&255);
 };
 auto add=[&](int side,int k,int ix,int nc,const Mask& data){
  RoleKey key;
  key.h=hh;key.d=dd;for(int j=k+1;j<=10;j++)key.h[j]=key.d[j]=0;
  if(!side&&k){
   key.m.fill(0);const auto& map=cm[inv[ix]];
   for(int j=0;j<12;j++)for(uint64_t b=data[j];b;b&=b-1){int q=map[j*64+countr_zero(b)];key.m[q>>6]|=1ull<<(q&63);}
  }else key.m=data;
  if(!seen[side][k].insert(key).second)return;
  auto& out=rows[side][k];
  put(out,k?enc(ps[ix]):0);put(out,k+1);put(out,nc);
  for(int j=0;j<=k;j++)put(out,hh[j]);for(int j=0;j<=k;j++)put(out,dd[j]);
  for(uint64_t u:data){put(out,uint32_t(u));put(out,uint32_t(u>>32));}
 };
 auto good=[&](int k,int h,int d){
  if(h>42||d>debt)return false;
  for(int j=0;j<k;j++){int x=h-hh[j];if(5*(k-j)+2*x-(d-dd[j])>caps[k-j-1][x])return false;}
  return true;
 };
 const bool countOnly=getenv("HARUHI_COUNT_ONLY")!=nullptr;
 array<int,12> used{};
 auto go=[&](auto&&self,int k,int h,int d,int ix,const Mask&mask,int shapeState)->void{
  if(arithPrune&&!(possible[k][shapeState]&(1ull<<(42-h))))return;
  ++census[k];hh[k]=h;dd[k]=d;
  if(!countOnly){
   const int nc=30*k+11*h-6*d;
   Mask data;
   if(literal){data.fill(0);for(int j=0;j<720;j++)if(occupied[j])data[j>>6]|=1ull<<(j&63);}
   else data=mask;
   int cnt=0;for(uint64_t q:data)cnt+=popcount(q);assert(cnt==nc);
   if(k==split)add(0,k,ix,nc,data);
   if(k==right)add(1,k,ix,nc,data);
  }
  if(k==maxDepth)return;
  const int frame=seam&&k?links[ix][0]:0;
  Mask frameMask{};
  bool ready=false,scatterReady=false;
  vector<uint16_t> scatteredList;
  for(const auto& sg:groups){
   const int tag=sg.tag;
   if(tag&&used[tag]>=quota[tag])continue;
   const int nextState=shapeState+radix[tag];
   if(!good(k+1,h+sg.h,d+sg.d))continue;
   if(arithPrune&&!(possible[k+1][nextState]&(1ull<<(42-h-sg.h))))continue;
   if(seam&&!ready){
    frameMask=remap(mask,inv[frame]);ready=true;
   }
   if(tag)used[tag]++;
   const auto& il=incidences[&sg-groups.data()];
   if(k&&!il.blocks.empty()){
    if(!scatterReady){
     Mask scatterMask{};
     for(int w=0;w<12;w++)for(uint64_t b=frameMask[w];b;b&=b-1){
      const int c=scatter(64*w+countr_zero(b));scatterMask[c>>6]|=1ull<<(c&63);
     }
     for(int w=0;w<12;w++)for(uint64_t b=scatterMask[w];b;b&=b-1)
      scatteredList.push_back(64*w+countr_zero(b));
     scatterReady=true;
    }
    for(size_t q=0;q<il.blocks.size();q++){
     const auto live=scanBlock(il.blocks[q],scatteredList,il.initial[q]);
     for(int w=0;w<4;w++)for(uint64_t b=live[w];b;b&=b-1){
      const int idx=256*q+64*w+countr_zero(b);
      const int j=sg.begin+idx/24,a=idx%24,t=links[ix][a];
      const auto& g=cat[j];
      assert(!overlap(frameMask,localPose[j][a]));
      Mask u=mask;
      const auto& mp=cm[t];
      for(int c:g.classes){const int z=mp[c];u[z>>6]|=1ull<<(z&63);}
      self(self,k+1,h+g.h,d+g.d,mul[t][g.exit],u,nextState);
     }
    }
    if(tag)used[tag]--;
    continue;
   }
   for(int j=sg.begin;j<sg.end;j++){
   const auto& g=cat[j];
   for(int a=0;a<(k?24:1);a++){
    int t=k?links[ix][a]:0, e=mul[t][g.exit];
    if(literal){
     bool bad=false;for(int c:g.classes)if(occupied[cm[t][c]]){bad=true;break;}if(bad)continue;
     for(int c:g.classes)occupied[cm[t][c]]=1;
     self(self,k+1,h+g.h,d+g.d,e,mask,nextState);
     for(int c:g.classes)occupied[cm[t][c]]=0;
    }else if(seam){
     if(overlap(frameMask,localPose[j][a]))continue;
     Mask u=mask;
     const auto& mp=cm[t];
     for(int c:g.classes){const int z=mp[c];u[z>>6]|=1ull<<(z&63);}
     self(self,k+1,h+g.h,d+g.d,e,u,nextState);
    }else{
     const auto& m=pose[j][t];if(overlap(mask,m))continue;
     Mask u;for(int q=0;q<12;q++)u[q]=mask[q]|m[q];
     self(self,k+1,h+g.h,d+g.d,e,u,nextState);
    }
   }
   }
   if(tag)used[tag]--;
  }
 };
 go(go,0,0,0,0,Mask{},0);
 if(countOnly){
  for(int k=0;k<=10;k++)cout<<k<<" "<<census[k]<<endl;
  return 0;
 }
 const int magic=0x524f4c31;
 const filesystem::path folder(output);
 if(compare&&!filesystem::is_directory(folder))throw runtime_error("missing comparison role directory");
 if(!compare)filesystem::create_directories(folder);
 for(int chosen:{split}){
 const int split=chosen;
 const int right=10-split;
 const string output=(folder/(to_string(split)+".bin")).string();
 vector<unsigned char> header;
 for(int x:{magic,split,gap,step,int(census[split]),int(census[right])})put(header,x);
 for(int x:caps[0])put(header,x);for(const auto&r:caps)for(int x:r)put(header,x);
 ofstream out;
 ifstream in;
 if(compare){in.open(output,ios::binary);if(!in)throw runtime_error("cannot open comparison");}
 else{if(filesystem::exists(output))throw runtime_error("output already exists");
      out.open(output,ios::binary);if(!out)throw runtime_error("cannot open output");}
 auto emit=[&](const vector<unsigned char>& b){
  if(compare){
   vector<unsigned char> buf(1u<<20);
   for(size_t i=0;i<b.size();i+=buf.size()){
    const size_t n=min(buf.size(),b.size()-i);
    if(!in.read(reinterpret_cast<char*>(buf.data()),n)||memcmp(b.data()+i,buf.data(),n))
     throw runtime_error("byte comparison mismatch");
   }
  }else{out.write(reinterpret_cast<const char*>(b.data()),b.size());if(!out)throw runtime_error("role write failed");}
 };
 emit(header);
 for(int k=0;k<2;k++){
  const int depth=k==0?split:right;
  vector<unsigned char> c;put(c,seen[k][depth].size());emit(c);emit(rows[k][depth]);
 }
 if(compare){if(in.peek()!=EOF)throw runtime_error("trailing comparison bytes");}
 else{out.close();if(!out)throw runtime_error("role close failed");}
 cout<<split<<" "<<census[split]<<" "<<seen[0][split].size()<<" "<<census[right]<<" "<<seen[1][right].size()<<endl;
 }
}
