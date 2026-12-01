#include <immintrin.h>
#include <algorithm>
#include <array>
#include <cassert>
#include <bit>
#include <cstdint>
#include <climits>
#include <stdexcept>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>
#include <unordered_map>
#include <unordered_set>
#include <cstdlib>
using namespace std;
using P = array<int,7>;
using Mask = array<uint64_t,12>;
struct Run{int end,nc;vector<int> p,d;Mask bits{};};
template<class F> void eachClass(const Run&r,F action){
 for(int w=0;w<12;w++)for(uint64_t v=r.bits[w];v;v&=v-1)action(64*w+countr_zero(v));
}
uint64_t filter(const Run&r,const array<uint64_t,720>&hit,uint64_t allowed){
 for(int w=0;w<12&&allowed;w++)for(uint64_t v=r.bits[w];v&&allowed;v&=v-1)allowed&=~hit[64*w+countr_zero(v)];
 return allowed;
}
int encode(const P& p){int v=0;for(int a:p)v=v*7+a;return v;}
inline bool overlap(const Mask&a,const Mask&b){for(int k=0;k<12;k++)if(a[k]&b[k])return true;return false;}
struct alignas(32) PhaseRow{array<uint64_t,80>x;};
__attribute__((target("avx2"))) static void vectorFilter(const PhaseRow* rows,const vector<uint16_t>& keys,PhaseRow& out){
 const auto full=_mm256_set1_epi64x(-1);
 const auto last=_mm256_set_epi64x(0,(1ull<<48)-1,-1,-1);
 for(int w=0;w<80;w+=4){
  auto free=w==76?last:full;
  size_t i=0;
  for(;i+2<=keys.size();i+=2){
   const auto a=_mm256_load_si256(reinterpret_cast<const __m256i*>(rows[keys[i]].x.data()+w));
   const auto b=_mm256_load_si256(reinterpret_cast<const __m256i*>(rows[keys[i+1]].x.data()+w));
   free=_mm256_andnot_si256(_mm256_or_si256(a,b),free);
   if(_mm256_testz_si256(free,free))break;
  }
  if(i<keys.size()&&i+1==keys.size()){
   const auto a=_mm256_load_si256(reinterpret_cast<const __m256i*>(rows[keys[i]].x.data()+w));
   free=_mm256_andnot_si256(a,free);
  }
  _mm256_store_si256(reinterpret_cast<__m256i*>(out.x.data()+w),free);
 }
}
int main(int argc,char**argv){
 if(argc!=7&&argc!=8)throw runtime_error("usage: fill input.bin gap low-step split from to [literal]");
 const int gap=stoi(argv[2]),step=stoi(argv[3]),outside=12-gap;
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
 int split=stoi(argv[4]),right=10-split,lo=stoi(argv[5]),hi=stoi(argv[6]);
 if(gap<1||gap>12||(split<1||(split>5&&split!=10))||lo<0||lo>hi||(argc==8&&string(argv[7])!="literal"))throw runtime_error("bad shard");
 const bool literal=argc==8;
 ifstream f(argv[1],ios::binary);
 const bool loadRoles=getenv("HARUHI_FILL_LOAD_ROLES")!=nullptr;
 const char* exportRoles=getenv("HARUHI_FILL_EXPORT_ROLES");
 const bool compact=loadRoles||getenv("HARUHI_FILL_COMPACT")!=nullptr;
 const bool fastSkip=compact&&!getenv("HARUHI_FILL_STRICT_SCAN");
 const auto inputSize=f.seekg(0,ios::end).tellg();f.seekg(0,ios::beg);
 if(!f||inputSize<0)throw runtime_error("cannot size input");
 auto one=[&](){
  array<unsigned char,4> b{};
  if(!f.read(reinterpret_cast<char*>(b.data()),4))throw runtime_error("truncated input");
  uint32_t v=0;for(int i=0;i<4;i++)v|=uint32_t(b[i])<<(8*i);
  int64_t q=int64_t(v)-(v>INT32_MAX?(1ll<<32):0ll);
  return int(q);
 };
 const int roleMagic=0x524f4c31;
 int cachedRawA=0,cachedRawB=0;
 if(loadRoles){
  if(one()!=roleMagic||one()!=split||one()!=gap||one()!=step)
   throw runtime_error("wrong cached role header");
  cachedRawA=one();cachedRawB=one();
  if(cachedRawA<1||cachedRawB<1||cachedRawA>100000000||cachedRawB>100000000)
   throw runtime_error("bad cached raw count");
 }
 array<int,43> cap;array<array<int,43>,11> row;
 for(int&x:cap)x=one();
 for(auto&r:row)for(int&x:r)x=one();

 array<vector<Run>,11> runs;vector<Run> cachedA,cachedB;
 auto readRuns=[&](int k,int nr,vector<Run>&g){
  if(nr<0||nr>10000000)throw runtime_error("wrong run count");
  g.resize(nr);
  for(auto&r:g){
   r.end=one();const int np=one(),nc=one();
   if(r.end<0||r.end>=823543||np!=k+1||nc<0||nc>720)throw runtime_error("bad run header");
   r.p.resize(np);r.d.resize(np);r.nc=nc;
   for(int i=0;i<np;i++){int h=one();if(h<0||h>42||(!i&&h)||(i&&(h-r.p[i-1]<0||h-r.p[i-1]>42)))throw runtime_error("bad hole prefix");r.p[i]=h;}
   for(int i=0;i<np;i++){int q=one();if(q<0||q>outside||(!i&&q)||(i&&!allowed(r.p[i]-r.p[i-1],q-r.d[i-1])))throw runtime_error("bad debt prefix");r.d[i]=q;}
   {
    array<int,12> seen{};
    for(int i=1;i<np;i++){
     int d=r.d[i]-r.d[i-1];
     const int tag=shape(r.p[i]-r.p[i-1],d);
     if(tag&&++seen[tag]>quota[tag])throw runtime_error("typed shortfall");
    }
   }

   if(nc!=6*(5*k+2*r.p.back()-r.d.back())-r.p.back())throw runtime_error("bad class count");
   if(compact){
    for(auto& x:r.bits){const uint32_t a=one(),b=one();x=uint64_t(a)|(uint64_t(b)<<32);}
    if(r.bits[11]>>16)throw runtime_error("compact mask padding");
    int j=0;for(uint64_t v:r.bits)j+=popcount(v);
    if(j!=nc)throw runtime_error("bad compact class count");
   }else{
    int last=-1;
    for(int c=0;c<nc;c++){int x=one();if(x<=last||x>=720)throw runtime_error("bad class index");r.bits[x>>6]|=1ull<<(x&63);last=x;}
   }
  }
 };
 if(loadRoles){
  const int ca=one();if(ca>cachedRawA)throw runtime_error("left role count exceeds raw");
  readRuns(split,ca,cachedA);
  const int cb=one();if(cb>cachedRawB)throw runtime_error("right role count exceeds raw");
  readRuns(right,cb,cachedB);
 }else for(int k=0;k<=10;k++){
  const int nr=one();if(nr<0||nr>10000000||(!k&&nr!=1))throw runtime_error("wrong run count");
  if(k!=split&&k!=right){
   if(fastSkip){
    const int64_t bytes=int64_t(nr)*(12+8*(k+1)+96);
    const auto pos=f.tellg();
    if(pos<0||pos>inputSize||bytes>inputSize-pos||!f.seekg(bytes,ios::cur))
     throw runtime_error("truncated skipped group");
    continue;
   }

   for(int a=0;a<nr;a++){
    const int end=one(),p=one(),c=one();
    if(end<0||end>=823543||p!=k+1||c<0||c>720)throw runtime_error("bad skipped run");
    if(!f.seekg(4ll*(2*p+(compact?24:c)),ios::cur))throw runtime_error("cannot skip run");
   }
   continue;
  }
  readRuns(k,nr,runs[k]);
 }
 if(f.peek()!=EOF)throw runtime_error("trailing input");
 vector<P> all,classes; P p{0,1,2,3,4,5,6};do{all.push_back(p);if(p[0]==0)classes.push_back(p);}while(next_permutation(p.begin(),p.end()));
 vector<int> ids(823543,-1);for(int i=0;i<720;i++)ids[encode(classes[i])]=i;
 vector<array<uint16_t,720>> maps(all.size());
 for(int t=0;t<int(all.size());t++)for(int i=0;i<720;i++){
  P y,z;transform(classes[i].begin(),classes[i].end(),y.begin(),[&](int x){return all[t][x];});
  rotate_copy(y.begin(),find(y.begin(),y.end(),0),y.end(),z.begin());int j=ids[encode(z)];assert(j>=0&&j<720);maps[t][i]=j;
 }
 const bool midpoint=split==5&&getenv("HARUHI_FILL_MIDPOINT")!=nullptr;
 auto oriented=[](const Run&a,const Run&b){
  if(a.d.back()!=b.d.back())return a.d.back()<b.d.back();
  if(a.p.back()!=b.p.back())return a.p.back()<b.p.back();
  for(int i=1;i<5;i++){
   const int ld=a.d.back()-a.d[5-i],lp=a.p.back()-a.p[5-i];
   if(ld!=b.d[i])return ld<b.d[i];
   if(lp!=b.p[i])return lp<b.p[i];
  }
  return true;
 };
 auto match=[&](const Run&a,const Run&b){
  if(a.d.back()+b.d.back()!=outside||(midpoint&&!oriented(a,b)))return false;
  {
   array<int,12> seen{};
   for(const auto* r:{&a,&b})for(int j=1;j<(int)r->d.size();j++){
    const int d=r->d[j]-r->d[j-1];
    const int tag=shape(r->p[j]-r->p[j-1],d);
    if(tag)seen[tag]++;
   }
   if(seen!=quota)return false;
  }
  int h=42-a.p.back()-b.p.back();
  if(h<0||h%2!=deferredParity||5+2*h-gap<1||5+2*h-gap>cap[h])return false;
  for(int i=0;i<=split;i++)for(int j=0;j<=right;j++){
   const int x=h+a.p.back()-a.p[split-i]+b.p[j];
   if(5*(i+j+1)+2*x-(gap+a.d.back()-a.d[split-i]+b.d[j])>row[i+j][x])return false;
  }
  return true;
 };

 vector<int> ix(823543,-1);
 for(int i=0;i<5040;i++)ix[encode(all[i])]=i;
 array<int,5040> cl{},tau{},inv{},head{},tail{};
 array<array<int,6>,5040> j3{};
 array<array<int,24>,5040> j4{};
 auto packed3=[](const P& p,int start){return (p[start]*7+p[start+1])*7+p[start+2];};
 for(int i=0;i<5040;i++){
  const P& q=all[i];
  cl[i]=maps[i][0];
  P rot=q;
  rotate(rot.begin(),rot.begin()+1,rot.begin()+6);tau[i]=ix[encode(rot)];
  rotate_copy(q.begin(),q.end()-1,q.end(),rot.begin());inv[i]=ix[encode(rot)];
  head[i]=packed3(q,0);tail[i]=packed3(q,4);
  auto make=[&](int w,auto& out){
   P r;copy(q.begin()+w,q.end(),r.begin());copy(q.begin(),q.begin()+w,r.begin()+7-w);sort(r.begin()+7-w,r.end());
   int n=0;do{out[n++]=ix[encode(r)];}while(next_permutation(r.begin()+7-w,r.end()));assert(n==(int)out.size());
  };
  make(3,j3[i]);make(4,j4[i]);
 }
 struct RoleKey {
  Mask mask;array<int,11> p{},d{};
  bool operator==(const RoleKey&x)const=default;
 };
 struct RoleHash {
  size_t operator()(const RoleKey&k)const{
   uint64_t x=0xCBF29CE484222325ull;
   for(auto a:k.mask)x=(x^a)*0x100000001b3ull;
   for(int a:k.p)x=(x^a)*0x100000001b3ull;
   for(int a:k.d)x=(x^a)*0x100000001b3ull;
   return x;
  }
 };
 const bool quotient=loadRoles||exportRoles||getenv("HARUHI_FILL_QUOTIENT")!=nullptr;
 vector<Run> A,B;
 if(quotient){
  auto rep=[&](const vector<Run>&v,bool left){
   vector<Run> result;unordered_set<RoleKey,RoleHash> seen;seen.reserve(v.size());
   for(const auto&r:v){
    RoleKey k;
    copy(r.p.begin(),r.p.end(),k.p.begin());copy(r.d.begin(),r.d.end(),k.d.begin());
    if(!left||r.nc==0)k.mask=r.bits;
    else{
     const int t=ix[r.end];if(t<0)throw runtime_error("bad deferred role");P inverse;for(int j=0;j<7;j++)inverse[all[t][j]]=j;
     const auto& map=maps[ix[encode(inverse)]];k.mask.fill(0);
     eachClass(r,[&](int c){int v=map[c];k.mask[v>>6]|=1ull<<(v&63);});
    }
    if(seen.insert(k).second)result.push_back(r);
   }
   return result;
  };
  if(loadRoles){A=std::move(cachedA);B=std::move(cachedB);}
  else{A=rep(runs[split],true);B=rep(runs[right],false);}
  const int rawA=loadRoles?cachedRawA:int(runs[split].size()),rawB=loadRoles?cachedRawB:int(runs[right].size());
  if(exportRoles){
   if(loadRoles||!compact||!right)throw runtime_error("invalid role export mode");
   ofstream out(exportRoles,ios::binary|ios::trunc);
   if(!out)throw runtime_error("cannot open role export");
   const auto put=[&](uint32_t z){array<char,4>b{};for(int i=0;i<4;i++)b[i]=char((z>>(8*i))&255);out.write(b.data(),4);};
   for(int q:{roleMagic,split,gap,step,rawA,rawB})put(q);
   for(int x:cap)put(x);for(const auto& r:row)for(int x:r)put(x);
   for(const auto* v:{&A,&B}){
    put(v->size());
    for(const auto& r:*v){
     put(r.end);put(r.p.size());put(r.nc);
     for(int x:r.p)put(x);for(int x:r.d)put(x);
     for(auto x:r.bits){put(uint32_t(x));put(uint32_t(x>>32));}
    }
   }
   out.close();if(!out)throw runtime_error("writing role cache failed");
  }
  if(getenv("HARUHI_FILL_QUOTIENT_COUNTS")){
   cout<<split<<" "<<rawA<<" "<<A.size()<<" "<<rawB<<" "<<B.size()<<endl;
   return 0;
  }
 }
 const auto& aa=quotient?A:runs[split];const auto& bb=quotient?B:runs[right];
 if(hi>(int)(right?bb.size():aa.size()))throw runtime_error("shard ends beyond run count");
 for(int k=1;k<=10;k++)for(const auto&r:runs[k])if(ix[r.end]<0)throw runtime_error("invalid end permutation");
 if(loadRoles){for(const auto* v:{&A,&B})for(const Run& r:*v)if((v==&A||right)&&ix[r.end]<0)throw runtime_error("invalid cached end permutation");}
 uint64_t candidates=0,tests=0,pass=0,nodes=0;
 int mx=0,maxDepth=0,rdepth=0,H,L,endpoint,prefix[128]={};
 Mask occupied;array<uint8_t,720> marks{};
 auto has=[&](int c)->bool{return literal?marks[c]:((occupied[c>>6]>>(c&63))&1);};
 auto set=[&](int c){if(literal)marks[c]=1;else occupied[c>>6]|=1ull<<(c&63);};
 auto reset=[&](int c){if(literal)marks[c]=0;else occupied[c>>6]^=1ull<<(c&63);};
 auto dfs=[&](auto&& self,int u,int h,int r)->bool{
  nodes++;const int n=L-r+1;
  rdepth=max(rdepth,n);
  int vis[6],nv=0;bool found=false;
  for(int k=1;k<=6;k++,u=tau[u]){
   int c=cl[u];if(has(c))break;vis[nv++]=c;set(c);
   const int hr=h-6+k,lr=r-1;
   if(hr<0||hr>5*lr||lr>cap[hr])continue;
   const int used=H-hr;
   bool ok=true;for(int j=0;j<n;j++)if(n-j>cap[used-prefix[j]]){ok=false;break;}
   if(!ok)continue;
   if(!lr){if(!hr&&(endpoint<0||tail[inv[u]]==endpoint)){found=true;break;}continue;}
   prefix[n]=used;
   for(int q:j3[inv[u]])if(!has(cl[q])&&self(self,q,hr,lr)){found=true;break;}
   if(found)break;
  }
  for(int z=0;z<nv;z++){const int c=vis[z];reset(c);}
  return found;
 };
 struct Key {
  Mask mask;int exit,h,l,edge;
  bool operator==(const Key&x)const=default;
 };
 struct Hash {
  size_t operator()(const Key&k)const{
   uint64_t x=(k.exit+1)*1000000007ull+k.edge*100003ull+k.h*501ull+k.l;
   for(auto u:k.mask)x=(x^u)*0x100000001b3ull;
   return x;
  }
 };
 struct MaskHash {
  size_t operator()(const Mask& m) const {uint64_t p=0xcbf29ce484222325ull;for(auto q:m)p=(p^q)*0x100000001b3ull;return p;}
 };
 struct RawControl {int h,first,entry,tail;Mask used;};
 const char* cataloguePath=getenv("HARUHI_DEFERRED_CATALOGUE");
 const bool lookup=cataloguePath!=nullptr,lookupPrune=lookup&&getenv("HARUHI_DEFERRED_CATALOGUE_PRUNE");
 const bool control=lookup&&getenv("HARUHI_DEFERRED_CATALOGUE_CONTROL");
 uint64_t catalogueHits=0,catalogueQueries=0,embedded=0;
 array<unordered_map<Mask,vector<int>,MaskHash>,43> catalogue;
 array<int,5040> labelsInverse{};
 vector<RawControl> check;
 Mask full;full.fill(~0ull);full[11]=(1ull<<16)-1;
 if(lookup){
  P lab{4,5,6,0,1,2,3};vector<int> images;
  do{images.push_back(ix[encode(lab)]);}while(next_permutation(lab.begin()+3,lab.end()));
  assert(images.size()==24);
  for(int t=0;t<5040;t++){
   P r;for(int j=0;j<7;j++)r[all[t][j]]=j;labelsInverse[t]=ix[encode(r)];
  }
  ifstream f(cataloguePath);int v;for(int j=0;j<11;j++)for(int k=0;k<43;k++)f>>v;
  int nr;f>>nr;if(!f||nr!=2307)throw runtime_error("unexpected deferred catalogue table");
  int n=0;array<bool,43> sampled{};
  auto permText=[&](const string& w){
   if(w.size()!=7)throw runtime_error("invalid catalogue permutation");
   int bits=0;for(char x:w){if(x<'0'||x>'6')throw runtime_error("invalid label");bits|=1<<(x-'0');}
   if(bits!=127)throw runtime_error("invalid catalogue permutation");
   return ix[encode(P{w[0]-'0',w[1]-'0',w[2]-'0',w[3]-'0',w[4]-'0',w[5]-'0',w[6]-'0'})];
  };
  for(int i=0;i<nr;i++){
   int h,d,m;string ex,s;
   if(!(f>>h>>d>>ex>>m)||h<0||h>42||d<0||d>7||m<=0||m>720||m!=6*(5+2*h-d)-h)
    throw runtime_error("invalid catalogue shape");
   const int last=permText(ex);
   vector<int> cs;cs.reserve(m);Mask org{};
   for(int j=0;j<m;j++){
    if(!(f>>s))throw runtime_error("truncated catalogue chain");
    const int p=permText(s),c=cl[p];
    if(j==0&&s!="0123456")throw runtime_error("non-normalized catalogue path");
    const uint64_t b=1ull<<(c&63);
    if(org[c>>6]&b)throw runtime_error("duplicate class in catalogue path");
    org[c>>6]|=b;cs.push_back(c);
   }
   if(d!=gap||h%2!=deferredParity)continue;
   n++;
   for(int t:images){
    Mask transformed{};
    for(int c:cs){const int u=maps[t][c];transformed[u>>6]|=1ull<<(u&63);}
    const auto& p=all[last];const auto& q=all[t];
    const int edge=(q[p[4]]*7+q[p[5]])*7+q[p[6]];
    auto& v=catalogue[h][transformed];
    if(find(v.begin(),v.end(),edge)==v.end())v.push_back(edge);
    embedded++;
    if(control&&!sampled[h]){
     sampled[h]=true;
     // Undo a nontrivial frame change to make the positive control exercise normalization.
     const int frame=ix[encode(P{3,0,6,4,2,1,5})];const auto& g=all[frame];
     Mask u=full;for(int c:cs){const int z=maps[frame][maps[t][c]];u[z>>6]^=1ull<<(z&63);}
     int e=(g[q[p[4]]]*7+g[q[p[5]]])*7+g[q[p[6]]];
     check.push_back({h,frame,t,e,u});
    }
   }
  }
  if(!f||n!=(deferredParity?946:709))throw runtime_error("deferred catalogue template count does not match");
 }
 auto relabelTriple=[&](int t,int x){auto& z=all[t];return (z[x/49]*7+z[(x/7)%7])*7+z[x%7];};
 auto cataloguePossible=[&](const Key& k){
  const int t=labelsInverse[k.exit];Mask complement{};
  for(int w=0;w<12;w++)for(uint64_t z=full[w]&~k.mask[w];z;z&=z-1){
   const int c=64*w+countr_zero(z);
   const int j=maps[t][c];
   complement[j>>6]|=1ull<<(j&63);
  }
  auto it=catalogue[k.h].find(complement);
  if(it==catalogue[k.h].end())return false;
  if(k.edge<0)return true;
  const int e=relabelTriple(t,k.edge);
  return find(it->second.begin(),it->second.end(),e)!=it->second.end();
 };
 if(control){
  uint64_t count=0,negative=0,positive=0;
  for(const auto& c:check){
   for(int test=-1;test<=2;test++){
    Key k{c.used,c.first,c.h,5+2*c.h-gap,c.tail};
    if(test==-1)k.edge=-1;
    if(test==1)k.edge=(k.edge%7*7+(k.edge/7)%7)*7+k.edge/49;
    if(test==2)k.edge=(k.edge+1)%343;
    H=k.h;L=k.l;endpoint=k.edge;
    occupied=k.mask;
    if(literal)for(int c=0;c<720;c++)marks[c]=(occupied[c>>6]>>(c&63))&1;
    bool dfsFound=false;
    for(int q:j4[k.exit])if(!has(cl[q])&&dfs(dfs,q,H,L)){dfsFound=true;break;}
    if(cataloguePossible(k)!=dfsFound||(test<=0&&!dfsFound))throw runtime_error("positive catalogue control differs");
    if(dfsFound)positive++;else negative++;
    count++;
   }
  }
  cerr<<"catalogue_controls "<<count<<" "<<positive<<" "<<negative<<" "<<embedded<<endl;
  return 0;
 }
 struct LookupReport { bool active;uint64_t &tested,&found;
  ~LookupReport(){if(active)cerr<<"catalogue "<<tested<<" "<<found<<endl;}
 } lookupReport{lookup,catalogueQueries,catalogueHits};

 unordered_map<Key,pair<uint64_t,int>,Hash> cache;
 const bool memo=getenv("HARUHI_FILL_MEMO")!=nullptr;
 uint64_t actualFills=0,actualVisits=0;
 auto complete=[&](int a,int b,int t,const Mask&packed){
    ++pass;uint64_t prior=nodes;rdepth=0;
    H=42-aa[a].p.back()-bb[b].p.back();L=5+2*H-gap;endpoint=right?head[t]:-1;
    assert((int)(aa[a].nc+bb[b].nc)+6*L-H==720);
    Key key;key.exit=ix[aa[a].end];key.h=H;key.l=L;key.edge=endpoint;
    for(int x=0;x<12;x++)key.mask[x]=aa[a].bits[x]|packed[x];
    bool admitted=false;
    if(lookup){
     admitted=cataloguePossible(key);catalogueQueries++;catalogueHits+=admitted;
     if(lookupPrune&&!admitted)return false;
    }
    if(memo){
     const auto it=cache.find(key);
     if(it!=cache.end()){
      const auto [cnt,dep]=it->second;nodes+=cnt;mx=max(mx,int(cnt));maxDepth=max(maxDepth,dep);return false;
     }
    }
    actualFills++;
    if(literal){
     marks.fill(0);eachClass(aa[a],[&](int c){marks[c]=1;});
     eachClass(bb[b],[&](int i){int c=maps[t][i];assert(!marks[c]);marks[c]=1;});
    }else occupied=key.mask;
    for(int q:j4[key.exit])if(!has(cl[q])&&dfs(dfs,q,H,L)){
     if(lookup&&!admitted)throw runtime_error("catalogue incorrectly excluded a real completion");
     cout<<"FOUND "<<split<<" "<<a<<" "<<b<<" "<<t<<" "<<H<<" "<<L<<endl;return true;
    }
    if(lookup&&admitted)throw runtime_error("catalogue returned a spurious completion");
    const auto cnt=nodes-prior;actualVisits+=cnt;
    if(memo)cache.emplace(key,make_pair(cnt,rdepth));
    mx=max(mx,int(cnt));maxDepth=max(maxDepth,rdepth);return false;
 };
 if(!right){
  for(int a=lo;a<hi;a++)if(match(aa[a],bb[0])){
   ++candidates;++tests;
   if(complete(a,0,0,Mask{}))return 2;
  }
  cout<<split<<" "<<lo<<" "<<hi<<" "<<candidates<<" "<<tests<<" "<<pass<<" "<<nodes<<" "<<mx<<" "<<maxDepth<<endl;
  if(memo)cerr<<"physical "<<actualFills<<" "<<actualVisits<<endl;
  return 0;
 }
 if(lookup&&getenv("HARUHI_DEFERRED_CATALOGUE_JOIN")){
  if(!right||!loadRoles)throw runtime_error("join requires a direct-role interior split");
  struct OrbitKey{
   array<uint8_t,30> counts{};
   uint8_t holes,debt;
   bool operator==(const OrbitKey&)const=default;
  };
  struct OrbitHash{
   size_t operator()(const OrbitKey& x)const{
    uint64_t h=x.holes*43+x.debt;
    for(auto c:x.counts)h=(h^c)*0x100000001b3ull;
    return h;
   }
  };
  vector<array<Mask,30>> orbitSupport(343);
  array<vector<int>,343> frames;
  for(int t=0;t<5040;t++)frames[head[t]].push_back(t);
  for(int e=0;e<343;e++){
   if(frames[e].empty())continue;
   assert(frames[e].size()==24);
   const int d0=e/49,d1=(e/7)%7,d2=e%7;
   assert(d0!=d1&&d0!=d2&&d1!=d2);
   for(int j=0;j<720;j++){
    const auto& p=classes[j];
    array<int,7> inv;for(int i=0;i<7;i++)inv[p[i]]=i;
    const int a=(inv[d1]+7-inv[d0])%7,b=(inv[d2]+7-inv[d0])%7;
    assert(a>=1&&b>=1&&a!=b);
    const int k=5*(a-1)+(b-1)-(b>a);
    orbitSupport[e][k][j>>6]|=1ull<<(j&63);
   }
   for(const Mask& x:orbitSupport[e]){
    int n=0;for(auto z:x)n+=popcount(z);assert(n==24);
   }
  }
  auto orbit=[&](const Mask& m,int e,int h,int d){
   OrbitKey key;key.holes=h;key.debt=d;
   for(int k=0;k<30;k++)for(int w=0;w<12;w++)key.counts[k]+=popcount(m[w]&orbitSupport[e][k][w]);
   return key;
  };
  auto transformMask=[&](const Mask& m,int t){
   Mask r{};
   for(int w=0;w<12;w++)for(uint64_t z=m[w];z;z&=z-1){
    const int c=maps[t][64*w+countr_zero(z)];r[c>>6]|=1ull<<(c&63);
   }
   return r;
  };
  auto inverse=[&](int t){return labelsInverse[t];};
  // Both are necessary tests already implied by match().  They may
  // safely be applied to one role before building/computing signatures.
  const bool endCaps=getenv("HARUHI_EARLY_ENDPOINT_CAPS")!=nullptr;
  const bool midDebt=midpoint&&getenv("HARUHI_EARLY_MIDPOINT_DEBT")!=nullptr;
  const auto eligible=[&](const Run& r,bool left){
   const int q=r.d.back();
   if(midDebt&&(left ? 2*q>outside : 2*q<outside))return false;
   if(!endCaps)return true;
   const int len=int(r.p.size())-1;
   for(int j=0;j<=len;j++){
    const int h=42-(left?r.p[j]:r.p[len]-r.p[len-j]);
    const int d=12-(left?r.d[j]:r.d[len]-r.d[len-j]);
    const int n=11-j;
    if(h<0||h>42||d<0||5*n+2*h-d>row[n-1][h])return false;
   }
   return true;
  };
  uint64_t keptLeft=0,keptRight=0;
  unordered_map<OrbitKey,vector<int>,OrbitHash> index;index.reserve(hi-lo);
  const int fixed=(0*7+1)*7+2;
  array<array<bool,13>,43> exists{};
  for(int b=lo;b<hi;b++){
   const auto& r=bb[b];
   if(!eligible(r,false))continue;
   ++keptRight;
   exists[r.p.back()][r.d.back()]=true;
   index[orbit(r.bits,fixed,r.p.back(),r.d.back())].push_back(b);
  }
  struct DeferredEntry{Mask mask;const vector<int>* tails;};
  struct DeferredWork{vector<DeferredEntry> entries;vector<array<uint64_t,720>> incidence;};
  array<DeferredWork,43> work;
  for(int h=deferredParity;h<=42;h+=2){
   auto& q=work[h];q.entries.reserve(catalogue[h].size());
   for(auto& [m,tails]:catalogue[h])q.entries.push_back({m,&tails});
   q.incidence.resize((q.entries.size()+63)/64);
   for(size_t i=0;i<q.entries.size();i++)for(int w=0;w<12;w++)for(uint64_t z=q.entries[i].mask[w];z;z&=z-1)
    q.incidence[i>>6][64*w+countr_zero(z)]|=1ull<<(i&63);
  }
  auto scatterClass=[](int a,int b){return (317*a)%720<(317*b)%720;};
  uint64_t considered=0,disjoint=0,query=0,hit=0,trials=0;
  for(int a=0;a<(int)aa.size();a++){
   const auto& r=aa[a];
   if(!eligible(r,true))continue;
   ++keptLeft;
   const int invA=inverse(ix[r.end]);
   const Mask L=transformMask(r.bits,invA);
   vector<int> visited;
   for(int w=0;w<12;w++)for(uint64_t z=L[w];z;z&=z-1)visited.push_back(w*64+countr_zero(z));
   sort(visited.begin(),visited.end(),scatterClass);
   const int d=outside-r.d.back();
   for(int h=deferredParity;h<=42-r.p.back();h+=2){
    const int rH=42-r.p.back()-h;
    if(!exists[rH][d])continue;
    const auto& q=work[h];considered+=q.entries.size();
    for(size_t base=0;base<q.incidence.size();base++){
     const auto& block=q.incidence[base];
     const size_t len=min(size_t(64),q.entries.size()-base*64);
     uint64_t live=len==64?~0ull:(1ull<<len)-1;
     size_t j=0;
     for(;j+4<=visited.size()&&live;j+=4)
      live&=~(block[visited[j]]|block[visited[j+1]]|block[visited[j+2]]|block[visited[j+3]]);
     for(;j<visited.size()&&live;j++)live&=~block[visited[j]];
     while(live){
      const size_t i=base*64+countr_zero(live);live&=live-1;
      const auto& D=q.entries[i].mask;const auto& tails=*q.entries[i].tails;
      assert(!overlap(L,D));
     disjoint++;
     Mask R;for(int w=0;w<12;w++)R[w]=full[w]&~(L[w]|D[w]);
     for(int e:tails){
      query++;
      auto it=index.find(orbit(R,e,rH,d));
      if(it==index.end())continue;
      hit++;
      // The right geometry has no other external seam. Test every label
      // carrying the normalized first-three prefix to the deferred exit.
      for(int b:it->second)if(match(r,bb[b])){
       for(int t:frames[e]){
        trials++;
        if(transformMask(bb[b].bits,t)==R){
         cout<<"FOUND "<<split<<" "<<a<<" "<<b<<" "<<t<<" "<<h<<" "<<5+2*h-gap<<endl;
         return 2;
        }
       }
      }
     }
    }
    }
   }
  }
  if(endCaps||midDebt)
   cerr<<"EARLY "<<split<<" "<<aa.size()<<" "<<keptLeft<<" "<<(hi-lo)<<" "<<keptRight<<endl;
  cout<<"JOIN "<<split<<" "<<lo<<" "<<hi<<" "<<aa.size()<<" "<<index.size()<<" "<<considered<<" "<<disjoint<<" "<<query<<" "<<hit<<" "<<trials<<endl;
  return 0;
 }
 const bool leftOuter=getenv("HARUHI_FILL_LEFT")!=nullptr;
 const bool bucketed=getenv("HARUHI_FILL_BUCKETS")!=nullptr;
 const bool scatter=getenv("HARUHI_FILL_SCATTER")!=nullptr;
 const bool unroll=getenv("HARUHI_FILL_UNROLL")!=nullptr;
 const int f0=leftOuter?0:lo,f1=leftOuter?int(aa.size()):hi;
 const int g0=leftOuter?lo:0,g1=leftOuter?hi:int(aa.size());
 const auto& rsOuter=leftOuter?aa:bb;const auto& rsInner=leftOuter?bb:aa;
 struct HistoryHash {
  size_t operator()(const array<uint8_t,22>&key)const{
   uint64_t v=0xCBF29CE484222325ull;
   for(uint8_t x:key)v=(v^x)*0x100000001b3ull;
   return v;
  }
 };
 struct Groups { vector<int> idx;vector<vector<int>> member; };
 auto groups=[](const vector<Run>&rs,int begin,int end){
  Groups g;g.idx.resize(end-begin);
  unordered_map<array<uint8_t,22>,int,HistoryHash> index;
  for(int i=begin;i<end;i++){
   array<uint8_t,22> k{};
   for(int j=0;j<int(rs[i].p.size());j++){k[j]=rs[i].p[j];k[11+j]=rs[i].d[j];}
   const auto [it,newKey]=index.emplace(k,int(g.member.size()));
   if(newKey)g.member.emplace_back();
   g.idx[i-begin]=it->second;g.member[it->second].push_back(i);
  }
  return g;
 };
 Groups outer,inner;size_t pool=0;
 vector<vector<int>> compatible;vector<char> cached;
 if(bucketed){
  outer=groups(rsOuter,f0,f1);inner=groups(rsInner,g0,g1);
  compatible.resize(outer.member.size());cached.assign(outer.member.size(),0);
 }
 auto matching=[&](int f,int g){return leftOuter?match(aa[f],bb[g]):match(aa[g],bb[f]);};
 auto adj=[&](int f,vector<int>&storage)->const vector<int>& {
  if(!bucketed){for(int g=g0;g<g1;g++)if(matching(f,g))storage.push_back(g);return storage;}
  const int q=outer.idx[f-f0];
  if(cached[q])return compatible[q];
  for(const auto& block:inner.member)if(matching(f,block[0]))storage.insert(storage.end(),block.begin(),block.end());
  sort(storage.begin(),storage.end());
  if(pool+storage.size()<=3000000){pool+=storage.size();cached[q]=1;compatible[q]=std::move(storage);return compatible[q];}
  return storage;
 };
 vector<vector<uint16_t>> priority;
 if(scatter){
  priority.resize(g1-g0);
  for(int k=g0;k<g1;k++){
   auto& order=priority[k-g0];order.reserve(rsInner[k].nc);
   eachClass(rsInner[k],[&](int c){order.push_back(c);});
   sort(order.begin(),order.end(),[](int a,int b){return (317*a)%720<(317*b)%720;});
  }
 }
 auto testsAgainst=[&](int k,const array<uint64_t,720>& hit,uint64_t allowed){
  if(!scatter)return filter(rsInner[k],hit,allowed);
  const auto& p=priority[k-g0];
  if(unroll){
   size_t i=0;for(;i+4<=p.size();i+=4){
    allowed&=~(hit[p[i]]|hit[p[i+1]]|hit[p[i+2]]|hit[p[i+3]]);
    if(!allowed)return uint64_t(0);
   }
   for(;i<p.size();i++){allowed&=~hit[p[i]];if(!allowed)break;}
  }else for(int c:p){allowed&=~hit[c];if(!allowed)break;}
  return allowed;
 };
 constexpr int words=(5040+63)/64;
 vector<array<uint64_t,720>> incidence(words);
 const bool simd=scatter&&getenv("HARUHI_FILL_VECTOR")&&__builtin_cpu_supports("avx2");
 vector<PhaseRow> transp;if(simd)transp.resize(720);
 auto prepare=[&](const Run& r,size_t n){
  const bool vec=simd&&n>=8;
  vector<int> classes;classes.reserve(r.nc);eachClass(r,[&](int c){classes.push_back(c);});
  if(vec){
   for(auto& p:transp)p.x.fill(0);
   for(int t=0;t<5040;t++){
    const int w=t>>6;const uint64_t flag=1ull<<(t&63);
    const auto& map=maps[t];
    for(int c:classes)transp[map[c]].x[w]|=flag;
   }
  }else{
   for(auto& w:incidence)w.fill(0);
   for(int t=0;t<5040;t++){
    auto& hit=incidence[t>>6];const uint64_t flag=1ull<<(t&63);
    const auto& map=maps[t];
    for(int c:classes)hit[map[c]]|=flag;
   }
  }
  return vec;
 };
 auto packedRight=[&](int b,int t){
  Mask packed{};eachClass(bb[b],[&](int c){int d=maps[t][c];packed[d>>6]|=1ull<<(d&63);});
  return packed;
 };
 if(leftOuter){
  vector<int> labInverse(5040);
  for(int t=0;t<5040;t++){P p;for(int j=0;j<7;j++)p[all[t][j]]=j;labInverse[t]=ix[encode(p)];}
  for(int a=0;a<(int)aa.size();a++){
   vector<int> storage;const auto& adjacent=adj(a,storage);
   candidates+=adjacent.size();if(adjacent.empty())continue;
   tests+=5040*adjacent.size();
   const bool vec=prepare(aa[a],adjacent.size());
   for(int b:adjacent){
    PhaseRow f;if(vec)vectorFilter(transp.data(),priority[b-g0],f);
    for(int w=0;w<words;w++){
    const auto& hit=incidence[w];
    uint64_t allowed=w+1<words?~0ull:(1ull<<(5040%64))-1;
    allowed=vec?f.x[w]:testsAgainst(b,hit,allowed);
    while(allowed){
     const int t=labInverse[64*w+countr_zero(allowed)];allowed&=allowed-1;
     const auto packed=packedRight(b,t);
     assert(!overlap(aa[a].bits,packed));
     if(complete(a,b,t,packed))return 2;
    }
   }
   }
  }
  cout<<split<<" "<<lo<<" "<<hi<<" "<<candidates<<" "<<tests<<" "<<pass<<" "<<nodes<<" "<<mx<<" "<<maxDepth<<endl;
  if(memo)cerr<<"physical "<<actualFills<<" "<<actualVisits<<endl;
  return 0;
 }
 for(int b=lo;b<hi;b++){
  vector<int> storage;const auto& adjacent=adj(b,storage);
  candidates+=adjacent.size();if(adjacent.empty())continue;
  tests+=5040*adjacent.size();
  const bool vec=prepare(bb[b],adjacent.size());
  for(int a:adjacent){
   PhaseRow f;if(vec)vectorFilter(transp.data(),priority[a-g0],f);
   for(int w=0;w<words;w++){
    const auto& hit=incidence[w];uint64_t allowed=w+1<words?~0ull:(1ull<<(5040%64))-1;
    allowed=vec?f.x[w]:testsAgainst(a,hit,allowed);
    while(allowed){
     const int t=64*w+countr_zero(allowed);allowed&=allowed-1;
     const auto packed=packedRight(b,t);
     assert(!overlap(aa[a].bits,packed));
     if(complete(a,b,t,packed))return 2;
    }
   }
  }
 }
 cout<<split<<" "<<lo<<" "<<hi<<" "<<candidates<<" "<<tests<<" "<<pass<<" "<<nodes<<" "<<mx<<" "<<maxDepth<<"\n";
 if(memo)cerr<<"physical "<<actualFills<<" "<<actualVisits<<endl;
}
