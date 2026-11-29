#include <bits/stdc++.h>
using namespace std;
const int NS=5040, NZ=12;
struct Mask {
  uint64_t v[NZ]{};
  bool operator==(const Mask&) const = default;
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
 if(argc!=4)return 2; const int want=atoi(argv[3]); if(want<0||want>1)return 2; corridors(3);if(want)corridors(4);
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
  if(dm>6)continue;
  int u=0;Mask b;b.set(cls[0]);
  for(int i=0;i<(int)word.size();i++){
   for(int j=0;j<word[i]-'0';j++){u=O[u];b.set(cls[u]);}
   if(i+1<(int)word.size()){u=A[u];b.set(cls[u]);}
  }
  z.push_back({du,dm,u,b});
 }
 vector<int> choices[25][7];
 for(int u=0;u<=24;u++)for(int m=0;m<=6;m++)
 for(int p=0;p<(int)z.size();p++)if(z[p].u<=u&&z[p].m<=m)choices[u][m].push_back(p);
 struct State{
  Mask b;
  uint16_t end;
  uint8_t u,m,t4;
  bool operator==(const State&)const=default;
 };
 struct MH{
  size_t operator()(const Mask&b)const{
   uint64_t h=0xcbf29ce484222325ULL;
   for(auto x:b.v)h=(h^x)*0x100000001b3ULL;
   return h;
  }
 };
 struct SH{size_t operator()(const State&p)const{return MH{}(p.b)^(uint64_t(p.end)*65537+p.u*31+p.m+uint64_t(p.t4)*100003);}};
 auto wings=[&](int start,const Mask&occ,int U,int limit,int total, auto&&ok,auto&&save){
  unordered_set<State,SH> layer;
  layer.insert({{},(uint16_t)start,0,0,0});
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
    for(int k=0;k<(want&&!p.t4?52:8);k++){
     const int t=T[p.end][k];
     const auto query=convert(all,inverseRel[t]);
     for(int j:cand){
      const auto &x=z[j];
      if(query.overlap(x.raw))continue;
      const auto q=convert(x.raw,relClass[t]);
      next.insert({p.b.add(q),(uint16_t)change[t][x.end],(uint8_t)(p.u+x.u),(uint8_t)(p.m+x.m),(uint8_t)(p.t4+(k>=8))});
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
 unordered_set<Mask,MH> seen[7];
 uint64_t count[3][7]{},tests[3]{},physical[3]{},good[7]{};
 ifstream in(argv[2]);int d,M,X;string h,start,tail;
 uint64_t n=0;
 while(in>>d>>M>>X>>h>>start>>tail){
  n++;assert(d<=24&&M<=6&&X<=2);
  const auto core=readMask(h);
  const int U=24-d,rstart=raw(start),rtail=raw(tail);
  vector<tuple<Mask,int,int>> L[25];
  int best[25];fill(best,best+25,99);
  wings(revRaw(rstart),convert(core,revCls),U,M/2,M,[](int,int){return true;},[&](const State&p){
   best[U-p.u]=min(best[U-p.u],int(p.m));
   L[p.u].push_back({convert(p.b,revCls),p.m,p.t4});
  });
  bool ok[25][7]{};
  for(int u=0;u<=U;u++)for(int m=0;m<=M;m++)
   for(int t=u;t<=U;t++)if(best[t]+m+2*((t-u)%2)<=M){ok[u][m]=true;break;}
  wings(rtail,core,U,M,M,[&](int u,int m){return ok[u][m];},[&](const State&r){
   if(r.m<best[r.u]||r.m+best[r.u]>M)return;
   for(const auto &[left,loss,t4]:L[U-r.u]){
    if(t4+r.t4!=want)continue;
    const int K=M-loss-r.m;if(K<0||loss>r.m)continue;
    tests[X]++;
    if(left.overlap(r.b))continue;
    assert(K<=6);physical[X]++;count[X][K]++;
    const auto profile=core.add(left).add(r.b);
    if(!seen[K].insert(profile).second)continue;
    if(supported(profile,K)){good[K]++;cout<<K<<':'<<profile.hex()<<':'<<n<<'\n';}
   }
  });
  if(n%100==0||M==5)cerr<<"bodies "<<n<<" tests "<<tests[0]<<" physical "<<physical[0]<<'\n';
 }
 cerr<<"completed bodies "<<n<<" shapes "<<z.size()<<'\n';
 for(int x=0;x<3;x++){
  cerr<<"X "<<x<<" tests "<<tests[x]<<" physical "<<physical[x]<<" by rotor";
  for(int k=0;k<=6;k++)cerr<<' '<<count[x][k];
  cerr<<'\n';
 }
 cerr<<"distinct";for(int k=0;k<=6;k++)cerr<<' '<<seen[k].size();cerr<<'\n';
 cerr<<"supported";for(int k=0;k<=6;k++)cerr<<' '<<good[k];cerr<<'\n';
}
