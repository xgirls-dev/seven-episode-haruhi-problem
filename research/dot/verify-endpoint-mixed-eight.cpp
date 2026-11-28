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

struct G{Mask mask;uint16_t tail;};
vector<unique_ptr<G>> cache;
int O[NS],A[NS],T[NS][54];
struct Price{int d,e,first,last,cost;};vector<Price> prices;
long long calls=0,tries=0;
int code(const array<uint8_t,7>&a){int c=0;for(int i=0;i<6;i++)c=7*c+a[i];return c;}
vector<array<uint8_t,7>> normTargets;
int U,E,R=858,ne,X,root;bool isCycle;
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
 if(int(normTargets.size())-before!=(d==3?8:44))abort();
}
G& group(int s,int i){int id=s*z.size()+i;auto &v=cache[id];if(v)return *v;v=make_unique<G>();auto &g=*v;
 const auto &h=z[i];for(int x:h.state)g.mask.set(cls[change[s][x]]);g.tail=change[s][h.end];return g;}
unordered_set<string> seen;
vector<vector<uint64_t>> links;
int weight(int x){return x==0?0:x==1?4:5;}
int cost(int k){return k==52?1:k==53?2:k<8?3:4;}
int bonus(int i,int j,int k){int x=max(prices[i].last,prices[j].first);return k==52&&x==0?4:k==53&&x<2?5:0;}
int waste(int i,int j,int k){
 const int x=prices[i].last,y=prices[j].first,w=weight(x)+weight(y);
 if(k==52)return max(x,y)>=1?w-4:w;
 if(k==53)return max(x,y)>=2?w-5:w;
 return w+(k<8?0:5);
}

void emit(int u,int pc,int e,int dup,int bn,int bon,const Mask &p){
 if(e>E||dup<0||dup>X||bn>dup||pc>R)return;
 seen.insert(to_string(u)+":"+to_string(pc)+":"+to_string(e)+":"+to_string(dup)+":"+to_string(bon)+":"+to_string(bn)+":"+p.hex());
}
void dfs(int s,int i,int u,int e,int pc,int dup,int bn,int bon,const Mask& cover){
 ++calls;
 const auto &g=group(s,i);const int tail=g.tail;
 if(!isCycle)emit(u,pc,e+weight(prices[i].last),dup,bn,bon,cover);
 else for(int k=0;k<54;k++){
  if(k>=ne&&k<52)continue;
  if(T[tail][k]!=0)continue;
  const int be=bonus(i,root,k);
  emit(u,pc+cost(k),e+waste(i,root,k),dup-(k==52),bn+bool(be),bon+be,cover);
 }
 for(int j=0;j<(int)z.size();j++){
  const auto &p=prices[j];int ud=u+p.d,ep=e+p.e;if(ud>U||ep>E)continue;
  uint64_t bits=links[i][j];while(bits){
   int k=__builtin_ctzll(bits);bits&=bits-1;
   int ee=ep+waste(i,j,k),cc=pc+p.cost+cost(k);
   if(ee>E||cc>R)continue;
   const int be=bonus(i,j,k),bb=bn+bool(be),bc=bon+be;
   if(bb>X)continue;
   ++tries;int v=T[tail][k];const auto &h=group(v,j);
   Mask fresh=h.mask;if(k==52)fresh.clear(cls[tail]);
   int extra=0;for(int q=0;q<NZ;q++)extra+=__builtin_popcountll(cover.v[q]&fresh.v[q]);
   if(extra+dup<=X+isCycle)dfs(v,j,ud,ee,cc,extra+dup,bb,bc,cover.add(fresh));
  }
 }
}
int main(int argc,char**argv){
 if(argc!=6)return 2; U=atoi(argv[5]);
 E=atoi(argv[2]);X=atoi(argv[3]);isCycle=atoi(argv[4]);if(E<0||E>6||X<0||X>6)return 2;
 corridors(3);ne=normTargets.size();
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
   y=p;rotate(y.begin(),y.begin()+1,y.end());T[u][52]=ids[code(y)];
   y={p[2],p[3],p[4],p[5],p[1],p[6],p[0]};T[u][53]=ids[code(y)];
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
 cache.resize(NS*z.size());links.assign(z.size(),vector<uint64_t>(z.size()));
 for(int i=0;i<(int)z.size();i++)for(int j=0;j<(int)z.size();j++){
  if(prices[i].d+prices[j].d>U||prices[i].e+prices[j].e>E)continue;
  const auto &g=group(0,i);
  for(int k=0;k<54;k++){
   if(k>=ne&&k<52)continue;
   if(waste(i,j,k)+prices[i].e+prices[j].e>E)continue;
   Mask next=group(T[g.tail][k],j).mask;
   if(k==52)next.clear(cls[g.tail]);
   if(g.mask.common(next)<=X+isCycle||X+isCycle>=2)links[i][j]|=1ULL<<k;
  }
 }
 for(int i=0;i<(int)z.size();i++){
  root=i;const auto p=prices[i];int e=p.e+(isCycle?0:weight(p.first));
  if(e<=E)dfs(0,i,p.d,e,p.cost,0,0,0,group(0,i).mask);
 }
 cerr<<"cycles "<<isCycle<<" excess "<<X<<" slack "<<E<<" shapes "<<z.size()<<" prefixes "<<calls<<" bridges "<<tries<<" profiles "<<seen.size()<<endl;
 for(const string &s:seen)cout<<s<<'\n';
}
