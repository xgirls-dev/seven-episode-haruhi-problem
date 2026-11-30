#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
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
 if(argc!=7)return 2;
 ifstream f(argv[1]);const string output=argv[2],mode=argv[3];
 if(!f||(mode!="bits"&&mode!="literal"))return 2;
 const bool literal=mode=="literal";const int maxDepth=stoi(argv[4]);
 const int debt=stoi(argv[5]),step=stoi(argv[6]);
 if(maxDepth<1||maxDepth>10||debt<0||debt>4||step<0||step>4||(step?debt%step:debt!=3))return 2;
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
  if(row.h%2==0&&(step?(row.d==0||row.d==step):row.d<=2))cat.push_back(std::move(row));
 }
 assert(f&&n==652&&!cat.empty());n=cat.size();
 vector<array<Mask,5040>> pose(n);
 for(int i=0;i<n;i++)for(int t=0;t<5040;t++)for(int c:cat[i].classes){int b=cm[t][c];pose[i][t][b>>6]|=1ull<<(b&63);}
 vector<array<int,24>> links(5040);
 for(int e=0;e<5040;e++){
  Perm p;const auto& q=ps[e];copy(q.begin()+4,q.end(),p.begin());copy(q.begin(),q.begin()+4,p.begin()+3);sort(p.begin()+3,p.end());
  int j=0;do{links[e][j++]=praw[enc(p)];}while(next_permutation(p.begin()+3,p.end()));assert(j==24);
 }
 auto put=[](ostream& o,int v){
  array<char,4>a;uint32_t z=v;for(int i=0;i<4;i++)a[i]=char((z>>(8*i))&255);o.write(a.data(),4);
 };
 array<ofstream,11> part;
 array<uint64_t,11> census{};array<int,11> hh{},dd{};
 array<uint8_t,720> occupied{};
 for(int k=0;k<=maxDepth;k++){
   part[k].open(output+".part-"+to_string(k),ios::binary);
   if(!part[k])return 2;
 }
 auto good=[&](int k,int h,int d){
  if(h>42||d>debt)return false;
  for(int j=0;j<k;j++){int x=h-hh[j];if(5*(k-j)+2*x-(d-dd[j])>caps[k-j-1][x])return false;}
  return true;
 };
 auto go=[&](auto&&self,int k,int h,int d,int ix,const Mask&mask,int n1,int n2)->void{
  ++census[k];hh[k]=h;dd[k]=d;
  auto& o=part[k];const int nc=30*k+11*h-6*d;
  put(o,k?enc(ps[ix]):0);put(o,k+1);put(o,nc);
  for(int j=0;j<=k;j++)put(o,hh[j]);for(int j=0;j<=k;j++)put(o,dd[j]);
  Mask data;
  if(literal){data.fill(0);for(int j=0;j<720;j++)if(occupied[j])data[j>>6]|=1ull<<(j&63);}
  else data=mask;
  int count=0;
  for(uint64_t j:data){count+=std::popcount(j);put(o,uint32_t(j));put(o,uint32_t(j>>32));}
  assert(count==nc);
  if(k==maxDepth)return;
  for(int j=0;j<n;j++){
   const auto&g=cat[j];if(!good(k+1,h+g.h,d+g.d))continue;
   if(!step&&((g.d==1&&n1)||(g.d==2&&n2)))continue;
   for(int a=0;a<(k?24:1);a++){
    int t=k?links[ix][a]:0, e=mul[t][g.exit];
    if(literal){
     bool bad=false;for(int c:g.classes)if(occupied[cm[t][c]]){bad=true;break;}if(bad)continue;
     for(int c:g.classes)occupied[cm[t][c]]=1;
     self(self,k+1,h+g.h,d+g.d,e,mask,n1+(g.d==1),n2+(g.d==2));
     for(int c:g.classes)occupied[cm[t][c]]=0;
    }else{
     const auto& m=pose[j][t];if(overlap(mask,m))continue;
     Mask u;for(int q=0;q<12;q++)u[q]=mask[q]|m[q];
     self(self,k+1,h+g.h,d+g.d,e,u,n1+(g.d==1),n2+(g.d==2));
    }
   }
  }
 };
 go(go,0,0,0,0,Mask{},0,0);
 ofstream out(output,ios::binary);
 for(int h=0;h<=42;h++)put(out,caps[0][h]);
 for(const auto&r:caps)for(int b:r)put(out,b);
 for(int k=0;k<=10;k++){
  put(out,census[k]);if(k>maxDepth)continue;
  part[k].close();const string stem=output+".part-"+to_string(k);
  ifstream in(stem,ios::binary);out<<in.rdbuf();
  in.close();std::remove(stem.c_str());
 }
 if(!out)return 2;
 for(auto n:census)cout<<n<<" ";cout<<endl;
}
