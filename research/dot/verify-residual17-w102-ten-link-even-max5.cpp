#include <algorithm>
#include <array>
#include <map>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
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
 const int wantOdd=getenv("HARUHI_MAX5_TWO_ODD")?2:0;
 int lo=stoi(argv[2]),hi=stoi(argv[3]);uint64_t limit=stoull(argv[4]);
 const string mode=argc>=6?argv[5]:"bits";
 const bool af=mode=="alias-first-bits"||mode=="alias-first-literal",as=mode=="alias-second-bits"||mode=="alias-second-literal";
 if(mode!="bits"&&mode!="literal"&&!af&&!as)throw runtime_error("unknown mode");
 const bool literal=mode=="literal"||mode=="alias-first-literal"||mode=="alias-second-literal",split=argc>=8,deep=argc>=10,deeper=argc==12;
 const int from=split?stoi(argv[6]):0,to=split?stoi(argv[7]):0;
 if(split&&(hi!=lo+1||from<0||to<from))throw runtime_error("bad first-move slice");
 const int from2=deep?stoi(argv[8]):0,to2=deep?stoi(argv[9]):0;
 if(deep&&(to!=from+1||from2<0||to2<from2))throw runtime_error("bad second-move slice");
 const int from3=deeper?stoi(argv[10]):0,to3=deeper?stoi(argv[11]):0;
 if(deeper&&(to2!=from2+1||from3<0||to3<from3))throw runtime_error("bad third-move slice");
 vector<int> reps;
 if(const char* where=getenv("HARUHI_MAX5_REPS")){
  if(!split||af||as)throw runtime_error("representative filter needs an ordinary split");
  ifstream file(where);for(int j;file>>j;){if(j!=0&&j!=1)throw runtime_error("wrong representative marker");reps.push_back(j);}
  if(reps.empty()||!file.eof())throw runtime_error("bad representative file");
 }
 vector<int> reps2;
 if(const char* where=getenv("HARUHI_MAX5_SECOND_REPS")){
  if(!deep||af||as||to!=from+1)throw runtime_error("second representative filter needs one first move");
  ifstream file(where);for(int j;file>>j;){if(j!=0&&j!=1)throw runtime_error("wrong second representative marker");reps2.push_back(j);}
  if(reps2.empty()||!file.eof())throw runtime_error("bad second representative file");
 }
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
 int total;if(!(f>>total)||total<1||total>8000)throw runtime_error("wrong template count");
 vector<Chain> cat;
 for(int r=0;r<total;r++){
  Chain g;int m;string exit;f>>g.h>>g.d>>exit>>m;g.exit=praw[enc(exit)];g.classes.resize(m);
  for(int& k:g.classes){string w;f>>w;Perm q;for(int a=0;a<7;a++)q[a]=w[a]-'0';k=craw[cls(q)];}
  if(wantOdd||!(g.h%2))cat.push_back(std::move(g));
 }
 const int n=cat.size();
 if(!f||lo<0||hi>n||lo>hi||((af||as)&&hi!=lo+1)||(af&&split)||(as&&(!split||deep||to!=from+1)))throw runtime_error("bad root window");
 using Pose=array<Mask,5040>;
 array<uint64_t,8> header{0x4841525548495035ull,uint64_t(n),uint64_t(sizeof(Pose)),0xCBF29CE484222325ull,0,0,0,0};
 ifstream hfile(argv[1],ios::binary);
 for(int b;(b=hfile.get())!=EOF;)header[3]=(header[3]^b)*0x100000001b3ull;
 const char* cache=getenv("HARUHI_MAX5_POSE");
 const char* make=getenv("HARUHI_MAX5_MAKE_POSE");
 const size_t cacheBytes=sizeof(header)+sizeof(Pose)*n;
 const Pose* pose=nullptr;
 vector<Pose> storage;
 if(cache&&!make){
  int fd=open(cache,O_RDONLY);
  struct stat st{};if(fd<0||fstat(fd,&st)||uint64_t(st.st_size)!=cacheBytes)throw runtime_error("invalid pose cache size");
  const auto ptr=mmap(nullptr,cacheBytes,PROT_READ,MAP_SHARED,fd,0);close(fd);
  if(ptr==MAP_FAILED||header!=*static_cast<const array<uint64_t,8>*>(ptr))throw runtime_error("invalid pose cache header");
  pose=reinterpret_cast<const Pose*>(static_cast<const char*>(ptr)+sizeof(header));
 }else{
  storage.resize(n);pose=storage.data();
  for(int i=0;i<n;i++)for(int t=0;t<5040;t++)for(int c:cat[i].classes){int b=cm[t][c];storage[i][t][b>>6]|=1ull<<(b&63);}
  if(cache&&make){
   ofstream out(cache,ios::binary);out.write(reinterpret_cast<const char*>(header.data()),sizeof(header));
   out.write(reinterpret_cast<const char*>(pose),sizeof(Pose)*n);
   if(!out)throw runtime_error("cache write failed");
   return 0;
  }
 }
 vector<array<int,2>> shapes;int shapeID[43][6];for(auto& row:shapeID)for(auto& x:row)x=-1;
 for(const auto& g:cat)if(shapeID[g.h][g.d]<0){shapeID[g.h][g.d]=shapes.size();shapes.push_back({g.h,g.d});}
 vector<vector<vector<Edge>>> joins(n,vector<vector<Edge>>(shapes.size()));
 for(int i=0;i<n;i++){
  const Perm e=ps[cat[i].exit];Perm q;
  copy(e.begin()+4,e.end(),q.begin());copy(e.begin(),e.begin()+4,q.begin()+3);sort(q.begin()+3,q.end());
  do{const int t=praw[enc(q)];for(int j=0;j<n;j++)if(!overlap(pose[i][0],pose[j][t]))joins[i][shapeID[cat[j].h][cat[j].d]].push_back({uint16_t(j),uint16_t(t)});}while(next_permutation(q.begin()+3,q.end()));
 }
 const auto key=[](int h,int d){return 6*h+d;};
 static bool ds[258][12][43][13][2][3]{};
 for(const auto& [a,b]:shapes){
  const int lower=key(a,b);
  auto& dp=ds[lower];dp[0][0][0][0][0]=true;
  for(int k=1;k<=11;k++)for(int h=0;h<=42;h++)for(int d=0;d<=12;d++){
   const int r=5*k+2*h-d;if(r>caps[k-1][h])continue;
   for(int need=0;need<2;need++)for(int no=0;no<=wantOdd;no++)for(const auto& [nh,nd]:shapes)if(nh<=h&&nd<=d&&nh%2<=no&&(k>1||key(nh,nd)>=lower)&&dp[k-1][h-nh][d-nd][need&&nd!=5][no-nh%2]){dp[k][h][d][need][no]=true;break;}
  }
 }
 map<array<uint64_t,16>,int> keys;int ord=0;
 int lower=0;
 array<uint64_t,12> depth{};uint64_t visits=0;bool capped=false;
 array<uint8_t,720> marks{};
 int hp[12]{},debt[12]{},w_i[12]{},w_t[12]{},found=0;
 auto arith=[&](int k,int h,int d,bool has5,int odd){
  if(h>42||d>12||odd>wantOdd||!ds[lower][11-k][42-h][12-d][!has5][wantOdd-odd])return false;
  if(k==11&&key(h-hp[k-1],d-debt[k-1])<lower)return false;
  for(int j=0;j<k;j++){int x=h-hp[j];if(5*(k-j)+2*x-(d-debt[j])>caps[k-j-1][x])return false;}
  return true;
 };
 auto go=[&](auto&& self,int k,int h,int d,int i,int t,const Mask& mask,bool has5,int odd)->void{
  if(++visits>limit){capped=true;return;}
  depth[k]++;hp[k]=h;debt[k]=d;w_i[k]=i;w_t[k]=t;
  if((af&&k==2)||(as&&k==3)){
   const int end=mul[t][cat[i].exit];Perm inverse;
   for(int j=0;j<7;j++)inverse[ps[end][j]]=j;
   const int q=praw[enc(inverse)];
   array<uint64_t,16> a{};a[12]=h;a[13]=d;a[14]=odd;a[15]=has5;
   if(literal){for(int i=0;i<720;i++)if(marks[i]){const int v=cm[q][i];a[v>>6]|=1ull<<(v&63);}}
   else for(int w=0;w<12;w++)for(uint64_t v=mask[w];v;v&=v-1){const int b=cm[q][64*w+countr_zero(v)];a[b>>6]|=1ull<<(b&63);}
   auto r=keys.emplace(a,ord);cout<<"ALIAS "<<lo<<" "<<ord<<" "<<r.first->second<<endl;
   ord++;return;
  }
  if(k==11){
   found++;cout<<"FOUND";
   for(int j=1;j<=11;j++)cout<<" "<<w_i[j]<<":"<<w_t[j];
   cout<<endl;return;
  }
  for(size_t s=0;s<shapes.size();s++){
   const auto[gh,gd]=shapes[s];if(!arith(k+1,h+gh,d+gd,has5||gd==5,odd+gh%2))continue;
   for(auto e:joins[i][s]){
    int t2=mul[t][e.t];
    const auto& classes=cat[e.i].classes;const auto& map=cm[t2];
    if(literal){
     bool hit=false;for(int c:classes)if(marks[map[c]]){hit=true;break;}
     if(hit)continue;
     if(split&&k==1){const int j=moveCount++;if(j<from||j>=to||(!reps.empty()&&!reps.at(j)))continue;}
     if(deep&&k==2){const int j=moveCount2++;if(j<from2||j>=to2||(!reps2.empty()&&!reps2.at(j)))continue;}
     if(deeper&&k==3){const int j=moveCount3++;if(j<from3||j>=to3)continue;}
     for(int c:classes)marks[map[c]]=1;
     self(self,k+1,h+gh,d+gd,e.i,t2,mask,has5||gd==5,odd+gh%2);
     for(int c:classes)marks[map[c]]=0;
    }else{
     const auto& q=pose[e.i][t2];if(overlap(mask,q))continue;
     if(split&&k==1){const int j=moveCount++;if(j<from||j>=to||(!reps.empty()&&!reps.at(j)))continue;}
     if(deep&&k==2){const int j=moveCount2++;if(j<from2||j>=to2||(!reps2.empty()&&!reps2.at(j)))continue;}
     if(deeper&&k==3){const int j=moveCount3++;if(j<from3||j>=to3)continue;}
     Mask u;for(int j=0;j<12;j++)u[j]=mask[j]|q[j];
     self(self,k+1,h+gh,d+gd,e.i,t2,u,has5||gd==5,odd+gh%2);
    }
    if(capped||found)return;
   }
  }
 };
 for(int i=lo;i<hi;i++){
  const auto& g=cat[i];lower=key(g.h,g.d);if(arith(1,g.h,g.d,g.d==5,g.h%2)){if(literal)for(int c:g.classes)marks[c]=1;go(go,1,g.h,g.d,i,0,pose[i][0],g.d==5,g.h%2);if(literal)for(int c:g.classes)marks[c]=0;}
  if(capped||found)break;
 }
 cout<<n<<" "<<lo<<" "<<hi<<" "<<visits<<" "<<capped<<" "<<found;
 for(auto z:depth)cout<<" "<<z;
 if(!capped&&!found&&!reps.empty()&&moveCount!=(int)reps.size())throw runtime_error("wrong number of first ordinals");
 if(split)cout<<" "<<from<<" "<<to<<" "<<moveCount;
 if(!capped&&!found&&!reps2.empty()&&moveCount2!=(int)reps2.size())throw runtime_error("wrong number of second ordinals");
 if(deep)cout<<" "<<from2<<" "<<to2<<" "<<moveCount2;
 if(deeper)cout<<" "<<from3<<" "<<to3<<" "<<moveCount3;
 cout<<endl;
}
