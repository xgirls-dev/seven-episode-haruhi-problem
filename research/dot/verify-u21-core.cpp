#include <bits/stdc++.h>
using namespace std;
const int NS=5040, NZ=12;
struct Mask {
  uint64_t v[NZ]{};
  int common(const Mask&b)const{int n=0;for(int i=0;i<NZ&&n<2;i++)n+=__builtin_popcountll(v[i]&b.v[i]);return n;}
  void set(int x){v[x>>6]|=1ULL<<(x&63);}
  bool has(int x)const{return (v[x>>6]>>(x&63))&1;}
  void clear(int x){v[x>>6]&=~(1ULL<<(x&63));}
  bool overlap(const Mask&b)const{for(int i=0;i<NZ;i++)if(v[i]&b.v[i])return true;return false;}
  Mask add(const Mask&b)const{Mask c;for(int i=0;i<NZ;i++)c.v[i]=v[i]|b.v[i];return c;}
  string hex()const{ostringstream s;s<<std::hex;for(int i=NZ-1;i>=0;i--){if(i==NZ-1)s<<v[i];else s<<setfill('0')<<setw(16)<<v[i];}return s.str();}
};
int ids[117649],cls[NS];
array<uint8_t,7> st[NS];
uint16_t change[NS][NS],relClass[NS][NS];

struct Shape{int d,l,end;vector<int> state;};
vector<Shape> z;

struct G{Mask mask;uint64_t key=0;uint16_t tail=0;};
constexpr int bits=20;vector<G> cache;
int O[NS],A[NS],T[NS][1790];
struct Price{int d,e,first,last,cost;};vector<Price> prices;vector<string> words;
int code(const array<uint8_t,7>&a){int c=0;for(int i=0;i<6;i++)c=7*c+a[i];return c;}
vector<array<uint8_t,7>> normTargets;
int U,E,R,ne;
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
 const auto &h=z[i];for(int x:h.state)g.mask.set(relClass[s][x]);g.tail=change[s][h.end];return g;
}

int weight(int x){return x==0?0:x==1?4:5;}
int waste(int i,int j,int k){
 const int x=prices[i].last,y=prices[j].first,w=weight(x)+weight(y);
 if(k==1788)return max(x,y)>=1?w-4:w;
 if(k==1789)return max(x,y)>=2?w-5:w;
 return w+(k<8?0:k<52?5:k<348?10:15);
}
int main(int argc,char**argv){
 if(argc!=4)return 2;
 U=atoi(argv[2]);const int depth=atoi(argv[3]);R=858;E=2*U+(U%2?6:4);
 if(U<1||U>21||depth<1||depth>U)return 2;
 const uint64_t limit=0;const int shard=0,shards=1;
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
 for(int u=0;u<NS;u++)for(int v=0;v<NS;v++)relClass[u][v]=cls[change[u][v]];
 ifstream in(argv[1]);int d,l;string steps;
 while(in>>d>>l>>steps){
  const int f=5-(steps.front()-'0'),b=5-(steps.back()-'0');
  const int e=2*d+l-weight(f)-weight(b);if(e<0)abort();
  if(d>U||e>E)continue;
  Shape v{d,l,0,{0}};int u=0,p=0;
  for(int j=0;j<(int)steps.size();j++){
   for(int k=0;k<steps[j]-'0';k++){u=O[u];v.state.push_back(u);p++;}
   if(j+1<(int)steps.size()){u=A[u];v.state.push_back(u);p+=2;}
  }
  v.end=u;z.push_back(move(v));prices.push_back({d,e,min(f,2),min(b,2),p});words.push_back(steps);
 }


 cache.resize(1u<<bits);
 const int n=z.size(),INF=999;
 const int packed=find(words.begin(),words.end(),"55555")-words.begin();
 assert(packed<n&&prices[packed].d==0&&prices[packed].e==0);
 array<array<array<int,3>,3>,19> minimum;
 for(auto& v:minimum)for(auto& w:v)w.fill(INF);
 vector<vector<int>> cells((U+1)*9);
 auto ci=[](int u,int f,int l){return 9*u+3*f+l;};
 for(int i=0;i<n;i++){
  const auto p=prices[i];
  minimum[p.d][p.first][p.last]=min(minimum[p.d][p.first][p.last],p.e);
  cells[ci(p.d,p.first,p.last)].push_back(i);
 }
 for(auto& q:cells)sort(q.begin(),q.end(),[](int i,int j){return prices[i].e<prices[j].e;});
 auto seam=[](int a,int b,int k){
  const int w=weight(a)+weight(b),hi=max(a,b);
  if(k==1)return hi>0?w-4:999;
  if(k==2)return hi>1?w-5:999;
  return w;
 };
 // Remaining slack bound on (remaining joins, deficit, departing
 // endpoint category, whether a q or B still has to occur).
 using Stat=array<array<int,2>,3>;
 vector<vector<Stat>> lower(depth+1,vector<Stat>(U+1));
 for(auto& h:lower)for(auto& t:h)for(auto& f:t)f.fill(INF);
 for(int l=0;l<3;l++)lower[0][0][l][0]=weight(l);
 for(int h=1;h<=depth;h++)for(int u=0;u<=U;u++)
 for(int l=0;l<3;l++)for(int need=0;need<2;need++)
 for(int d=0;d<=u;d++)for(int f=0;f<3;f++)for(int b=0;b<3;b++)for(int k=1;k<=2;k++)
 lower[h][u][l][need]=min(lower[h][u][l][need],minimum[d][f][b]+seam(l,f,k)+lower[h-1][u-d][b][need&&(k==3)]);
 struct Route{int d,f,l,kind,cap,suf;};
 // Pre-filter resource cells; each geometric test still uses the
 // actual relabeled mask and corridor. Never merge geometries here.
 vector<vector<Route>> cacheRoutes((depth+1)*(U+1)*3*2*(E+1));
 auto ix=[&](int h,int u,int l,int mark,int e){return ((((h*(U+1)+u)*3+l)*2+mark)*(E+1)+e);};
 vector<bool> prepared(cacheRoutes.size(),false);
 const auto routes=[&](int h,int u,int l,int need,int e)->const vector<Route>& {
  int id=ix(h,u,l,need,e);
  auto& v=cacheRoutes[id];
  if(prepared[id])return v;
  prepared[id]=true;
  for(int d=u;d>=0;d--)for(int f=0;f<3;f++)for(int b=0;b<3;b++)
   for(int k=1;k<=2;k++){
    int rem=need&&(k==3);
    int su=lower[h-1][u-d][b][rem],c=e-seam(l,f,k)-su;
    if(c>=minimum[d][f][b])v.push_back({d,f,b,k,c,su});
   }
  return v;
 };
 auto len=[](int k){return k==1788?1:k==1789?2:k<8?3:k<52?4:k<348?5:6;};

 using Option=pair<int,uint16_t>;
 unordered_map<uint64_t,vector<Option>> tails;
 auto finalOptions=[&](int i,int u,int need,int e)->const vector<Option>& {
  const uint64_t key=((uint64_t(i)*(U+1)+u)*2+need)*(E+1)+e;
  if(tails.size()>=300000)tails.clear();
  auto [it,inserted]=tails.try_emplace(key);
  auto &v=it->second;
  if(!inserted)return v;
  const auto g=group(0,i);
  for(auto [d,f,l,k,cap,su]:routes(1,u,prices[i].last,need,e)){
   for(int j:cells[ci(d,f,l)]){
    if(prices[j].e>cap)break;
    const int first=k==1?1788:k==2?1789:0,stop=k<3?first+1:ne;
    for(int r=first;r<stop;r++){
     if(prices[j].e+waste(i,j,r)+su>e)break;
     auto b=group(T[g.tail][r],j).mask;
     if(r==1788)b.clear(cls[g.tail]);
     if(!g.mask.overlap(b))v.push_back({j,r});
    }
   }
  }
  return v;
 };

 unordered_map<uint64_t,vector<Option>> preTails;
 auto beforeFinalOptions=[&](int i,int u,int need,int e)->const vector<Option>& {
  const uint64_t key=((uint64_t(i)*(U+1)+u)*2+need)*(E+1)+e;
  if(preTails.size()>=120000)preTails.clear();
  auto [it,inserted]=preTails.try_emplace(key);
  auto &v=it->second;
  if(!inserted)return v;
  const auto g=group(0,i);
  for(auto [d,f,l,k,cap,su]:routes(2,u,prices[i].last,need,e))
   for(int j:cells[ci(d,f,l)]){
    if(prices[j].e>cap)break;
    const int first=k==1?1788:k==2?1789:0,stop=k<3?first+1:ne;
    for(int r=first;r<stop;r++){
     const int cost=prices[j].e+waste(i,j,r);
     if(cost+su>e)break;
     const auto &suffix=finalOptions(j,u-d,need&&(k==3),e-cost);
     if(suffix.empty())continue;
     const auto middle=group(T[g.tail][r],j);
     auto m=middle.mask;if(r==1788)m.clear(cls[g.tail]);
     if(g.mask.overlap(m))continue;
     const auto now=g.mask.add(m);
     for(auto [q,t]:suffix){
      auto b=group(T[middle.tail][t],q).mask;
      if(t==1788)b.clear(cls[middle.tail]);
      if(!now.overlap(b)){v.push_back({j,r});break;}
     }
    }
   }
  return v;
 };
 vector<pair<int,int>> trace;
 uint64_t starts=0,visits=0,tested=0,hits=0;
 bool truncated=false;
 function<void(int,int,int,int,int,int,int,const Mask&)> dfs=
 [&](int h,int i,int s,int u,int need,int e,int cost,const Mask& mask){
  if(limit&&visits>=limit){truncated=true;return;}
  visits++;
  if(!h){
   if(u||need||e+weight(prices[i].last)>E)return;
   const int total=e+weight(prices[i].last);
   ++hits;cout<<U<<':'<<(total-2*U)<<':'<<mask.hex()<<':';
   for(auto [j,k]:trace)cout<<k<<','<<words[j]<<';';
   cout<<'\n';
   return;
  }
  const auto g=group(s,i);
  // For a maximal packed T3 run, canonical spellings use k=0
  // throughout, or k=6 only as their last join. An independently
  // replayed mask and exit check certifies identical continuations.
  const bool afterSwitch=i==packed&&trace.size()>=2&&trace.back().second==6&&trace[trace.size()-2].first==packed;
  if(h<=2){
   const auto &opts=h==1?finalOptions(i,u,need,E-e):beforeFinalOptions(i,u,need,E-e);
   for(auto [j,r]:opts){
    if(i==packed&&j==packed&&r<8&&(afterSwitch||(r!=0&&r!=6)))continue;
    const int v=e+prices[j].e+waste(i,j,r),nextCost=cost+prices[j].cost+len(r);
    if(nextCost>R)continue;
    const int t=T[g.tail][r];auto b=group(t,j).mask;
    if(r==1788)b.clear(cls[g.tail]);
    ++tested;
    if(mask.overlap(b))continue;
    trace.push_back({j,r});
    dfs(h-1,j,t,u-prices[j].d,need&&(r<1788),v,nextCost,mask.add(b));
    trace.pop_back();
    if(truncated)break;
   }
   return;
  }
  for(auto [d,f,l,k,cap,su]:routes(h,u,prices[i].last,need,E-e)){
   if(truncated)return;
   for(int j:cells[ci(d,f,l)]){
    const int cheap=prices[j].e;
    if(cheap>cap||truncated)break;
    const int first=k==1?1788:k==2?1789:0,stop=k<3?first+1:ne;
    for(int r=first;r<stop;r++){
     if(i==packed&&j==packed&&r<8&&(afterSwitch||(r!=0&&r!=6)))continue;
     const int v=e+cheap+waste(i,j,r),nextCost=cost+prices[j].cost+len(r);
     if(v+su>E)break;
     if(nextCost>R)continue;
     const int t=T[g.tail][r],mergeClass=r==1788?cls[g.tail]:-1;
     ++tested;
     // On a cache miss, sample actual relabeled classes first.
     // Discovering even one forbidden overlap is conclusive.
     const uint64_t key=t*z.size()+j+1;
     if(cache[(key*11400714819323198485ull)>>(64-bits)].key!=key){
      const auto& raw=z[j].state;
      const int stride=max(1,int(raw.size()/10));
      bool collision=false;
      for(int q=0;q<(int)raw.size();q+=stride){
       int a=relClass[t][raw[q]];
       if(a!=mergeClass&&mask.has(a)){collision=true;break;}
      }
      if(collision)continue;
     }
     auto b=group(t,j).mask;
     if(mergeClass>=0)b.clear(mergeClass);
     if(mask.overlap(b))continue;
     trace.push_back({j,r});
     dfs(h-1,j,t,u-d,need&&(k==3),v,nextCost,mask.add(b));
     trace.pop_back();
     if(truncated)break;
    }
   }
  }
 };
 vector<int> root;
 for(int i=0;i<n;i++){
  const auto p=prices[i];int e=p.e+weight(p.first);
  if(e+lower[depth][U-p.d][p.last][1]<=E)root.push_back(i);
 }
 sort(root.begin(),root.end(),[](int i,int j){return prices[i].d>prices[j].d;});
 for(size_t ix=shard;ix<root.size();ix+=shards){
  const int i=root[ix];const auto p=prices[i];
  trace={{i,-1}};++starts;
  const auto first=group(0,i).mask;
  dfs(depth,i,0,U-p.d,1,p.e+weight(p.first),p.cost,first);
  if(truncated)break;
 }
 cerr<<"deficit "<<U<<" joins "<<depth<<" starts "<<starts<<" visits "<<visits<<" masks "<<tested
     <<" profiles "<<hits<<" truncated "<<truncated<<'\n';
}
