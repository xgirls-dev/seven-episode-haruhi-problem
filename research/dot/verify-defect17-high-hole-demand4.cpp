#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
using P=array<int,7>;
using Seq=vector<uint16_t>;
int enc(P x){int n=0;for(int a:x)n=7*n+a;return n;}
P canon(P x){rotate(x.begin(),find(x.begin(),x.end(),0),x.end());return x;}
int main(int argc,char**argv){
 assert(argc==3);const string m=argv[2];assert(m=="bits"||m=="literal");
 const bool lit=m=="literal";
 vector<P> ps,classes;
 vector<int> rid(823543,-1),cid(823543,-1);
 P p{0,1,2,3,4,5,6};
 do{rid[enc(p)]=ps.size();ps.push_back(p);if(!p[0]){cid[enc(p)]=classes.size();classes.push_back(p);}}while(next_permutation(p.begin(),p.end()));
 vector<array<uint16_t,720>> maps(5040);
 vector<int> inv(5040);
 for(int a=0;a<5040;a++){
  P z;for(int i=0;i<7;i++)z[ps[a][i]]=i;inv[a]=rid[enc(z)];
  for(int b=0;b<720;b++){P x=classes[b];for(int& q:x)q=ps[a][q];maps[a][b]=cid[enc(canon(x))];}
 }
 ifstream f(argv[1]);assert(f);
 int n;f>>n;assert(n==12);
 map<pair<int,int>,vector<Seq>> v;
 for(int g=0;g<n;g++){
  int h,d,T;f>>h>>d>>T;assert((h==23||h==24||h==26)&&d>=0&&d<=3&&T>0);
  set<Seq> raw;
  for(int i=0;i<T;i++){
   int z;f>>z;assert(z==11*h-12-6*d);
   Seq q;
   for(int j=0;j<z;j++){
    string w;f>>w;assert(w.size()==7);
    P e;for(int r=0;r<7;r++)e[r]=w[r]-'0';
    int x=cid[enc(canon(e))];assert(x>=0);q.push_back(x);
   }
   sort(q.begin(),q.end());assert(adjacent_find(q.begin(),q.end())==q.end());
   raw.insert(std::move(q));
  }
  auto& a=v[{h,d}];a.assign(raw.begin(),raw.end());
  cout<<"GRID "<<h<<" "<<d<<" "<<T<<" "<<a.size()<<endl;
 }
 assert(f);
 constexpr int words=(5040+63)/64;
 vector<array<uint64_t,words>> hit(720);
 array<uint8_t,720> occ{};
 for(int a:{23,24,26})for(int b:{23,24,26})if(a<=b&&((a!=b)||a==26)){
  int minLoss=-1;
  for(int total=3;total<=3;total++)for(int x=0;x<=total;x++){
   const int y=total-x;
   if(a==b&&x>y)continue;
   const auto& A=v.at({a,x});const auto& B=v.at({b,y});bool swapped=B.size()<A.size();
   const auto& L=swapped?B:A;const auto& R=swapped?A:B;
   bool pass=false;int ai=-1,bi=-1,pose=-1;
   uint64_t pairs=0;
   for(size_t i=0;i<L.size()&&!pass;i++){
    if(lit){occ.fill(0);for(int c:L[i])occ[c]=1;}
    else{
     for(auto& q:hit)q.fill(0);
     for(int t=0;t<5040;t++){const auto& back=maps[inv[t]];for(int c:L[i])hit[back[c]][t>>6]|=1ull<<(t&63);}
    }
    for(size_t j=0;j<R.size()&&!pass;j++){
     pairs++;
     if(lit){
      for(int t=0;t<5040&&!pass;t++){
       const auto& mp=maps[t];
       if(none_of(R[j].begin(),R[j].end(),[&](int c){return occ[mp[c]];})){pass=true;ai=i;bi=j;pose=t;}
      }
     }else{
      for(int w=0;w<words&&!pass;w++){
       uint64_t z=w+1<words?~0ull:(1ull<<(5040%64))-1;
       for(int c:R[j]){z&=~hit[c][w];if(!z)break;}
       if(z){pass=true;ai=i;bi=j;pose=64*w+countr_zero(z);}
      }
     }
    }
   }
   if(pass){
    occ.fill(0);for(int c:L[ai])occ[c]=1;
    for(int c:R[bi])assert(!occ[maps[pose][c]]);
    if(minLoss<0)minLoss=total;
   }else assert(pairs==L.size()*R.size());
   cout<<"PAIR "<<a<<" "<<b<<" "<<x<<" "<<y<<" "<<pairs<<" "<<pass<<" "<<ai<<" "<<bi<<" "<<pose<<endl;
  }
  cout<<"MIN "<<a<<" "<<b<<" "<<minLoss<<endl;
 }
}
