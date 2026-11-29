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
 if(argc!=4&&argc!=5)return 2;
 const int goal=argc==5?atoi(argv[4]):24;if(goal<1||goal>24)return 2;
 const int cap=atoi(argv[3]); if(cap<47||cap>57)return 2;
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

 int r0;array<uint8_t,7> rx=st[0];reverse(rx.begin(),rx.begin()+6);r0=ids[code(rx)];
 int revCls[720];
 for(int i=0;i<NS;i++){
  auto p=st[i];reverse(p.begin(),p.begin()+6);
  revCls[cls[i]]=cls[ids[code(p)]];
 }
 auto readMask=[](string hex){
  Mask m;
  for(int i=0,j=(int)hex.size();j>0;j-=16,i++){
   const int k=max(0,j-16);
   m.v[i]=stoull(hex.substr(k,j-k),nullptr,16);
  }
  return m;
 };
 auto rel=[](const Mask &m,int s){
  Mask out;
  for(int b=0;b<NZ;b++)for(uint64_t t=m.v[b];t;t&=t-1)
   out.set(relClass[s][64*b+__builtin_ctzll(t)]);
  return out;
 };
 struct Tail{int u,e;Mask b,l;string trace;};
 vector<Tail> v[3];
 ifstream in(argv[2]);int f,d,c;string hex,end,trace;
 while(in>>f>>d>>c>>hex>>end>>trace){
  Tail p{d,c,readMask(hex),{},trace=="-"?"":trace};
  auto w=rel(p.b,r0);
  for(int b=0;b<NZ;b++)for(uint64_t t=w.v[b];t;t&=t-1)
   p.l.set(revCls[64*b+__builtin_ctzll(t)]);
  v[f].push_back(p);
 }
 struct Pair{int i,j,u,delta;};
 vector<Pair> list[25][11][3][3];
 for(int d=0;d<=24;d++)for(int e=47;e<=cap;e++)for(int f=0;f<3;f++)for(int b=0;b<3;b++)
 for(int i=0;i<(int)v[f].size();i++)for(int j=0;j<(int)v[b].size();j++){
  const auto &l=v[f][i],&r=v[b][j];
  const int u=d+l.u+r.u,diff=e+l.e+r.e-2*u;
  if(u!=goal||diff>cap-2*goal||(l.trace.empty()&&r.trace.empty()))continue;
  list[d][e-47][f][b].push_back({i,j,u,diff});
 }
 ifstream full(argv[1]);int m,cy;
 string steps;
 uint64_t rows=0,tests=0,hits=0;
 int maxm[23]{};
 while(full>>d>>m>>steps>>cy){
  const int f=5-(steps.front()-'0'),b=5-(steps.back()-'0');
  const int e=2*d+m-weight(f)-weight(b);
  if(e<47||e>cap)continue;
  const auto &groups=list[d][e-47][min(f,2)][min(b,2)];
  if(groups.empty())continue;
  rows++;
  int u=0;Mask mm;mm.set(cls[0]);
  for(int i=0;i<(int)steps.size();i++){
   for(int j=0;j<steps[i]-'0';j++){u=O[u];mm.set(cls[u]);}
   if(i+1<(int)steps.size()){u=A[u];mm.set(cls[u]);}
  }
  for(const auto &q:groups){
   const auto &l=v[min(f,2)][q.i],&r=v[min(b,2)][q.j];
   tests++;
   if(mm.overlap(l.l))continue;
   const auto rm=rel(r.b,u);
   if(rm.overlap(mm)||rm.overlap(l.l))continue;
   hits++;
   cout<<q.u<<':'<<q.delta<<':'<<steps<<':'<<l.trace<<':'<<r.trace<<'\n';
  }
 }
 cerr<<"expensive shapes "<<rows<<" compatible tails "<<tests<<" spellings "<<hits<<'\n';
}
