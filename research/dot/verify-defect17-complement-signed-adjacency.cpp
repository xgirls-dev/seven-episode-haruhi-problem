#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_set>
#include <unordered_map>
#include <vector>
using namespace std;
using Perm=array<int,7>;
using Mask=array<uint64_t,12>;
using Mat=array<uint8_t,49>;
using Sig=array<uint8_t,42>;
using SignedSig=array<uint16_t,42>;
struct SignedHash{size_t operator()(const SignedSig&s)const{uint64_t h=0xcbf29ce484222325ull;for(auto x:s)h=(h^x)*0x100000001b3ull;return h;}};
bool odd(const Perm& p){int s=0;for(int i=0;i<7;i++)for(int j=i+1;j<7;j++)s^=(p[i]>p[j]);return s;}
SignedSig signedSig(const Mat&e,const Mat&b,const Mat&ep,const Mat&bp,bool invert){
 auto orientation=[&](bool flip){
  array<array<uint16_t,6>,7> rows{};
  for(int i=0;i<7;i++){
   int k=0;for(int j=0;j<7;j++)if(i!=j){
    const int x=7*i+j;
    int a=ep[x]+bp[x],b0=e[x]+b[x]-a;
    if(a<0||a>60||b0<0||b0>60)throw runtime_error("bad signed cell count");
    if(invert){a=60-a;b0=60-b0;}
    if(flip)swap(a,b0);
    rows[i][k++]=uint16_t(a*64+b0);
   }
   sort(rows[i].begin(),rows[i].end());
  }
  sort(rows.begin(),rows.end());
  SignedSig result{};
  for(int i=0;i<7;i++)copy(rows[i].begin(),rows[i].end(),result.begin()+i*6);
  return result;
 };
 return min(orientation(false),orientation(true));
}
struct SH{size_t operator()(const Sig&s)const{uint64_t h=0xcbf29ce484222325ull;for(int x:s)h=(h^x)*0x100000001b3ull;return h;}};
template<size_t N>
bool matching(array<unsigned,N> rows){
 if(any_of(rows.begin(),rows.end(),[](unsigned x){return x==0;}))return false;
 sort(rows.begin(),rows.end(),[](auto a,auto b){return __builtin_popcount(a)<__builtin_popcount(b);});
 auto visit=[&](auto&&self,size_t i,unsigned used)->bool{
  if(i==N)return true;
  for(unsigned s=rows[i]&~used;s;s&=s-1)if(self(self,i+1,used|(s&-s)))return true;
  return false;
 };
 return visit(visit,0,0);
}
bool signedDom(const SignedSig&a,const SignedSig&b){
 for(bool flip:{false,true}){
  array<unsigned,7> adj{};
  for(int i=0;i<7;i++)for(int j=0;j<7;j++){
   array<unsigned,6> e{};
   for(int x=0;x<6;x++)for(int y=0;y<6;y++){
    const int u=a[6*i+x],v=b[6*j+y];
    int w=v>>6,z=v&63;if(flip)swap(w,z);
    if((u>>6)<=w&&(u&63)<=z)e[x]|=1u<<y;
   }
   if(matching(e))adj[i]|=1u<<j;
  }
  if(matching(adj))return true;
 }
 return false;
}
int code(const Perm&p){int out=0;for(int x:p)out=out*7+x;return out;}
int code(const string&p){int out=0;for(char x:p)out=out*7+(x-'0');return out;}
int canon(Perm p){rotate(p.begin(),find(p.begin(),p.end(),0),p.end());return code(p);}
bool hit(const Mask&a,const Mask&b){for(int k=0;k<12;k++)if(a[k]&b[k])return true;return false;}
struct Shape{Mat e{},plus{};Mask m{};vector<int> c;};
struct Type{int id,sz;vector<Shape> rows;};
struct Counts{uint64_t tried=0,disjoint=0,bin=0,match=0;};
bool dom(const Sig&a,const Sig&b){
 array<uint8_t,7> adj{};
 for(int i=0;i<7;i++)for(int j=0;j<7;j++){
  bool ok=true;for(int k=0;k<6;k++)if(a[i*6+k]>b[j*6+k]){ok=false;break;}
  if(ok)adj[i]|=1u<<j;
 }
 if(any_of(adj.begin(),adj.end(),[](int x){return !x;}))return false;
 auto assign=[&](auto&&self,int i,uint8_t taken)->bool{
  if(i==7)return true;
  const int p=adj[i]&~taken;for(int j=0;j<7;j++)if((p>>j&1)&&self(self,i+1,taken|(1u<<j)))return true;
  return false;
 };
 sort(adj.begin(),adj.end(),[](unsigned a,unsigned b){return __builtin_popcount(a)<__builtin_popcount(b);});
 return assign(assign,0,0);
}
Sig proj(const Sig&a){
 Sig b;
 for(int k=0;k<6;k++){array<uint8_t,7> x;for(int i=0;i<7;i++)x[i]=a[i*6+k];sort(x.begin(),x.end());copy(x.begin(),x.end(),b.begin()+7*k);}
 return b;
}
int main(int argc,char**argv){
 if(argc!=5)throw runtime_error("usage: PACK input from to bits|literal");
 ifstream f(argv[1]);int from=stoi(argv[2]),to=stoi(argv[3]);const string mode=argv[4];
 const bool literal=mode=="literal";if(!literal&&mode!="bits")throw runtime_error("wrong mode");
 vector<Perm> perms,classes;Perm start{0,1,2,3,4,5,6},p=start;
 do{perms.push_back(p);if(p[0]==0)classes.push_back(p);}while(next_permutation(p.begin(),p.end()));
 vector<int> id(823543,-1);
 for(int j=0;j<720;j++)id[code(classes[j])]=j;
 array<int,49> count{},evens{};
 for(const auto&c:classes)for(int j=0;j<7;j++){const int x=c[j]*7+c[(j+1)%7];count[x]++;evens[x]+=!odd(c);}
 for(int i=0;i<7;i++)for(int j=0;j<7;j++)assert(count[i*7+j]==(i==j?0:120)&&evens[i*7+j]==(i==j?0:60));
 vector<array<uint16_t,720>> maps(5040);
 array<bool,5040> polarity{};for(int t=0;t<5040;t++)polarity[t]=odd(perms[t]);
 for(int t=0;t<5040;t++)for(int j=0;j<720;j++){
  Perm q;for(int x=0;x<7;x++)q[x]=perms[t][classes[j][x]];
  maps[t][j]=id[canon(q)];
 }
 int n;f>>n;if(!f||n<1||n>160)throw runtime_error("bad type count");
 vector<Type> types(n);
 for(auto& t:types){
  int k;f>>t.id>>t.sz>>k;if(!f||t.sz<1||t.sz>719||k<1)throw runtime_error("bad type");
  t.rows.resize(k);
  for(auto&s:t.rows){
   int last=-1;
   for(int j=0;j<t.sz;j++){
    string w;f>>w;const int q=id.at(code(w));if(q<=last)throw runtime_error("bad classes");
    last=q;s.c.push_back(q);s.m[q>>6]|=1ull<<(q&63);
    const auto& c=classes[q];
    for(int l=0;l<7;l++){
     const int x=c[l]*7+c[(l+1)%7];
     if(++s.e[x]>120)throw runtime_error("bad adjacency");
     s.plus[x]+=!odd(c);
    }
   }
  }
 }
 int q;f>>q;if(!f||from<0||to<from||to>q)throw runtime_error("bad plan range");
 auto sig=[](const Mat&a,const Mat&b,bool flip,Sig&out){
  array<array<uint8_t,6>,7> v;
  for(int i=0;i<7;i++){
   int k=0;for(int j=0;j<7;j++)if(i!=j){int x=a[i*7+j]+b[i*7+j];if(x>120)return false;v[i][k++]=flip?120-x:x;}
   sort(v[i].begin(),v[i].end());
  }
  sort(v.begin(),v.end());for(int i=0;i<7;i++)copy(v[i].begin(),v[i].end(),out.begin()+i*6);
  return true;
 };
 const Mat none{};
 bool exactSigned=false;const bool shadow=getenv("HARUHI_SIGNED_ADJACENCY_SHADOW");
 auto emit=[&](const vector<int>& points,bool invert,auto use){
  Counts z;
  if(points.size()==1){
   for(const auto&a:types[points[0]].rows){
    z.tried++;z.disjoint++;Sig s;if(sig(a.e,none,invert,s)){z.bin++;z.match+=use(s,exactSigned?signedSig(a.e,none,a.plus,none,invert):SignedSig{});}
   }
  }else if(points.size()==2){
   const auto& left=types[points[0]].rows;const auto& right=types[points[1]].rows;
   for(const auto&b:right)for(int t=0;t<5040;t++){
    Mask m{};vector<int> lc;
    if(literal){for(int x:b.c)lc.push_back(maps[t][x]);}
    else for(int x:b.c){const int y=maps[t][x];m[y>>6]|=1ull<<(y&63);}
    Mat bp{},signedP{};const auto& u=perms[t];
    for(int x=0;x<7;x++)for(int y=0;y<7;y++){
     const int to=u[x]*7+u[y],from=x*7+y;
     bp[to]=b.e[from];signedP[to]=polarity[t]?b.e[from]-b.plus[from]:b.plus[from];
    }
    for(const auto&a:left){
     z.tried++;
     if(literal){
      bool fail=false;for(int x:lc)if(binary_search(a.c.begin(),a.c.end(),x)){fail=true;break;}
      if(fail)continue;
     }else if(hit(a.m,m))continue;
     z.disjoint++;Sig s;if(sig(a.e,bp,invert,s)){z.bin++;z.match+=use(s,exactSigned?signedSig(a.e,bp,a.plus,signedP,invert):SignedSig{});}
    }
   }
  }else throw runtime_error("bad partition");
  return z;
 };
 for(int r=0;r<q;r++){
  int a,b;f>>a>>b;if(a<1||a>2||b<1||b>2)throw runtime_error("bad partition");
  vector<int> u(a),v(b);
  int load=0;for(auto* t:{&u,&v})for(int& j:*t){f>>j;load+=types.at(j).sz;}
  if(!f||load<690||load>720)throw runtime_error("not near-complete cover");
  if(r<from||r>=to)continue;
  unordered_set<Sig,SH> keys;unordered_set<SignedSig,SignedHash> signedKeys;unordered_map<Sig,unordered_set<SignedSig,SignedHash>,SH> byUnsigned;uint64_t signedMatch=0;exactSigned=shadow;
  auto x=emit(u,false,[&](const Sig&s,const SignedSig&z){keys.insert(s);if(exactSigned){signedKeys.insert(z);byUnsigned[s].insert(z);}return false;});
   vector<pair<Sig,Sig>> packed;for(const auto&s:keys)packed.emplace_back(s,proj(s));
  auto y=emit(v,true,[&](const Sig&s,const SignedSig&z){
   if(load==720){
    const bool before=keys.contains(s);
    if(exactSigned&&signedKeys.contains(z)){assert(before);signedMatch++;}
    return before;
   }
   const auto p=proj(s);
   bool unsignedMatch=false;
   for(const auto&[key,kp]:packed){
    bool ok=true;for(int i=0;i<int(p.size());i++)if(kp[i]>p[i]){ok=false;break;}
    if(!ok||!dom(key,s))continue;
    unsignedMatch=true;
    if(!exactSigned)return true;
    for(const auto& a:byUnsigned.at(key))if(signedDom(a,z)){signedMatch++;return true;}
   }
   return unsignedMatch;
  });
  cout<<r<<" "<<x.tried<<" "<<x.disjoint<<" "<<x.bin<<" "<<keys.size()<<" "<<y.tried<<" "<<y.disjoint<<" "<<y.bin<<" "<<y.match;
  if(shadow)cout<<" "<<signedKeys.size()<<" "<<signedMatch;
  cout<<endl;
 }
}
