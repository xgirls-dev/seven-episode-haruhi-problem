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
int main(int argc,char**argv){
 if(argc!=7&&argc!=8)throw runtime_error("usage: fill input.bin gap low-step split from to [literal]");
 const int gap=stoi(argv[2]),step=stoi(argv[3]),outside=12-gap;
 const bool typed=step<=0;
 const int other=step<0&&step!=-4?-step:2,max1=step==-4?2:1;
 int split=stoi(argv[4]),right=10-split,lo=stoi(argv[5]),hi=stoi(argv[6]);
 if(gap<1||gap>12||step<-4||step==-1||(typed?outside!=max1+other:outside%step)||(split<1||(split>5&&split!=10))||lo<0||lo>hi||(argc==8&&string(argv[7])!="literal"))throw runtime_error("bad shard");
 const bool literal=argc==8;
 ifstream f(argv[1],ios::binary);
 const bool compact=getenv("HARUHI_FILL_COMPACT")!=nullptr;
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
 array<int,43> cap;array<array<int,43>,11> row;
 for(int&x:cap)x=one();
 for(auto&r:row)for(int&x:r)x=one();
 array<vector<Run>,11> runs;

 for(int k=0;k<=10;k++){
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
  auto&g=runs[k];g.resize(nr);
  for(auto&r:g){
   r.end=one();const int np=one(),nc=one();
   if(r.end<0||r.end>=823543||np!=k+1||nc<0||nc>720)throw runtime_error("bad run header");
   r.p.resize(np);r.d.resize(np);r.nc=nc;
   for(int i=0;i<np;i++){int h=one();if(h<0||h>42||(!i&&h)||(i&&(h-r.p[i-1]<0||h-r.p[i-1]>42||(h-r.p[i-1])%2)))throw runtime_error("bad hole prefix");r.p[i]=h;}
   for(int i=0;i<np;i++){int q=one();if(q<0||q>outside||(!i&&q)||(i&&q!=r.d[i-1]&&(typed?(q-r.d[i-1]!=1&&q-r.d[i-1]!=other):q-r.d[i-1]!=step)))throw runtime_error("bad debt prefix");r.d[i]=q;}
   if(typed){
    int n1=0,n2=0;for(int i=1;i<np;i++){int d=r.d[i]-r.d[i-1];n1+=(d==1);n2+=(d==other);}
    if(n1>max1||n2>1)throw runtime_error("typed shortfall");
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
  if(typed){
   int c=0;for(const auto* r:{&a,&b})for(int j=1;j<(int)r->d.size();j++)c+=(r->d[j]-r->d[j-1]==other);
   if(c!=1)return false;
  }
  int h=42-a.p.back()-b.p.back();
  if(h<0||5+2*h-gap<1||5+2*h-gap>cap[h])return false;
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
 const bool quotient=getenv("HARUHI_FILL_QUOTIENT")!=nullptr;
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
  A=rep(runs[split],true);B=rep(runs[right],false);
  if(getenv("HARUHI_FILL_QUOTIENT_COUNTS")){
   cout<<split<<" "<<runs[split].size()<<" "<<A.size()<<" "<<runs[right].size()<<" "<<B.size()<<endl;
   return 0;
  }
 }
 const auto& aa=quotient?A:runs[split];const auto& bb=quotient?B:runs[right];
 if(hi>(int)(right?bb.size():aa.size()))throw runtime_error("shard ends beyond run count");
 for(int k=1;k<=10;k++)for(const auto&r:runs[k])if(ix[r.end]<0)throw runtime_error("invalid end permutation");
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
   if(!lr){if(!hr&&(!right||tail[inv[u]]==endpoint)){found=true;break;}continue;}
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
 unordered_map<Key,pair<uint64_t,int>,Hash> cache;
 const bool memo=getenv("HARUHI_FILL_MEMO")!=nullptr;
 uint64_t actualFills=0,actualVisits=0;
 auto complete=[&](int a,int b,int t,const Mask&packed){
    ++pass;uint64_t prior=nodes;rdepth=0;
    H=42-aa[a].p.back()-bb[b].p.back();L=5+2*H-gap;endpoint=right?head[t]:-1;
    assert((int)(aa[a].nc+bb[b].nc)+6*L-H==720);
    Key key;key.exit=ix[aa[a].end];key.h=H;key.l=L;key.edge=endpoint;
    for(int x=0;x<12;x++)key.mask[x]=aa[a].bits[x]|packed[x];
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
     cout<<"FOUND "<<split<<" "<<a<<" "<<b<<" "<<t<<" "<<H<<" "<<L<<endl;return true;
    }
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
 const bool leftOuter=getenv("HARUHI_FILL_LEFT")!=nullptr;
 const bool bucketed=getenv("HARUHI_FILL_BUCKETS")!=nullptr;
 const bool scatter=getenv("HARUHI_FILL_SCATTER")!=nullptr;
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
  for(int c:priority[k-g0]){allowed&=~hit[c];if(!allowed)break;}
  return allowed;
 };
 vector<Mask> packs(5040);
 constexpr int words=(5040+63)/64;
 vector<array<uint64_t,720>> incidence(words);
 if(leftOuter){
  vector<int> labInverse(5040);
  for(int t=0;t<5040;t++){P p;for(int j=0;j<7;j++)p[all[t][j]]=j;labInverse[t]=ix[encode(p)];}
  for(int a=0;a<(int)aa.size();a++){
   vector<int> storage;const auto& adjacent=adj(a,storage);
   candidates+=adjacent.size();if(adjacent.empty())continue;
   tests+=5040*adjacent.size();
   for(auto& w:incidence)w.fill(0);
   for(int t=0;t<5040;t++){
    auto& row=incidence[t>>6];const uint64_t flag=1ull<<(t&63);
    eachClass(aa[a],[&](int c){row[maps[t][c]]|=flag;});
   }
   for(int b:adjacent)for(int w=0;w<words;w++){
    const auto& hit=incidence[w];
    uint64_t allowed=w+1<words?~0ull:(1ull<<(5040%64))-1;
    allowed=testsAgainst(b,hit,allowed);
    while(allowed){
     const int t=labInverse[64*w+countr_zero(allowed)];allowed&=allowed-1;
     Mask packed{};eachClass(bb[b],[&](int c){int d=maps[t][c];packed[d>>6]|=1ull<<(d&63);});
     assert(!overlap(aa[a].bits,packed));
     if(complete(a,b,t,packed))return 2;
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
  for(auto& w:incidence)w.fill(0);
  for(int t=0;t<5040;t++){
   auto& p=packs[t];p.fill(0);auto& row=incidence[t>>6];const uint64_t flag=1ull<<(t&63);
   eachClass(bb[b],[&](int i){int j=maps[t][i];p[j>>6]|=1ull<<(j&63);row[j]|=flag;});
  }
  for(int a:adjacent){
   for(int w=0;w<words;w++){
    const auto& hit=incidence[w];uint64_t allowed=w+1<words?~0ull:(1ull<<(5040%64))-1;
    allowed=testsAgainst(a,hit,allowed);
    while(allowed){
     const int t=64*w+countr_zero(allowed);allowed&=allowed-1;
     assert(!overlap(aa[a].bits,packs[t]));
     if(complete(a,b,t,packs[t]))return 2;
    }
   }
  }
 }
 cout<<split<<" "<<lo<<" "<<hi<<" "<<candidates<<" "<<tests<<" "<<pass<<" "<<nodes<<" "<<mx<<" "<<maxDepth<<"\n";
 if(memo)cerr<<"physical "<<actualFills<<" "<<actualVisits<<endl;
}
