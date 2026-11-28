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
int O[NS],A[NS],T[NS][9];
vector<string> words;
long long calls=0,tries=0;
int code(const array<uint8_t,7>&a){int c=0;for(int i=0;i<6;i++)c=7*c+a[i];return c;}
vector<array<uint8_t,7>> normTargets;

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
uint16_t reachable[5][5];
int w[5],capU;
bool cycle;
bool test(const Mask &p,int i){return (p.v[i>>6]>>(i&63))&1;}
void emit(int u,int pc,const Mask& p){
 seen.insert(to_string(u)+":"+to_string(pc)+":"+p.hex());
}
void dfs(int s,int i,int u,int pc,const Mask& cover){
 ++calls;
 const auto &g=group(s,i);const int tail=g.tail;
 if(!cycle&&words[i].back()=='5')emit(u,pc,cover);
 if(cycle&&words[i].back()=='5'&&words[capU].front()=='5')
  for(int k=0;k<8;k++)if(T[tail][k]==0)emit(u,pc+3,cover);
 for(int j=0;j<5;j++){
  int ud=u+z[j].d;if(ud>7)continue;
  int bits=reachable[i][j];
  // Pair liveness pruning assumed zero non-seam overlap. Closing q
  // may also merge the initial class; try those exact closures separately.
  for(int k=0;k<9;k++){
   int v=T[tail][k],nc=pc+w[j]+(k==8?1:3);
   if(nc>=858)continue;
   const bool closing=cycle&&T[group(v,j).tail][8]==0&&
    (words[j].back()=='4')!=(words[capU].front()=='4');
   if(!closing&&!(bits&(1<<k)))continue;
   if(closing){
    const int ends=(words[i].back()=='4')+(words[j].front()=='4');
    if(ends==2||(k==8)!=(ends==1))continue;
   }
   ++tries;
   const auto &h=group(v,j);
   Mask fresh=h.mask;if(k==8)fresh.clear(cls[tail]);
   if(closing&&test(fresh,cls[0])){
    Mask net=fresh;net.clear(cls[0]);
    if(!cover.overlap(net))emit(ud,nc+1,cover.add(net));
   }
   if((bits&(1<<k))&&!cover.overlap(fresh))dfs(v,j,ud,nc,cover.add(fresh));
  }
 }
}
int main(int argc,char**argv){
 if(argc!=2)return 2;cycle=atoi(argv[1]);
 corridors(3);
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
   y=p;rotate(y.begin(),y.begin()+1,y.end());T[u][8]=ids[code(y)];
   for(int j=0;j<NS;j++){const auto &q=st[j];int c=0;for(int k=0;k<6;k++)c=7*c+p[q[k]];change[u][j]=ids[c];}
 }
 words={"55555","4","45555","55554","45554"};
 for(const string &steps:words){
  int u=0,d=0;
  Shape v{0,0,0,{0}};
  for(int j=0;j<(int)steps.size();j++){
   d+=5-(steps[j]-'0');
   for(int k=0;k<steps[j]-'0';k++){u=O[u];v.state.push_back(u);}
   if(j+1<(int)steps.size()){u=A[u];v.state.push_back(u);}
  }
  v.d=d;v.end=u;w[z.size()]=v.state.size()+steps.size()-2;z.push_back(move(v));
 }
 cache.resize(NS*z.size());
 for(int i=0;i<5;i++)for(int j=0;j<5;j++){
  int ends=(words[i].back()=='4')+(words[j].front()=='4');
  if(ends==2)continue;
  const auto &g=group(0,i);
  for(int k=ends?8:0;k<(ends?9:8);k++){
   Mask next=group(T[g.tail][k],j).mask;
   if(k==8)next.clear(cls[g.tail]);
   if(!g.mask.overlap(next))reachable[i][j]|=1<<k;
  }
 }
 for(int i=0;i<5;i++)if(cycle||words[i].front()=='5'){capU=i;dfs(0,i,z[i].d,w[i],group(0,i).mask);}
 cerr<<"prefixes "<<calls<<" bridges "<<tries<<" profiles "<<seen.size()<<endl;
 for(const string &s:seen)cout<<s<<'\n';
}
