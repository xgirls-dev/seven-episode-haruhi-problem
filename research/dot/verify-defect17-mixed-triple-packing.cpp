#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Perm=array<int,7>;
using Mask=array<uint64_t,12>;
int encode(const Perm& p){int n=0;for(int x:p)n=7*n+x;return n;}
int cid(Perm p){rotate(p.begin(),find(p.begin(),p.end(),0),p.end());return encode(p);}
bool hit(const Mask&a,const Mask&b){for(int i=0;i<12;i++)if(a[i]&b[i])return true;return false;}
struct Type{int s,h,r;vector<vector<int>> rows;vector<vector<Mask>> poses;};
int main(int argc,char** argv){
 if(argc!=2)throw runtime_error("usage: pack input.txt");
 ifstream f(argv[1]);int n=0;f>>n;if(n<1||n>148)throw runtime_error("type count");
 vector<Perm> all,classes;Perm p{0,1,2,3,4,5,6};
 do{all.push_back(p);if(!p[0])classes.push_back(p);}while(next_permutation(p.begin(),p.end()));
 vector<int> ids(823543,-1);for(int i=0;i<720;i++)ids[encode(classes[i])]=i;
 vector<array<uint16_t,720>> map(5040);
 for(int t=0;t<5040;t++)for(int i=0;i<720;i++){
  Perm q;for(int j=0;j<7;j++)q[j]=all[t][classes[i][j]];
  map[t][i]=ids[cid(q)];
 }
 vector<Type> a(n);
 for(auto& v:a){
  int q=0;f>>v.s>>v.h>>v.r>>q;const int len=6*v.r-v.h;
  if(!f||q<1||q>12||len<1||len>720||(v.s<0||v.s>3))throw runtime_error("bad geometry header");
  v.rows.resize(q);v.poses.resize(q);
  for(int b=0;b<q;b++){
   auto& row=v.rows[b];row.resize(len);auto& poses=v.poses[b];poses.resize(5040);
   int prev=-1;for(int& i:row){
    string s;f>>s;if(s.size()!=7)throw runtime_error("class string");Perm z;
    for(int j=0;j<7;j++){z[j]=s[j]-'0';if(z[j]<0||z[j]>6)throw runtime_error("class digit");}
    i=ids[encode(z)];if(i<=prev)throw runtime_error("class order");prev=i;
   }
   for(int t=0;t<5040;t++)for(int i:row){const int j=map[t][i];poses[t][j>>6]|=1ull<<(j&63);}
  }
 }
 vector<vector<int>> pairs(n,vector<int>(n,-1));
 auto isPair=[&](int i,int j){
  int& known=pairs[i][j];if(known>=0)return known==1;
  for(const auto& x:a[i].poses)for(const auto& y:a[j].poses)for(const auto& p:y)if(!hit(x[0],p)){known=pairs[j][i]=1;return true;}
  known=pairs[j][i]=0;return false;
 };
 uint64_t combs=0,positions=0;
 auto one=[&](int A,int B,int C,int ai,int bi,int ci,bool literal){
  const Mask& x=a[A].poses[ai][0];const auto& p=a[B].poses[bi];const auto& q=a[C].poses[ci];
  if(!literal){
   vector<int> Y,Z;for(int i=0;i<5040;i++){if(!hit(x,p[i]))Y.push_back(i);if(!hit(x,q[i]))Z.push_back(i);}
   for(int i:Y)for(int j:Z)if(!hit(p[i],q[j]))return true;
   return false;
  }
  array<uint8_t,720> mark{};for(int i:a[A].rows[ai])mark[i]=1;
  array<int,5040> live{};
  for(int t=0;t<5040;t++){
   bool ok=true;
   for(int i:a[B].rows[bi])if(mark[map[t][i]]){ok=false;break;}
   if(!ok)continue;
   positions++;for(int i:a[B].rows[bi])mark[map[t][i]]=1;
   iota(live.begin(),live.end(),0);int size=5040;
   for(int i:a[C].rows[ci]){
    int next=0;for(int j=0;j<size;j++)if(!mark[map[live[j]][i]])live[next++]=live[j];size=next;if(!size)break;
   }
   if(size)return true;
   for(int i:a[B].rows[bi])mark[map[t][i]]=0;
  }
  return false;
 };
 int z=0,eligible=0;f>>z;if(z<1||z>100000)throw runtime_error("test count");
 vector<array<int,3>> neg;
 for(int j=0;j<z;j++){
  int u,v,w;f>>u>>v>>w;if(!f||min({u,v,w})<0||max({u,v,w})>=n)throw runtime_error("shard IDs");
  if(!(isPair(u,v)&&isPair(u,w)&&isPair(v,w)))continue;
  eligible++;
  array<int,3> r{u,v,w};
  stable_sort(r.begin(),r.end(),[&](int x,int y){return a[x].rows[0].size()>a[y].rows[0].size();});
  auto [A,B,C]=r;bool yes=false;
  for(int i=0;i<(int)a[A].rows.size()&&!yes;i++)for(int k=0;k<(int)a[B].rows.size()&&!yes;k++)for(int l=0;l<(int)a[C].rows.size()&&!yes;l++)yes=one(A,B,C,i,k,l,false);
  if(yes)continue;
  for(int i=0;i<(int)a[A].rows.size();i++)for(int k=0;k<(int)a[B].rows.size();k++)for(int l=0;l<(int)a[C].rows.size();l++){
   combs++;if(one(A,B,C,i,k,l,true))throw runtime_error("exact triple modes disagree");
  }
  neg.push_back({64*a[u].s+a[u].h,64*a[v].s+a[v].h,64*a[w].s+a[w].h});
 }
 cout<<"{\"scopes\":"<<z<<",\"pairEligible\":"<<eligible<<",\"combinations\":"<<combs<<",\"literalSecondPoses\":"<<positions<<",\"neg\":[";
 for(size_t i=0;i<neg.size();i++){if(i)cout<<",";auto [x,y,z]=neg[i];cout<<"["<<x<<","<<y<<","<<z<<"]";}
 cout<<"]}"<<endl;
}
