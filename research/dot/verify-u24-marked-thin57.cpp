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
uint16_t change[NS][NS], relClass[NS][720], inverseRel[NS][720];

struct Shape{int end;Mask mask;};
vector<Shape> z;
using Word=__uint128_t;
vector<Word> words;
Word wordCode(const string& s){assert(s.size()<=48);Word x=1;for(char c:s)x=x*6+c-'0';return x;}
Word wordReverse(Word x){Word z=1;while(x!=1){z=z*6+x%6;x/=6;}return z;}
string wordText(Word x){string z;while(x!=1){z+=char('0'+x%6);x/=6;}reverse(z.begin(),z.end());return z;}

struct G{Mask mask;uint64_t key=0;uint16_t tail=0;};
constexpr int bits=20;vector<G> cache;
int O[NS],A[NS],T[NS][1790];
struct Price{uint8_t d,e,first,last;uint16_t cost;};vector<Price> prices;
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
 if(argc!=6&&argc!=8)return 2;
 U=atoi(argv[2]);R=atoi(argv[3]);S=atoi(argv[4]);K=atoi(argv[5]);X=S-K;
 H=9+3*U-(4314-5*R);E=H-S;
 if(argc==8){U-=atoi(argv[6]); E-=atoi(argv[7]);}
 if(E<0||E>57||K<0||X<0)return 2;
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
 if(const char* t=getenv("HARUHI_ROWS")){size_t cap=stoull(t);z.reserve(cap);prices.reserve(cap);words.reserve(cap);}
 ifstream in(argv[1]);int d,l;string steps;
 while(in>>d>>l>>steps){
  const int f=5-(steps.front()-'0'),b=5-(steps.back()-'0');
  const int e=2*d+l-weight(f)-weight(b);if(e<0)abort();
  // A chain has at most two adjoining rebates of at most five each.
  if(d>U||e>E||l>E-2*U+10)continue;
  Shape v{}; v.mask.set(cls[0]);int u=0,p=0;
  for(int j=0;j<(int)steps.size();j++){
   for(int k=0;k<steps[j]-'0';k++){u=O[u];v.mask.set(cls[u]);p++;}
   if(j+1<(int)steps.size()){u=A[u];v.mask.set(cls[u]);p+=2;}
  }
  v.end=u;z.push_back(move(v));prices.push_back({uint8_t(d),uint8_t(e),uint8_t(f),uint8_t(b),uint16_t(p)});words.push_back(wordCode(steps));
 }


 cache.resize(1u<<bits);
 const int n=z.size(),INF=255;cerr<<"loaded "<<n<<" shapes for E="<<E<<'\n';
 assert(n<(1<<24));
 vector<vector<int>> cells((U+1)*9);
 for(int j=0;j<n;j++)cells[9*prices[j].d+3*min(2,int(prices[j].first))+min(2,int(prices[j].last))].push_back(j);
 for(auto& c:cells)sort(c.begin(),c.end(),[](int i,int j){return prices[i].e<prices[j].e;});
 vector<uint8_t> exact(size_t(U+1)*n,INF);
 auto key=[&](int u,int j){return size_t(u)*n+j;};
 using Q=array<int,3>;priority_queue<Q,vector<Q>,greater<Q>> queue;
 auto expand=[&](int v,int u,int i){
  const auto p=prices[i];
  if(v+weight(p.last)+2*(U-u)-5>E)return;
  const auto &g=z[i];
  Mask query[2];
  for(int k=0;k<2;k++){
   auto mask=g.mask;if(k==0)mask.clear(cls[g.end]);
   const auto& rev=inverseRel[T[g.end][1788+k]];
   for(int b=0;b<NZ;b++)for(uint64_t t=mask.v[b];t;t&=t-1)
    query[k].set(rev[64*b+__builtin_ctzll(t)]);
  }
  for(int d=0;d<=U-u;d++)for(int f=0;f<3;f++){
   const int hi=max(f,int(p.last)),w=weight(f)+weight(p.last);
   for(int k=0;k<2;k++){
    if(hi<k+1)continue;
    const int seam=w-(4+k);
    for(int b=0;b<3;b++){
     const int ecap=min(E,E-weight(b)-2*(U-u-d)+5)-v-seam;
     if(ecap<0)continue;
     for(int j:cells[9*d+3*f+b]){
      const int e=prices[j].e;if(e>ecap)break;
      const int nv=v+e+seam;const auto nk=key(u+d,j);
      if(nv>=exact[nk]||query[k].overlap(z[j].mask))continue;
      exact[nk]=nv;queue.push({nv,u+d,j});
     }
    }
   }
  }
 };
 // A prefix with no special seam consists of just one A chain.
 for(int i=0;i<n;i++){
  const auto p=prices[i];
  if(p.e+weight(p.first)<=E)expand(p.e+weight(p.first),p.d,i);
 }
 cerr<<"initialized transfer queue "<<queue.size()<<'\n'; vector<int> lower(U+1,INF);
 while(!queue.empty()){
  const auto [v,u,i]=queue.top();queue.pop();
  if(v!=exact[key(u,i)])continue;
  lower[u]=min(lower[u],v+weight(prices[i].last));
  expand(v,u,i);
 }
 for(int u=0;u<=U;u++)cerr<<u<<' '<<lower[u]<<'\n';
 vector<int> active;
 vector<int> goals{17,18,19,20,21,22,23};
 if(const char *v=getenv("HARUHI_GOALS")){
  goals.clear();string tmp=v;replace(tmp.begin(),tmp.end(),',',' ');istringstream in(tmp);
  int k;while(in>>k){assert(k>0&&k<=U);goals.push_back(k);}
 }
 for(int u:goals){if(u!=U)return 2;if(lower[u]<=min(E,2*u+9))active.push_back(u);}
 if(active.empty())return 0;

 vector<int> idsInOrder(n),reverseId(n,-1);
 iota(idsInOrder.begin(),idsInOrder.end(),0);
 sort(idsInOrder.begin(),idsInOrder.end(),[&](int a,int b){return words[a]<words[b];});
 for(int i=0;i<n;i++){
  if(reverseId[i]>=0)continue;
  const auto key=wordReverse(words[i]);
  const auto it=lower_bound(idsInOrder.begin(),idsInOrder.end(),key,[&](int a,Word b){return words[a]<b;});
  if(it==idsInOrder.end()||words[*it]!=key)abort();
  reverseId[i]=*it;reverseId[*it]=i;
 }
 idsInOrder.clear();idsInOrder.shrink_to_fit();
 vector<pair<int,int>> trace;
 int G,B;
 uint64_t tests=0,visits=0,cores=0;
 auto lowerTail=[&](int i,int left,bool sp){
  int z=exact[key(left+prices[i].d,reverseId[i])];
  const int a=z==INF?INF:z-prices[i].e;
  return !left&&sp?min(a,weight(prices[i].last)):a;
 };

 vector<vector<uint32_t>> nxt((U+1)*3);
 for(int j=0;j<n;j++){
  const auto p=prices[j];
  for(int u=p.d;u<=U;u++){
   const uint8_t x=exact[key(u,reverseId[j])];
   const int y=min<int>(x,u==p.d?p.e+weight(p.last):INF);
   if(y<=E)nxt[3*u+min(2,int(p.first))].push_back((uint32_t(y)<<24)|j);
  }
 }
 for(auto& c:nxt)sort(c.begin(),c.end());
 function<void(int,int,int,int,bool,const Mask&)> dfs;
 dfs=[&](int i,int s,int left,int v,bool sp,const Mask& mask){
  visits++;
  const auto p=prices[i];
  if(!left&&sp&&v+weight(p.last)<=B){
   cores++;
   cout<<G<<':'<<(v+weight(p.last)-2*G)<<':'<<mask.hex()<<':';
   for(auto [j,k]:trace)cout<<k<<','<<wordText(words[j])<<';';
   cout<<'\n';
  }
  const auto g=group(s,i);
  const int dest[2]={T[g.tail][1788],T[g.tail][1789]};
  Mask query[2];
  for(int k=0;k<2;k++){
   auto m=mask;if(k==0)m.clear(cls[g.tail]);
   const auto &map=inverseRel[dest[k]];
   for(int b=0;b<NZ;b++)for(uint64_t t=m.v[b];t;t&=t-1)
    query[k].set(map[64*b+__builtin_ctzll(t)]);
  }
  for(int f=0;f<3;f++)for(int k=0;k<2;k++){
   if(max(f,int(p.last))<k+1)continue;
   const int seam=weight(f)+weight(p.last)-(k+4);
   const int cap=B-v-seam;
   for(const uint32_t packed:nxt[3*left+f]){
    const int cost=packed>>24,j=packed&0xffffff;
    if(cost>cap)break;
    tests++;
    if(query[k].overlap(z[j].mask))continue;
    auto next=group(dest[k],j).mask;
    trace.push_back({j,1788+k});
    dfs(j,dest[k],left-prices[j].d,v+seam+prices[j].e,true,mask.add(next));
    trace.pop_back();
   }
  }
 };
 for(int goal:active){
  G=goal;B=min(E,2*G+9);tests=visits=cores=0;
  for(int i=0;i<n;i++){
   const auto p=prices[i];if(p.d>G)continue;
   const int cost=p.e+weight(p.first);
   if(cost+lowerTail(i,G-p.d,false)>B)continue;
   trace={{i,-1}};const auto seed=group(0,i).mask;
   dfs(i,0,G-p.d,cost,false,seed);
  }
  cerr<<"core "<<G<<" visits "<<visits<<" tests "<<tests<<" spellings "<<cores<<'\n';
 }
}
