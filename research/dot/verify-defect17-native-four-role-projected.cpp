#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <memory>
#include <string>
#include <vector>

using namespace std;
using P=array<int,7>;
using M=array<uint64_t,12>;
using C=vector<int>;
void set(M& m,int i){m[i>>6]|=1ull<<(i&63);}
bool hit(const M&a,const M&b){for(int i=0;i<12;i++)if(a[i]&b[i])return true;return false;}
int enc(P p){int x=0;for(int i:p)x=7*x+i;return x;}
int main(int argc,char **argv){
 assert(argc==3);const string mode=argv[2];assert(mode=="bits"||mode=="literal");const bool lit=mode=="literal";
 ifstream f(argv[1]);assert(f);
 vector<P> perms,cl;vector<int> idx(823543,-1);P p{0,1,2,3,4,5,6};
 do{perms.push_back(p);if(p[0]==0){idx[enc(p)]=cl.size();cl.push_back(p);}}while(next_permutation(p.begin(),p.end()));
 assert(perms.size()==5040&&cl.size()==720);
 vector<int> permIndex(823543,-1);for(int t=0;t<5040;t++)permIndex[enc(perms[t])]=t;
 const bool exhaustive=getenv("HARUHI_ALL_RELABELS_CONTROL")!=nullptr,firstOnly=getenv("HARUHI_FIRST_WITNESS_ONLY")!=nullptr;
 vector<array<uint16_t,720>> T(5040);
 for(int t=0;t<5040;t++)for(int i=0;i<720;i++){
  auto q=cl[i];for(int& a:q)a=perms[t][a];rotate(q.begin(),find(q.begin(),q.end(),0),q.end());
  const int c=idx[enc(q)];assert(0<=c&&c<720);T[t][i]=c;
 }
 M all{};
 for(int i=0;i<720;i++)set(all,i);
 auto members=[](const M&m){C z;for(int i=0;i<12;i++)for(uint64_t v=m[i];v;v&=v-1)z.push_back(64*i+countr_zero(v));return z;};
 using Sig=array<array<int,6>,7>;
 using Mat=array<array<int,7>,7>;
 auto matrix=[&](const M&m){
  Mat x{};for(int i:members(m))for(int j=0;j<7;j++)x[cl[i][j]][cl[i][(j+1)%7]]++;
  return x;
 };
 auto rows=[](const Mat& x){
  Sig y{};
  for(int i=0;i<7;i++){
   int a=0;for(int j=0;j<7;j++)if(i!=j)y[i][a++]=x[i][j];sort(y[i].begin(),y[i].end());
  }
  return y;
 };
 auto fits=[](const Sig&a,const Sig&b){
  for(int c=0;c<6;c++){
   array<int,7>x{},y{};for(int j=0;j<7;j++){x[j]=a[j][c];y[j]=b[j][c];}
   sort(x.begin(),x.end());sort(y.begin(),y.end());
   for(int j=0;j<7;j++)if(x[j]>y[j])return false;
  }
  array<int,7> ok{};
  for(int i=0;i<7;i++)for(int j=0;j<7;j++){
   bool yes=true;for(int c=0;c<6;c++)if(a[i][c]>b[j][c])yes=false;
   if(yes)ok[i]|=1<<j;
  }
  sort(ok.begin(),ok.end(),[](int a,int b){return popcount(unsigned(a))<popcount(unsigned(b));});
  auto solve=[&](auto&&self,int d,int used)->bool{
   if(d==7)return true;
   for(unsigned m=ok[d]&~used;m;m&=m-1)if(self(self,d+1,used|(m&-m)))return true;
   return false;
  };
  return solve(solve,0,0);
 };
 using W=array<int,3>;
 using Bank=map<M,W>;
 struct Cache{shared_ptr<Bank> p;uint64_t tried,disjoint;};
 map<pair<int,int>,Cache> cache;
 map<int,vector<C>> roleCheck;
 int z;f>>z;assert(f&&z>0);
 while(z--){
  int code;f>>code;array<vector<C>,4> R;array<int,4> S,ids;
  for(int i=0;i<4;i++){
   int n;f>>ids[i]>>S[i]>>n;assert(f&&S[i]>0&&n>0);
   for(int j=0;j<n;j++){
    C r(S[i]);for(int& c:r){f>>c;assert(f&&0<=c&&c<720);}
    assert(is_sorted(r.begin(),r.end())&&adjacent_find(r.begin(),r.end())==r.end());R[i].push_back(std::move(r));
   }
  }
  for(int i=0;i<4;i++){const auto [it,fresh]=roleCheck.try_emplace(ids[i],R[i]);if(!fresh)assert(it->second==R[i]);}
  const int load=S[0]+S[1]+S[2]+S[3];assert(534<=load&&load<=720);
  array<uint64_t,2> trials{},disjoint{};
  auto phase=[&](int base){
   const auto key=make_pair(ids[base],ids[base+1]);
   const auto it=cache.find(key);
   if(it!=cache.end()){
    trials[base/2]=it->second.tried;disjoint[base/2]=it->second.disjoint;return it->second.p;
   }
   auto bank=make_shared<Bank>();
   const auto&A=R[base],&B=R[base+1];
   for(size_t i=0;i<A.size();i++){
    M a{};array<uint8_t,720> occ{};for(int c:A[i]){set(a,c);occ[c]=1;}
    for(size_t j=0;j<B.size();j++)for(int t=0;t<5040;t++){
     trials[base/2]++;M b{};
     if(lit){
      if(any_of(B[j].begin(),B[j].end(),[&](int c){return occ[T[t][c]];}))continue;
      for(int c:B[j])set(b,T[t][c]);
     }else{
      for(int c:B[j])set(b,T[t][c]);
      if(hit(a,b))continue;
     }
     disjoint[base/2]++;
     for(int k=0;k<12;k++)b[k]|=a[k];
     bank->try_emplace(b,W{int(i),int(j),t});
    }
   }
   assert(trials[base/2]==uint64_t(A.size())*B.size()*5040);
   if(cache.size()>=120)cache.erase(cache.begin());
   cache.emplace(key,Cache{bank,trials[base/2],disjoint[base/2]});
   return bank;
  };
  const auto A=phase(0),B=phase(2);
  struct V{M mask;W indices;Sig signature;Mat directed;};
  vector<V> L;
  for(auto& [m,s]:*A){M inv;for(int i=0;i<12;i++)inv[i]=all[i]^m[i];const auto v=matrix(inv);L.push_back({inv,s,rows(v),v});}
  uint64_t matches=0,tested=0,nodes=0;array<int,7>w{-1,-1,-1,-1,-1,-1,-1};
  for(auto& [m,s]:*B){
   if(firstOnly&&w[0]>=0)break;
   const auto r=members(m);const auto from=matrix(m);const auto y=rows(from);
   for(auto& [a,l,z,to]:L){
    if(firstOnly&&w[0]>=0)break;
    if(!fits(y,z))continue;
    matches++;
    if(w[0]>=0)continue;
    array<uint8_t,720> occ{};for(int c:members(a))occ[c]=1;
    auto check=[&](int t){
     tested++;bool fit;
     if(lit)fit=all_of(r.begin(),r.end(),[&](int c){return occ[T[t][c]];});
     else{M b{};for(int c:r)set(b,T[t][c]);fit=true;for(int j=0;j<12;j++)if(b[j]&~a[j])fit=false;}
     if(fit)w={l[0],l[1],l[2],s[0],s[1],s[2],t};
     return fit;
    };
    if(exhaustive){for(int t=0;t<5040;t++)if(check(t))break;continue;}
    array<unsigned,7> domain{};P partial;partial.fill(-1);
    for(int x=0;x<7;x++)for(int v=0;v<7;v++){
     bool ok=true;for(int i=0;i<6;i++)if(y[x][i]>z[v][i])ok=false;
     if(ok)domain[x]|=1u<<v;
    }
    auto search=[&](auto&&self,unsigned used,int depth)->bool{
     nodes++;
     if(depth==7){const int t=permIndex[enc(partial)];assert(0<=t&&t<5040);return check(t);}
     int a=-1,m=8;unsigned opts=0;
     for(int x=0;x<7;x++)if(partial[x]<0){
      unsigned ok=domain[x]&~used;
      for(unsigned j=ok;j;j&=j-1){
       const int v=countr_zero(j);bool pass=true;
       for(int k=0;k<7;k++)if(partial[k]>=0&&
          (from[x][k]>to[v][partial[k]]||from[k][x]>to[partial[k]][v])){pass=false;break;}
       if(!pass)ok&=~(1u<<v);
      }
      const int n=popcount(ok);if(n==0)return false;
      if(n<m){m=n;a=x;opts=ok;}
     }
     assert(a>=0);
     for(unsigned j=opts;j;j&=j-1){
      const int v=countr_zero(j);partial[a]=v;
      if(self(self,used|(1u<<v),depth+1))return true;
     }
     partial[a]=-1;return false;
    };
    search(search,0,0);
   }
  }
  cout<<"CASE "<<code<<" "<<load;
  for(int j=0;j<2;j++)cout<<" "<<trials[j]<<" "<<disjoint[j]<<" "<<(j==0?A->size():B->size());
  cout<<" "<<matches<<" "<<nodes<<" "<<tested;for(int x:w)cout<<" "<<x;cout<<endl;
 }
 string trailer;assert(!(f>>trailer));
}
