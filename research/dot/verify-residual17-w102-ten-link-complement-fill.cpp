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
using namespace std;
using P = array<int,7>;
using Mask = array<uint64_t,12>;
struct Run{int end;vector<int> p,d,classes;Mask bits{};};
int encode(const P& p){int v=0;for(int a:p)v=v*7+a;return v;}
inline bool overlap(const Mask&a,const Mask&b){for(int k=0;k<12;k++)if(a[k]&b[k])return true;return false;}
int main(int argc,char**argv){
 if(argc<7||argc>9)throw runtime_error("usage: fill input.bin gap low-step split from to [literal] [odd]");
 bool literal=false,lowOdd=false;
 for(int i=7;i<argc;i++){
  const string mode=argv[i];
  if(mode=="literal"&&!literal)literal=true;
  else if(mode=="odd"&&!lowOdd)lowOdd=true;
  else throw runtime_error("bad ownership or parity mode");
 }
 const int gap=stoi(argv[2]),step=stoi(argv[3]),outside=12-gap;
 int split=stoi(argv[4]),right=10-split,lo=stoi(argv[5]),hi=stoi(argv[6]);
 if(gap<1||gap>12||step<1||outside%step||split<1||split>5||lo<0||lo>hi||(lowOdd&&outside!=step))throw runtime_error("bad shard");
 ifstream f(argv[1],ios::binary);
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
  auto&g=runs[k];g.resize(nr);
  for(auto&r:g){
   r.end=one();const int np=one(),nc=one();
   if(r.end<0||r.end>=823543||np!=k+1||nc<0||nc>720)throw runtime_error("bad run header");
   r.p.resize(np);r.d.resize(np);r.classes.resize(nc);
   for(int i=0;i<np;i++){int h=one();if(h<0||h>42||(!i&&h)||(i&&(h-r.p[i-1]<0||h-r.p[i-1]>42)))throw runtime_error("bad hole prefix");r.p[i]=h;}
   for(int i=0;i<np;i++){int q=one();if(q<0||q>outside||(!i&&q)||(i&&q!=r.d[i-1]&&q-r.d[i-1]!=step))throw runtime_error("bad debt prefix");if(i&&((r.p[i]-r.p[i-1])%2!=int(lowOdd&&q!=r.d[i-1])))throw runtime_error("wrong low-chain parity");r.d[i]=q;}
   if(nc!=6*(5*k+2*r.p.back()-r.d.back())-r.p.back())throw runtime_error("bad class count");
   int last=-1;
   for(int&x:r.classes){x=one();if(x<=last||x>=720)throw runtime_error("bad class index");r.bits[x>>6]|=1ull<<(x&63);last=x;}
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
 auto match=[&](const Run&a,const Run&b){
  if(a.d.back()+b.d.back()!=outside)return false;
  int h=42-a.p.back()-b.p.back();
  if(h<0||5+2*h-gap<1||5+2*h-gap>cap[h])return false;
  for(int i=0;i<=split;i++)for(int j=0;j<=right;j++){
   const int x=h+a.p.back()-a.p[split-i]+b.p[j];
   if(5*(i+j+1)+2*x-(gap+a.d.back()-a.d[split-i]+b.d[j])>row[i+j][x])return false;
  }
  return true;
 };
 const auto& aa=runs[split];const auto&bb=runs[right];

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
 if(hi>(int)bb.size())throw runtime_error("shard ends beyond run count");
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
   if(!lr){if(!hr&&tail[inv[u]]==endpoint){found=true;break;}continue;}
   prefix[n]=used;
   for(int q:j3[inv[u]])if(!has(cl[q])&&self(self,q,hr,lr)){found=true;break;}
   if(found)break;
  }
  for(int z=0;z<nv;z++){const int c=vis[z];reset(c);}
  return found;
 };
 for(int b=lo;b<hi;b++){
  vector<int> adjacent;for(int a=0;a<(int)aa.size();a++)if(match(aa[a],bb[b]))adjacent.push_back(a);
  candidates+=adjacent.size();if(adjacent.empty())continue;
  for(int t=0;t<5040;t++){
   Mask packed{};for(int i:bb[b].classes){int j=maps[t][i];packed[j>>6]|=1ull<<(j&63);}
   tests+=adjacent.size();
   for(int a:adjacent)if(!overlap(aa[a].bits,packed)){
    ++pass;uint64_t prior=nodes;rdepth=0;
    H=42-aa[a].p.back()-bb[b].p.back();L=5+2*H-gap;endpoint=head[t];
    assert((int)(aa[a].classes.size()+bb[b].classes.size())+6*L-H==720);
    if(literal){
     marks.fill(0);for(int c:aa[a].classes)marks[c]=1;
     for(int i:bb[b].classes){int c=maps[t][i];assert(!marks[c]);marks[c]=1;}
    }else for(int x=0;x<12;x++)occupied[x]=aa[a].bits[x]|packed[x];
    for(int q:j4[ix[aa[a].end]])if(!has(cl[q])&&dfs(dfs,q,H,L)){
     cout<<"FOUND "<<split<<" "<<a<<" "<<b<<" "<<t<<" "<<H<<" "<<L<<"\n";return 2;
    }
    mx=max(mx,int(nodes-prior));maxDepth=max(maxDepth,rdepth);
   }
  }
 }
 cout<<split<<" "<<lo<<" "<<hi<<" "<<candidates<<" "<<tests<<" "<<pass<<" "<<nodes<<" "<<mx<<" "<<maxDepth<<"\n";
}
