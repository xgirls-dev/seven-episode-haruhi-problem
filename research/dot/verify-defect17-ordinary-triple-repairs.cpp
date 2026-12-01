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
bool overlap(const Mask &a,const Mask &b){
 for(int j=0;j<12;j++)if(a[j]&b[j])return true;return false;
}
int main(int argc,char **argv){
 assert(argc==3);const string m=argv[2];assert(m=="bits"||m=="literal");
 const bool literal=m=="literal";
 ifstream in(argv[1]);assert(in);
 vector<P> p,c;vector<int> ids(823543,-1);
 P q{0,1,2,3,4,5,6};
 do{p.push_back(q);if(q[0]==0){ids[encode(q)]=c.size();c.push_back(q);}}while(next_permutation(q.begin(),q.end()));
 assert(p.size()==5040&&c.size()==720);
 vector<array<int,720>> frame(5040);
 for(int t=0;t<5040;t++)for(int i=0;i<720;i++){
  auto x=c[i];for(int &v:x)v=p[t][v];rotate(x.begin(),find(x.begin(),x.end(),0),x.end());
  frame[t][i]=ids[encode(x)];assert(frame[t][i]>=0);
 }
 int ng;in>>ng;assert(in&&ng>0);
 for(int g=0;g<ng;g++){
  int pn,repair;in>>pn>>repair;assert(in&&pn>=0&&repair>=-1&&repair<=2);
  array<vector<Row>,3> rows;
  array<int,3> size;
  for(int a=0;a<3;a++){
   int n;in>>size[a]>>n;assert(in&&size[a]>0&&size[a]<=720&&n>=0);
   for(int r=0;r<n;r++){
    Row z(size[a]);for(int &i:z){in>>i;assert(in&&i>=0&&i<720);}
    assert(is_sorted(z.begin(),z.end())&&adjacent_find(z.begin(),z.end())==z.end());
    rows[a].push_back(std::move(z));
   }
  }
  array<int,3> at{0,1,2};
  stable_sort(at.begin(),at.end(),[&](int a,int b){
    if(size[a]!=size[b])return size[a]>size[b];return rows[a].size()<rows[b].size();
  });
  const auto &A=rows[at[0]],&B=rows[at[1]],&C=rows[at[2]];
  uint64_t ab=0,disjoint=0,abc=0;array<int,5> witness{-1,-1,-1,-1,-1};
  auto hits=[&](const vector<Row> &r){
   vector<Mask> masks(r.size()*5040);
   for(size_t i=0;i<r.size();i++)for(int t=0;t<5040;t++)for(int c:r[i])set(masks[i*5040+t],frame[t][c]);
   return masks;
  };
  if(!A.empty()&&!B.empty()&&!C.empty()&&size[0]+size[1]+size[2]<=720){
   if(literal){
    array<uint8_t,720> owned{};
    auto clear=[&](const Row &r,int t){for(int c:r)if(owned[frame[t][c]])return false;return true;};
    auto fill=[&](const Row &r,int t,int x){for(int c:r)owned[frame[t][c]]=x;};
    for(size_t a=0;a<A.size()&&witness[0]<0;a++){
     fill(A[a],0,1);
     for(size_t b=0;b<B.size()&&witness[0]<0;b++)for(int t=0;t<5040&&witness[0]<0;t++){
      ab++;if(!clear(B[b],t))continue;
      disjoint++;fill(B[b],t,1);
      for(size_t c=0;c<C.size()&&witness[0]<0;c++)for(int u=0;u<5040;u++){
       abc++;if(clear(C[c],u)){witness={int(a),int(b),t,int(c),u};break;}
      }
      fill(B[b],t,0);
     }
     fill(A[a],0,0);
    }
   }else{
    const auto bm=hits(B),cm=hits(C);
    for(size_t a=0;a<A.size()&&witness[0]<0;a++){
     Mask base{};for(int c:A[a])set(base,c);
     for(size_t b=0;b<bm.size()&&witness[0]<0;b++){
      ab++;if(overlap(base,bm[b]))continue;
      disjoint++;Mask x;for(int i=0;i<12;i++)x[i]=base[i]|bm[b][i];
      for(size_t c=0;c<cm.size();c++){
       abc++;if(!overlap(x,cm[c])){witness={int(a),int(b/5040),int(b%5040),int(c/5040),int(c%5040)};break;}
      }
     }
    }
   }
  }
  if(witness[0]>=0){
   const auto [a,b,t,c,u]=witness;
   array<int,720> check{};
   for(int i:A[a])assert(++check[i]==1);
   for(int i:B[b])assert(++check[frame[t][i]]==1);
   for(int i:C[c])assert(++check[frame[u][i]]==1);
  }else if(!A.empty()&&!B.empty()&&!C.empty()&&size[0]+size[1]+size[2]<=720){
   assert(ab==uint64_t(A.size())*B.size()*5040);
   assert(abc==uint64_t(disjoint)*C.size()*5040);
  }
  cout<<"CASE "<<pn<<" "<<repair;
  for(int i:at)cout<<" "<<i;
  cout<<" "<<ab<<" "<<disjoint<<" "<<abc;
  for(int i:witness)cout<<" "<<i;
  cout<<endl;
 }
 string tail;assert(!(in>>tail));
}
