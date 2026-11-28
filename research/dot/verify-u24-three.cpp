#include <bits/stdc++.h>
using namespace std;
const int NS=5040, NZ=12;
struct Mask {
  uint64_t v[NZ]{};
  bool operator==(const Mask&) const = default;
  int count()const{int n=0;for(auto x:v)n+=__builtin_popcountll(x);return n;}
  int common(const Mask&b)const{int n=0;for(int i=0;i<NZ&&n<2;i++)n+=__builtin_popcountll(v[i]&b.v[i]);return n;}
  void set(int x){v[x>>6]|=1ULL<<(x&63);}
  void clear(int x){v[x>>6]&=~(1ULL<<(x&63));}
  bool overlap(const Mask&b)const{for(int i=0;i<NZ;i++)if(v[i]&b.v[i])return true;return false;}
  Mask add(const Mask&b)const{Mask c;for(int i=0;i<NZ;i++)c.v[i]=v[i]|b.v[i];return c;}
  string hex()const{ostringstream s;s<<std::hex;for(int i=NZ-1;i>=0;i--){if(i==NZ-1)s<<v[i];else s<<setfill('0')<<setw(16)<<v[i];}return s.str();}
};
int ids[117649],cls[NS];
array<uint8_t,7> st[NS];
uint16_t change[NS][NS], relClass[NS][720], inverseRel[NS][720];

struct Shape{int end;Mask mask;};
vector<Shape> z;


struct G{Mask mask;uint64_t key=0;uint16_t tail=0;};
constexpr int bits=20;vector<G> cache;
int O[NS],A[NS],T[NS][1790];
struct Price{int d,e,first,last,cost;};vector<Price> prices;
long long calls=0,tries=0;
int code(const array<uint8_t,7>&a){int c=0;for(int i=0;i<6;i++)c=7*c+a[i];return c;}
vector<array<uint8_t,7>> normTargets;
int U,E,R,ne,extra=0,S,K,X,H;
bool good(string x){sort(x.begin(),x.end());return adjacent_find(x.begin(),x.end())==x.end();}
void corridors(int d){
 const string start="012345";int before=normTargets.size(),count=1;for(int i=0;i<d;i++)count*=7;
 for(int k=0;k<count;k++){
  string w=start;int n=k;for(int i=0;i<d;i++,n/=7)w+=char('0'+n%7);
  string t=w.substr(d);if(!good(t))continue;
  bool ok=true;for(int i=1;i<d;i++)if(good(w.substr(i,6))||start.substr(i)==t.substr(0,6-i))ok=false;
  if(!ok)continue;
  array<uint8_t,7> out{};for(int i=0;i<6;i++)out[i]=t[i]-'0';normTargets.push_back(out);
 }
 if(int(normTargets.size())-before!=(d==3?8:d==4?44:d==5?296:1440))abort();
}
const G& group(int s,int i){
 uint64_t key=s*z.size()+i+1;
 auto &g=cache[(key*11400714819323198485ull)>>(64-bits)];
 if(g.key==key)return g;
 g.key=key;g.mask=Mask{};
 const auto &h=z[i];
 if(s==0)g.mask=h.mask;
 else for(int b=0;b<NZ;b++)for(uint64_t t=h.mask.v[b];t;t&=t-1)
   g.mask.set(relClass[s][64*b+__builtin_ctzll(t)]);
 g.tail=change[s][h.end];return g;
}

struct Opt{int j,slack,repeats,bonus,special;};
int weight(int x){return x==0?0:x==1?4:5;}
int bonus(int i,int j,int k){const int x=max(prices[i].last,prices[j].first);return k==1788&&x==0?4:k==1789&&x<2?5:0;}
int waste(int i,int j,int k){
 const int x=prices[i].last,y=prices[j].first,w=weight(x)+weight(y);
 if(k==1788)return max(x,y)>=1?w-4:w;
 if(k==1789)return max(x,y)>=2?w-5:w;
 return w+(k<8?0:k<52?5:k<348?10:15);
}
int main(int argc,char**argv){
 if(argc!=3)return 2; corridors(3);
 ne=0;
 fill(ids,ids+117649,-1);array<uint8_t,7> a{0,1,2,3,4,5,6};int i=0;
 do{ids[code(a)]=i;st[i++]=a;}while(next_permutation(a.begin(),a.end()));
 map<array<uint8_t,7>,int> cl;
 for(int u=0;u<NS;u++){const auto &p=st[u];auto x=p;rotate(x.begin(),find(x.begin(),x.end(),0),x.end());auto [it,_]=cl.emplace(x,cl.size());cls[u]=it->second;
   auto y=p;rotate(y.begin(),y.begin()+1,y.begin()+6);O[u]=ids[code(y)];
   y={p[2],p[3],p[4],p[5],p[1],p[0],p[6]};A[u]=ids[code(y)];
   for(int k=0;k<(int)normTargets.size();k++){
    for(int j=0;j<6;j++)y[j]=p[normTargets[k][j]];
    T[u][k]=ids[code(y)];
   }
   y=p;rotate(y.begin(),y.begin()+1,y.end());T[u][1788]=ids[code(y)];
   y={p[2],p[3],p[4],p[5],p[1],p[6],p[0]};T[u][1789]=ids[code(y)];
   for(int j=0;j<NS;j++){const auto &q=st[j];int c=0;for(int k=0;k<6;k++)c=7*c+p[q[k]];change[u][j]=ids[c];}
 }
 for(int s=0;s<NS;s++)for(int x=0;x<NS;x++)if(st[x][6]==6)relClass[s][cls[x]]=cls[change[s][x]];
 for(int s=0;s<NS;s++)for(int c=0;c<720;c++)inverseRel[s][relClass[s][c]]=c;


 int revCls[720];
 for(int i=0;i<NS;i++){
  auto p=st[i];reverse(p.begin(),p.begin()+6);
  revCls[cls[i]]=cls[ids[code(p)]];
 }
 auto raw=[](const string&s){array<uint8_t,7>x{}; for(int i=0;i<7;i++)x[i]=s[i]-'1';return ids[code(x)];};
 auto readMask=[](string hex){Mask m;for(int i=0,j=(int)hex.size();j>0;j-=16,i++){const int k=max(0,j-16);m.v[i]=stoull(hex.substr(k,j-k),nullptr,16);}return m;};
 auto convert=[](const Mask&m,const auto&map){
  Mask z;for(int b=0;b<NZ;b++)for(uint64_t w=m.v[b];w;w&=w-1)z.set(map[64*b+__builtin_ctzll(w)]);return z;
 };
 auto revRaw=[](int u){auto p=st[u];reverse(p.begin(),p.begin()+6);return ids[code(p)];};
 struct Shape2{int u,m,end;Mask raw;};
 vector<Shape2> z;
 ifstream sf(argv[1]);int du,dm;string word;
 while(sf>>du>>dm>>word){
  if(dm!=0)continue;
  int u=0;Mask b;b.set(cls[0]);
  for(int i=0;i<(int)word.size();i++){
   for(int j=0;j<word[i]-'0';j++){u=O[u];b.set(cls[u]);}
   if(i+1<(int)word.size()){u=A[u];b.set(cls[u]);}
  }
  z.push_back({du,dm,u,b});
 }
 vector<int> choices[25][6];
 for(int u=0;u<=24;u++)for(int m=0;m<=5;m++)
 for(int p=0;p<(int)z.size();p++)if(z[p].u<=u&&z[p].m<=m)choices[u][m].push_back(p);
 struct State{
  Mask b;
  uint16_t end;
  uint8_t u,m;
  bool operator==(const State&)const=default;
 };
 struct MH{
  size_t operator()(const Mask&b)const{
   uint64_t h=0xcbf29ce484222325ULL;
   for(auto x:b.v)h=(h^x)*0x100000001b3ULL;
   return h;
  }
 };
 struct SH{size_t operator()(const State&p)const{return MH{}(p.b)^(uint64_t(p.end)*65537+p.u*31+p.m);}};
 auto wings=[&](int start,const Mask&occ,int U,int limit,int total, auto&&ok,auto&&save){
  unordered_set<State,SH> layer;
  layer.insert({{},(uint16_t)start,0,0});
  while(!layer.empty()){
   unordered_set<State,SH> next;
   for(const auto&p:layer){
    save(p);
    const Mask all=occ.add(p.b);
    const auto &baseList=choices[U-p.u][limit-p.m];
    vector<int> cand;
    for(int j:baseList){
     const auto &x=z[j];
     if(2*((U-p.u-x.u)%2)>total-p.m-x.m||!ok(p.u+x.u,p.m+x.m))continue;
     if(x.u%2&&U%2==0&&total<4)continue;
     cand.push_back(j);
    }
    if(cand.empty())continue;
    for(int k=0;k<8;k++){
     const int t=T[p.end][k];
     const auto query=convert(all,inverseRel[t]);
     for(int j:cand){
      const auto &x=z[j];
      if(query.overlap(x.raw))continue;
      const auto q=convert(x.raw,relClass[t]);
      next.insert({p.b.add(q),(uint16_t)change[t][x.end],(uint8_t)(p.u+x.u),(uint8_t)(p.m+x.m)});
     }
    }
   }
   layer.swap(next);
  }
 };
 unordered_set<Mask,MH> ringSet,rotorSet;
 for(int s=0;s<NS;s++){
  Mask R,Q;int u=s;
  for(int k=0;k<6;k++){R.set(cls[u]);u=O[u];}
  assert(u==s);ringSet.insert(R);
  for(int j=0;j<5;j++){
   for(int k=0;k<5;k++){Q.set(cls[u]);u=O[u];}
   Q.set(cls[u]);u=A[u];
  }
  assert(u==s);rotorSet.insert(Q);
 }
 assert(ringSet.size()==840&&rotorSet.size()==504);
 vector<Mask> rings(ringSet.begin(),ringSet.end()),rotors(rotorSet.begin(),rotorSet.end());
 Mask universe;for(int c=0;c<720;c++)universe.set(c);
 auto supported=[&](const Mask &root,int K){
  Mask out=root;
  auto adds=[&](const vector<Mask>&pack){
   for(const auto &r:pack)if(r.common(root)<2)out=out.add(r);
  };
  adds(rings);if(out==universe)return true;
  if(K)adds(rotors);
  return out==universe;
 };
 struct Block{Mask b;int u,end;};
 vector<Block> cs;
 ifstream in(argv[2]);string h,trace;int du2;string tail;
 while(in>>du2>>h>>tail)cs.push_back({readMask(h),du2,raw(tail)});
 assert(!cs.empty());
 unordered_set<Mask,MH> seen;
 uint64_t candidates=0, disjoint=0, support=0, nuclei=0;
 for(const auto &mid:cs){
  const int U=24-mid.u;
  if(U<4)continue;
  auto side=[&](int start,const Mask& occupied){
   vector<unordered_set<Mask,MH>> ret(U+1);
   vector<unordered_set<State,SH>> seed(U+1);
   wings(start,occupied,U-2,0,0,[](int,int){return true;},[&](const State&p){
    for(int j=0;j<8;j++){
     const int t=T[p.end][j];const auto inv=convert(occupied.add(p.b),inverseRel[t]);
     for(const auto &q:cs){
      const int u=p.u+q.u;if(u>U-2||inv.overlap(q.b))continue;
      const auto ext=p.b.add(convert(q.b,relClass[t]));
      const auto end=change[t][q.end];
      seed[u].insert({ext,(uint16_t)end,(uint8_t)u,0});
     }
    }
   });
   for(int u=2;u<=U-2;u+=2)for(const auto &x:seed[u]){
    wings(x.end,occupied.add(x.b),U-2-u,0,0,[](int,int){return true;},[&](const State&p){
     ret[u+p.u].insert(x.b.add(p.b));
    });
   }
   return ret;
  };
  const auto L=side(revRaw(0),convert(mid.b,revCls));
  const auto R=side(mid.end,mid.b);
  for(int d=2;d<=U-2;d+=2)for(const auto &a:L[d]){
   const auto v=convert(a,revCls);
   for(const auto &b:R[U-d]){
    candidates++;
    if(v.overlap(b))continue;
    disjoint++;
    const auto root=mid.b.add(v).add(b);
    const int n=root.count();if(n>720||((720-n)%5))abort();
    if(!seen.insert(root).second)continue;
    if(supported(root,0)){support++;cout<<root.hex()<<'\n';}
   }
  }
  cerr<<"nuclei "<<++nuclei<<" pairs "<<candidates<<" disjoint "<<disjoint<<" distinct "<<seen.size()<<" support "<<support<<'\n';
 }
}
