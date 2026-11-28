#include <bits/stdc++.h>
using namespace std;
const int NS=5040, NZ=12;
struct Mask {
  uint64_t v[NZ]{};
  int common(const Mask&b)const{int n=0;for(int i=0;i<NZ&&n<2;i++)n+=__builtin_popcountll(v[i]&b.v[i]);return n;}
  void set(int x){v[x>>6]|=1ULL<<(x&63);}
  void clear(int x){v[x>>6]&=~(1ULL<<(x&63));}
  bool overlap(const Mask&b)const{for(int i=0;i<NZ;i++)if(v[i]&b.v[i])return true;return false;}
  Mask add(const Mask&b)const{Mask c;for(int i=0;i<NZ;i++)c.v[i]=v[i]|b.v[i];return c;}
  string hex()const{ostringstream s;s<<std::hex;for(int i=NZ-1;i>=0;i--){if(i==NZ-1)s<<v[i];else s<<setfill('0')<<setw(16)<<v[i];}return s.str();}
};
int ids[117649],cls[NS];
array<uint8_t,7> st[NS];
uint16_t change[NS][NS];

struct Shape{int d,l,end;vector<int> state;};
vector<Shape> z;

struct G{Mask mask;uint64_t key=0;uint16_t tail=0;};
constexpr int bits=20;vector<G> cache;
int O[NS],A[NS],T[NS][1790];
struct Price{int d,e,first,last,cost;};vector<Price> prices;
long long calls=0,tries=0;
int code(const array<uint8_t,7>&a){int c=0;for(int i=0;i<6;i++)c=7*c+a[i];return c;}
vector<array<uint8_t,7>> normTargets;
int U,E,R,ne,extra=0,S,K,X,H,cyclic,dupBudget;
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
 const auto &h=z[i];for(int x:h.state)g.mask.set(cls[change[s][x]]);g.tail=change[s][h.end];return g;
}

struct Opt{int j,slack,repeats,bonus;};
int weight(int x){return x==0?0:x==1?4:5;}
int bonus(int i,int j,int k){const int x=max(prices[i].last,prices[j].first);return k==1788&&x==0?4:k==1789&&x<2?5:0;}
int waste(int i,int j,int k){
 const int x=prices[i].last,y=prices[j].first,w=weight(x)+weight(y);
 if(k==1788)return max(x,y)>=1?w-4:w;
 if(k==1789)return max(x,y)>=2?w-5:w;
 return w+(k<8?0:k<52?5:k<348?10:15);
}
int main(int argc,char**argv){
 if(argc!=6)return 2;
 U=atoi(argv[2]);E=atoi(argv[3]);X=atoi(argv[4]);cyclic=atoi(argv[5]);
 if(E<0||E>42||X<0)return 2;
 dupBudget=cyclic?2*X+2:X;
 corridors(3);if(E>=5)corridors(4);if(E>=10)corridors(5);if(E>=15)corridors(6);ne=normTargets.size();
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
  v.end=u;z.push_back(move(v));prices.push_back({d,e,f,b,p});
 }

 cache.resize(1u<<bits);
 vector<vector<Opt>> moves(z.size());int n=z.size();
 vector<vector<int>> choice((U+1)*(E+1));
 vector<vector<int>> buckets((U+1)*(E+1));
 auto key2=[&](int u,int e){return u*(E+1)+e;};
 for(int j=0;j<n;j++)buckets[key2(prices[j].d,prices[j].e)].push_back(j);
 vector<uint8_t> needed(choice.size());
 for(auto p:prices)needed[key2(U-p.d,E-p.e)]=1;
 for(int u=0;u<=U;u++)for(int e=0;e<=E;e++)if(needed[key2(u,e)]){
  auto &v=choice[key2(u,e)];
  for(int d=0;d<=u;d++)for(int sl=0;sl<=e;sl++){
   const auto &src=buckets[key2(d,sl)];
   v.insert(v.end(),src.begin(),src.end());
  }
 }
 for(int i=0;i<n;i++){
 const auto g=group(0,i);
 for(int j:choice[key2(U-prices[i].d,E-prices[i].e)]){
  const auto f=prices[i],p=prices[j];
  const int cap=X+cyclic;
  auto shared=[&](int k,int bound){
   Mask next=group(T[g.tail][k],j).mask;
   if(k==1788)next.clear(cls[g.tail]);
   int dup=0;
   for(int m=0;m<NZ&&dup<=bound;m++)dup+=__builtin_popcountll(g.mask.v[m]&next.v[m]);
   return dup;
  };
  const int unused=weight(f.last)+weight(p.first), levels[5]={0,8,52,348,1788};
  // All relabelings of a fixed long seam length have the same
  // slack and bonus. Keep only their minimum adjacent overlap.
  int best=cap+1;
  for(int w=0;w<4&&best;w++){
   int price=p.e+unused+5*w;
   if(price+f.e>E)break;
   int next=best;
   for(int k=levels[w];k<levels[w+1]&&next;k++)next=min(next,shared(k,next-1));
   if(next<best){best=next;moves[i].push_back({j,price,best,0});}
  }
  for(int k=1788;k<1790;k++){
   const int b=bonus(i,j,k),w=p.e+waste(i,j,k)+(b?5-b:0);
   if((b&&!X)||w+f.e>E)continue;
   int dup=shared(k,cap);
   if(dup<=cap)moves[i].push_back({j,w,dup,b!=0});
  }
 }}
 const int base=max(X,dupBudget)+1,INF=255;
 vector<uint8_t> exact(size_t(U+1)*base*(X+1)*n,INF);
 auto key=[&](int u,int d,int b,int i){return ((size_t(u)*base+d)*(X+1)+b)*n+i;};
 using Q=array<int,5>;priority_queue<Q,vector<Q>,greater<Q>> pq;

 vector<vector<int>> lower(U+1,vector<int>(X+1,INF));
 for(int fs=0;fs<(cyclic?3:1);fs++){
 fill(exact.begin(),exact.end(),INF);
 for(int i=0;i<n;i++){
  auto p=prices[i];int v=p.e+(cyclic?0:weight(p.first));
  if((!cyclic||min(2,p.first)==fs)&&v<=E){exact[key(p.d,0,0,i)]=v;pq.push({v,p.d,0,0,i});}
 }
 while(!pq.empty()){
  auto [v,u,d,b,i]=pq.top();pq.pop();if(v!=exact[key(u,d,b,i)])continue;
  const int last=prices[i].last, hi=max(last,fs), wsl=weight(last)+weight(fs);
  for(int seam=0;seam<(cyclic?3:1);seam++){
   int close=cyclic&&seam&&hi<seam;
   int add=cyclic?wsl:weight(last);
   if(cyclic&&seam) {
    int reward=seam==1?4:5;
    add+=close?5-reward:-reward;
   }
   int used=b+close;
   if(used>X)continue;
   int r=max(used,cyclic?max(0,(d-1)/2):d);
   int cost=v+add+5*(r-used);
   if(r<=X&&cost<=E)lower[u][r]=min(lower[u][r],cost);
  }
  for(const auto m:moves[i]){
   int uu=u+prices[m.j].d,dd=d+m.repeats,bb=b+m.bonus,w=v+m.slack;
   if(uu>U||dd>dupBudget||bb>X||w>E)continue;
   size_t t=key(uu,dd,bb,m.j);if(w<exact[t]){exact[t]=w;pq.push({w,uu,dd,bb,m.j});}
  }
 }
 }
 for(int u=0;u<=U;u++)for(int r=0;r<=X;r++)if(lower[u][r]<INF)cout<<u<<':'<<r<<':'<<lower[u][r]<<'\n';
}
