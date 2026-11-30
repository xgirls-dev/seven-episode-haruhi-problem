#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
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
 if(argc!=5&&argc!=6&&argc!=8&&argc!=10)throw runtime_error("usage: binary input.txt rootFrom rootTo limit [bits|literal [firstFrom firstTo [secondFrom secondTo]]]");
 int lo=stoi(argv[2]),hi=stoi(argv[3]);uint64_t limit=stoull(argv[4]);
 const string mode=argc>=6?argv[5]:"bits";
 if(mode!="bits"&&mode!="literal")throw runtime_error("unknown mode");
 const bool literal=mode=="literal",split=argc>=8,deep=argc==10;
 const int from=split?stoi(argv[6]):0,to=split?stoi(argv[7]):0;
 if(split&&(hi!=lo+1||from<0||to<from))throw runtime_error("bad first-move slice");
 const int from2=deep?stoi(argv[8]):0,to2=deep?stoi(argv[9]):0;
 if(deep&&(to!=from+1||from2<0||to2<from2))throw runtime_error("bad second-move slice");
 int moveCount=0,moveCount2=0;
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
 int n;if(!(f>>n)||n!=198)throw runtime_error("expected 198 templates");
 vector<Chain> cat(n);
 for(auto&g:cat){int m;string exit;f>>g.h>>g.d>>exit>>m;g.exit=praw[enc(exit)];g.classes.resize(m);
 for(int& k:g.classes){string w;f>>w;Perm q;for(int a=0;a<7;a++)q[a]=w[a]-'0';k=craw[cls(q)];}}
 if(!f||lo<0||hi>n||lo>hi)throw runtime_error("bad root window");
 vector<array<Mask,5040>> pose(n);
 for(int i=0;i<n;i++)for(int t=0;t<5040;t++)for(int c:cat[i].classes){int b=cm[t][c];pose[i][t][b>>6]|=1ull<<(b&63);}
 vector<array<int,2>> shapes;int shapeID[43][4];for(auto& row:shapeID)for(auto& x:row)x=-1;
 for(const auto& g:cat)if(shapeID[g.h][g.d]<0){shapeID[g.h][g.d]=shapes.size();shapes.push_back({g.h,g.d});}
 vector<vector<vector<Edge>>> joins(n,vector<vector<Edge>>(shapes.size()));
 for(int i=0;i<n;i++){
  const Perm e=ps[cat[i].exit];Perm q;
  copy(e.begin()+4,e.end(),q.begin());copy(e.begin(),e.begin()+4,q.begin()+3);sort(q.begin()+3,q.end());
  do{const int t=praw[enc(q)];for(int j=0;j<n;j++)if(!overlap(pose[i][0],pose[j][t]))joins[i][shapeID[cat[j].h][cat[j].d]].push_back({uint16_t(j),uint16_t(t)});}while(next_permutation(q.begin()+3,q.end()));
 }
 const auto key=[](int h,int d){return 4*h+d;};
 static bool ds[172][12][43][13][2][3]{};
 for(int lower=0;lower<172;lower++){
  auto& dp=ds[lower];dp[0][0][0][0][0]=true;
  for(int k=1;k<=11;k++)for(int h=0;h<=42;h++)for(int d=0;d<=12;d++){
   const int r=5*k+2*h-d;if(r>caps[k-1][h])continue;
   for(int need=0;need<2;need++)for(int no=0;no<=2;no++)for(const auto& [nh,nd]:shapes)if(nh<=h&&nd<=d&&nh%2<=no&&(k>1||key(nh,nd)>=lower)&&dp[k-1][h-nh][d-nd][need&&nd!=3][no-nh%2]){dp[k][h][d][need][no]=true;break;}
  }
 }
 int lower=0;
 array<uint64_t,12> depth{};uint64_t visits=0;bool capped=false;
 array<uint8_t,720> marks{};
 int hp[12]{},debt[12]{},w_i[12]{},w_t[12]{},found=0;
 auto arith=[&](int k,int h,int d,bool has3,int odd){
  if(h>42||d>12||odd>2||!ds[lower][11-k][42-h][12-d][!has3][2-odd])return false;
  if(k==11&&key(h-hp[k-1],d-debt[k-1])<lower)return false;
  for(int j=0;j<k;j++){int x=h-hp[j];if(5*(k-j)+2*x-(d-debt[j])>caps[k-j-1][x])return false;}
  return true;
 };
 auto go=[&](auto&& self,int k,int h,int d,int i,int t,Mask mask,bool has3,int odd)->void{
  if(++visits>limit){capped=true;return;}
  depth[k]++;hp[k]=h;debt[k]=d;w_i[k]=i;w_t[k]=t;
  if(k==11){
   found++;cout<<"FOUND";
   for(int j=1;j<=11;j++)cout<<" "<<w_i[j]<<":"<<w_t[j];
   cout<<endl;return;
  }
  for(size_t s=0;s<shapes.size();s++){
   const auto[gh,gd]=shapes[s];if(!arith(k+1,h+gh,d+gd,has3||gd==3,odd+gh%2))continue;
   for(auto e:joins[i][s]){
    int t2=mul[t][e.t];Mask m=mask;
    const auto& classes=cat[e.i].classes;const auto& map=cm[t2];
    if(literal){
     bool hit=false;for(int c:classes)if(marks[map[c]]){hit=true;break;}
     if(hit)continue;
     if(split&&k==1){const int j=moveCount++;if(j<from||j>=to)continue;}
     if(deep&&k==2){const int j=moveCount2++;if(j<from2||j>=to2)continue;}
     for(int c:classes)marks[map[c]]=1;
    }else{
     const auto& q=pose[e.i][t2];if(overlap(mask,q))continue;
     if(split&&k==1){const int j=moveCount++;if(j<from||j>=to)continue;}
     if(deep&&k==2){const int j=moveCount2++;if(j<from2||j>=to2)continue;}
     for(int j=0;j<12;j++)m[j]|=q[j];
    }
    self(self,k+1,h+gh,d+gd,e.i,t2,m,has3||gd==3,odd+gh%2);
    if(literal)for(int c:classes)marks[map[c]]=0;
    if(capped||found)return;
   }
  }
 };
 for(int i=lo;i<hi;i++){
  const auto& g=cat[i];lower=key(g.h,g.d);if(arith(1,g.h,g.d,g.d==3,g.h%2)){if(literal)for(int c:g.classes)marks[c]=1;go(go,1,g.h,g.d,i,0,pose[i][0],g.d==3,g.h%2);if(literal)for(int c:g.classes)marks[c]=0;}
  if(capped||found)break;
 }
 cout<<n<<" "<<lo<<" "<<hi<<" "<<visits<<" "<<capped<<" "<<found;
 for(auto z:depth)cout<<" "<<z;
 if(split)cout<<" "<<from<<" "<<to<<" "<<moveCount;
 if(deep)cout<<" "<<from2<<" "<<to2<<" "<<moveCount2;
 cout<<endl;
}
