#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <sstream>
#include <unordered_set>
#include <unordered_map>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#include <cstdlib>
#include <iostream>
#include <string>
#include <stdexcept>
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
 if(argc!=5&&argc!=6&&argc!=8&&argc!=10&&argc!=12)throw runtime_error("usage: binary input.txt rootFrom rootTo limit [bits|literal [firstFrom firstTo [secondFrom secondTo [thirdFrom thirdTo]]]]");
 constexpr int wantOdd=0;
 const array<int,8> quota{9,0,0,0,0,1,0,1};
 array<int,8> used{};
 int lo=stoi(argv[2]),hi=stoi(argv[3]);uint64_t limit=stoull(argv[4]);
 const string mode=argc>=6?argv[5]:"bits";
 if(mode!="bits"&&mode!="literal")throw runtime_error("unknown mode");
 const bool literal=mode=="literal",split=argc>=8,deep=argc>=10,deeper=argc==12;
 const int from=split?stoi(argv[6]):0,to=split?stoi(argv[7]):0;
 if(split&&(hi!=lo+1||from<0||to<from))throw runtime_error("bad first-move slice");
 const int from2=deep?stoi(argv[8]):0,to2=deep?stoi(argv[9]):0;
 if(deep&&(to!=from+1||from2<0||to2<from2))throw runtime_error("bad second-move slice");
 const int from3=deeper?stoi(argv[10]):0,to3=deeper?stoi(argv[11]):0;
 if(deeper&&(to2!=from2+1||from3<0||to3<from3))throw runtime_error("bad third-move slice");
 const bool enumerateAliases=getenv("HARUHI_75_FIRST_ALIASES")!=nullptr;
 vector<uint8_t> repFlag;
 if(const char* file=getenv("HARUHI_75_FIRST_REP_FILE")){
  if(!split||deep||enumerateAliases)throw runtime_error("bad alias replay mode");
  ifstream in(file);int v;
  while(in>>v){if(v<0||v>1)throw runtime_error("bad alias flag");repFlag.push_back(v);}
  if(repFlag.empty()||!in.eof())throw runtime_error("cannot read first alias flags");
 }
 if(enumerateAliases&&(!split||deep||from))throw runtime_error("full first alias range required");
 int moveCount=0,moveCount2=0,moveCount3=0;
 ifstream f(argv[1]);if(!f)throw runtime_error("cannot read input");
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
 int total;if(!(f>>total)||total<1||total!=9766)throw runtime_error("wrong template count");
 vector<Chain> cat;
 for(int r=0;r<total;r++){
  Chain g;int m;string exit;f>>g.h>>g.d>>exit>>m;g.exit=praw[enc(exit)];g.classes.resize(m);
  for(int& k:g.classes){string w;f>>w;Perm q;for(int a=0;a<7;a++)q[a]=w[a]-'0';k=craw[cls(q)];}
  if(g.d<0||g.d>7)throw runtime_error("bad shortfall");
  if(!(g.h%2)&&quota[g.d])cat.push_back(std::move(g));
 }
 const int n=cat.size();
 if(n!=9766)throw runtime_error("wrong 7+5 catalogue");
 for(auto& g:cat)sort(g.classes.begin(),g.classes.end(),[](int a,int b){return (317*a)%720<(317*b)%720;});
 if(!f||lo<0||hi>n||lo>hi)throw runtime_error("bad root window");
 struct MaskHash{
  size_t operator()(const Mask& a)const{
   uint64_t v=0xCBF29CE484222325ull;
   for(auto x:a)v=(v^x)*0x100000001b3ull;
   return v;
  }
 };
 vector<array<int,2>> shapes;int shapeID[43][8];
 for(auto& row:shapeID)for(auto& x:row)x=-1;
 for(const auto& g:cat)if(shapeID[g.h][g.d]<0){shapeID[g.h][g.d]=shapes.size();shapes.push_back({g.h,g.d});}
 vector<vector<int>> byShape(shapes.size());
 vector<unordered_map<Mask,int,MaskHash>> masks(shapes.size());
 vector<Mask> canonical(n);
 for(int i=0;i<n;i++){
  int q=shapeID[cat[i].h][cat[i].d];
  byShape[q].push_back(i);
  for(int c:cat[i].classes)canonical[i][c>>6]|=1ull<<(c&63);
  masks[q].emplace(canonical[i],i);
 }
 const bool incidence=getenv("HARUHI_75_INCIDENCE")!=nullptr;
 vector<vector<array<uint64_t,720>>> inhibitors(shapes.size());
 if(incidence)for(int q=0;q<int(shapes.size());q++)if(byShape[q].size()>=24){
  auto& block=inhibitors[q];block.resize((byShape[q].size()+63)/64);
  for(int j=0;j<int(byShape[q].size());j++)for(int c:cat[byShape[q][j]].classes)block[j>>6][c]|=1ull<<(j&63);
 }
 array<array<int,24>,5040> junction{};array<int,5040> inverseID{};
 for(int e=0;e<5040;e++){
  const auto& p=ps[e];Perm q;
  copy(p.begin()+4,p.end(),q.begin());copy(p.begin(),p.begin()+4,q.begin()+3);sort(q.begin()+3,q.end());
  int c=0;do{junction[e][c++]=praw[enc(q)];}while(next_permutation(q.begin()+3,q.end()));assert(c==24);
  for(int j=0;j<7;j++)q[p[j]]=j;
  inverseID[e]=praw[enc(q)];
 }
 const auto key=[](int h,int d){return 8*h+d;};
 static bool ds[344][12][43][2][2]{};
 for(const auto& [a,b]:shapes){
  const int lower=key(a,b);
  auto& dp=ds[lower];dp[0][0][0][0]=true;
  for(int k=1;k<=11;k++)for(int h=0;h<=42;h++)for(int need5=0;need5<2;need5++)for(int need7=0;need7<2;need7++){
   if(need5+need7>k||k-need5-need7>9||5*k+2*h-5*need5-7*need7>caps[k-1][h])continue;
   for(const auto& [nh,nd]:shapes){
    if(nh>h||(nd==5&&!need5)||(nd==7&&!need7)||(k==1&&key(nh,nd)<lower))continue;
    if(dp[k-1][h-nh][need5-(nd==5)][need7-(nd==7)]){dp[k][h][need5][need7]=true;break;}
   }
  }
 }
 int lower=0;
 array<uint64_t,12> depth{};uint64_t visits=0;bool capped=false;
 array<uint8_t,720> marks{};
 int hp[12]{},debt[12]{},w_i[12]{},w_t[12]{},found=0;
 auto arith=[&](int k,int h,int d,int u5,int u7){
  if(h>42||d>12||u5>1||u7>1||!ds[lower][11-k][42-h][1-u5][1-u7])return false;
  if(k==11&&key(h-hp[k-1],d-debt[k-1])<lower)return false;
  for(int j=0;j<k;j++){int x=h-hp[j];if(5*(k-j)+2*x-(d-debt[j])>caps[k-j-1][x])return false;}
  return true;
 };
 constexpr size_t memoLimit=120000;
 const bool useMemo=getenv("HARUHI_MAX6_MERGE")!=nullptr;
 struct ShapeMaskHash{
  size_t operator()(const array<uint64_t,16>& a)const{
   uint64_t x=0xCBF29CE484222325ull;
   for(uint64_t u:a)x=(x^u)*0x100000001b3ull;
   return x;
  }
 };
 unordered_set<array<uint64_t,16>,ShapeMaskHash> failed;
 unordered_map<array<uint64_t,16>,int,ShapeMaskHash> alias;
 uint64_t memoTests=0,memoHits=0;
 auto go=[&](auto&& self,int k,int h,int d,int i,int t,const Mask& mask)->void{
  if(++visits>limit){capped=true;return;}
  depth[k]++;hp[k]=h;debt[k]=d;w_i[k]=i;w_t[k]=t;
  array<uint64_t,16> memoKey{};
  const bool memoHere=enumerateAliases?k==2:useMemo&&k>=(deeper?4:deep?3:2)&&k<=4;
  if(memoHere){
   const int end=mul[t][cat[i].exit];Perm inverse;
   for(int j=0;j<7;j++)inverse[ps[end][j]]=j;
   const auto& map=cm[praw[enc(inverse)]];
   for(int j=1;j<=k;j++)memoKey[11+j]=1+key(hp[j]-hp[j-1],debt[j]-debt[j-1]);
   const auto mark=[&](int c){int z=map[c];memoKey[z>>6]|=1ull<<(z&63);};
   if(literal)for(int j=0;j<720;j++){if(marks[j])mark(j);}
   else for(int w=0;w<12;w++)for(uint64_t v=mask[w];v;v&=v-1)mark(64*w+countr_zero(v));
   if(enumerateAliases){
    const int q=moveCount-1;
    const auto [it,fresh]=alias.emplace(memoKey,q);
    cout<<"ALIAS "<<q<<" "<<it->second<<"\n";
    return;
   }
   ++memoTests;
   if(failed.contains(memoKey)){++memoHits;return;}
  }
  if(k==11){
   if(used!=quota)throw runtime_error("terminal quota mismatch");
   found++;cout<<"FOUND";
   for(int j=1;j<=11;j++)cout<<" "<<w_i[j]<<":"<<w_t[j];
   cout<<endl;return;
  }
  vector<int> present;
  if(incidence){
   if(literal)for(int c=0;c<720;c++){if(marks[c])present.push_back(c);}
   else for(int w=0;w<12;w++)for(uint64_t v=mask[w];v;v&=v-1)present.push_back(64*w+countr_zero(v));
   sort(present.begin(),present.end(),[](int a,int b){return (317*a)%720<(317*b)%720;});
  }
  const int end=mul[t][cat[i].exit];
  for(size_t s=0;s<shapes.size();s++){
   const auto[gh,gd]=shapes[s];
   if(used[gd]>=quota[gd]||!arith(k+1,h+gh,d+gd,used[5]+(gd==5),used[7]+(gd==7)))continue;
   for(int t2:junction[end]){
    if(k==10){
     Mask missing{};const auto& trans=cm[inverseID[t2]];
     for(int c=0;c<720;c++)if(literal?!marks[c]:!((mask[c>>6]>>(c&63))&1)){
      const int z=trans[c];missing[z>>6]|=1ull<<(z&63);
     }
     const auto pos=masks[s].find(missing);
     if(pos!=masks[s].end()){++used[gd];self(self,k+1,h+gh,d+gd,pos->second,t2,mask);--used[gd];return;}
     continue;
    }
    const auto& map=cm[t2];
    auto place=[&](int j){
     const auto& classes=cat[j].classes;
     bool hit=false;
     if(literal){for(int c:classes)if(marks[map[c]]){hit=true;break;}}
     else for(int c:classes){const int z=map[c];if((mask[z>>6]>>(z&63))&1){hit=true;break;}}
     if(hit)return;
     if(split&&k==1){const int z=moveCount++;if(z<from||z>=to||(!repFlag.empty()&&!repFlag.at(z)))return;}
     if(deep&&k==2){const int z=moveCount2++;if(z<from2||z>=to2)return;}
     if(deeper&&k==3){const int z=moveCount3++;if(z<from3||z>=to3)return;}
     ++used[gd];
     if(literal){
      for(int c:classes)marks[map[c]]=1;
      self(self,k+1,h+gh,d+gd,j,t2,mask);
      for(int c:classes)marks[map[c]]=0;
     }else{
      Mask u=mask;
      for(int c:classes){const int z=map[c];u[z>>6]|=1ull<<(z&63);}
      self(self,k+1,h+gh,d+gd,j,t2,u);
     }
     --used[gd];
    };
    if(inhibitors[s].empty()){
     for(int j:byShape[s]){place(j);if(capped||found)return;}
    }else{
     const auto& inv=cm[inverseID[t2]];
     const auto& block=inhibitors[s];
     for(int b=0;b<int(block.size());b++){
      int count=min<int>(64,byShape[s].size()-64*b);
      uint64_t free=count==64?~0ull:(1ull<<count)-1;
      for(int c:present){free&=~block[b][inv[c]];if(!free)break;}
      for(;free;free&=free-1){
       place(byShape[s][64*b+countr_zero(free)]);
       if(capped||found)return;
      }
     }
    }
   }
  }
  if(memoHere&&failed.size()<memoLimit)failed.insert(memoKey);
 };
 for(int i=lo;i<hi;i++){
  const auto& g=cat[i];lower=key(g.h,g.d);if(arith(1,g.h,g.d,g.d==5,g.d==7)){if(literal)for(int c:g.classes)marks[c]=1;used.fill(0);used[g.d]=1;go(go,1,g.h,g.d,i,0,canonical[i]);if(literal)for(int c:g.classes)marks[c]=0;}
  if(capped||found)break;
 }
 if(!repFlag.empty()&&int(repFlag.size())!=moveCount&&!capped&&!found)throw runtime_error("wrong first representative count");
 if(useMemo)cerr<<"memo "<<memoTests<<" "<<memoHits<<" "<<failed.size()<<endl;
 cout<<n<<" "<<lo<<" "<<hi<<" "<<visits<<" "<<capped<<" "<<found;
 for(auto z:depth)cout<<" "<<z;
 if(split)cout<<" "<<from<<" "<<to<<" "<<moveCount;
 if(deep)cout<<" "<<from2<<" "<<to2<<" "<<moveCount2;
 if(deeper)cout<<" "<<from3<<" "<<to3<<" "<<moveCount3;
 cout<<endl;
}
