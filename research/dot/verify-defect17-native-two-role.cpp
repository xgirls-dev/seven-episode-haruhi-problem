#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using P=array<int,7>;
using Mask=array<uint64_t,12>;
using Row=vector<int>;
int encode(const P &p){int x=0;for(int d:p)x=7*x+d;return x;}
void set(Mask &m,int c){m[c>>6]|=1ull<<(c&63);}
bool overlap(const Mask&a,const Mask&b){
 for(int i=0;i<12;i++)if(a[i]&b[i])return true;return false;
}
int main(int argc,char**argv){
 assert(argc==3);const string mode=argv[2];assert(mode=="bits"||mode=="literal");
 const bool lit=mode=="literal";ifstream f(argv[1]);assert(f);
 vector<P> p,c;vector<int> id(823543,-1);
 P q{0,1,2,3,4,5,6};do{p.push_back(q);if(q[0]==0){id[encode(q)]=c.size();c.push_back(q);}}while(next_permutation(q.begin(),q.end()));
 vector<array<uint16_t,720>> t(5040);
 for(int r=0;r<5040;r++)for(int i=0;i<720;i++){
  auto x=c[i];for(int &v:x)v=p[r][v];rotate(x.begin(),find(x.begin(),x.end(),0),x.end());
  t[r][i]=id[encode(x)];assert(t[r][i]<720);
 }
 int cases;f>>cases;assert(cases>=1);
 while(cases--){
  int query,split;f>>query>>split;
  array<int,2> size;
  array<vector<Row>,2> bank;
  for(int i=0;i<2;i++){
   int n;f>>size[i]>>n;assert(f&&size[i]>=1&&size[i]<=720&&n>=0);
   for(int j=0;j<n;j++){
    Row r(size[i]);for(auto &k:r){f>>k;assert(f&&k>=0&&k<720);}
    assert(is_sorted(r.begin(),r.end())&&adjacent_find(r.begin(),r.end())==r.end());bank[i].push_back(std::move(r));
   }
  }
  int a=bank[0].size()<=bank[1].size()?0:1,b=1-a;
  const auto &A=bank[a],&B=bank[b];
  uint64_t tests=0;
  array<int,3> w{-1,-1,-1};
  if(size[0]+size[1]<=720&&!A.empty()&&!B.empty()){
   vector<Mask> left(A.size());
   vector<array<uint8_t,720>> l(A.size());
   for(size_t i=0;i<A.size();i++)for(int x:A[i]){set(left[i],x);l[i][x]=1;}
   for(size_t j=0;j<B.size()&&w[0]<0;j++)for(int r=0;r<5040&&w[0]<0;r++){
    Mask mr{};
    if(!lit)for(int x:B[j])set(mr,t[r][x]);
    for(size_t i=0;i<A.size();i++){
     tests++;
     const bool hit=lit?any_of(B[j].begin(),B[j].end(),[&](int x){return l[i][t[r][x]];}):overlap(left[i],mr);
     if(!hit){w={int(i),int(j),r};break;}
    }
   }
   if(w[0]<0)assert(tests==uint64_t(A.size())*B.size()*5040);
   else for(int x:B[w[1]])assert(!l[w[0]][t[w[2]][x]]);
  }
  cout<<"CASE "<<query<<" "<<split<<" "<<a<<" "<<tests;
  for(int x:w)cout<<" "<<x;
  cout<<endl;
 }
 string trailer;assert(!(f>>trailer));
}
