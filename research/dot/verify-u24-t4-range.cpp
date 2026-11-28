// Depth-interval, exactly-one-T4 replay, derived from verify-u23-ticket.cpp.
#include <bits/stdc++.h>
#include <sys/wait.h>
#include <unistd.h>
using namespace std;
const int NS=5040, NZ=12;
struct Mask {
  uint64_t v[NZ]{};
  void set(int x){v[x>>6]|=1ULL<<(x&63);}
  bool overlap(const Mask&b)const{for(int i=0;i<NZ;i++)if(v[i]&b.v[i])return true;return false;}
  Mask add(const Mask&b)const{Mask c;for(int i=0;i<NZ;i++)c.v[i]=v[i]|b.v[i];return c;}
  string hex()const{ostringstream s;s<<std::hex;for(int i=NZ-1;i>=0;i--){if(i==NZ-1)s<<v[i];else s<<setfill('0')<<setw(16)<<v[i];}return s.str();}
};
int ids[117649],cls[NS];
array<uint8_t,7> st[NS];
uint16_t change[NS][NS];
int shard=0,jobs=1,cut=3;
long long tickets=0;
struct Shape{int d,l,end;vector<int> state;};
vector<Shape> z; vector<string> spells; int hops[32], chains[32];
vector<int> eligible[16][32][12];
uint16_t attainable[32][12], depthBits[16];
using BridgeBits=uint64_t;
vector<vector<BridgeBits>> links;
struct G{Mask mask;uint16_t tail=0;};
vector<G> cache;
int O[NS],A[NS],T[NS][52];
long long calls=0,tries=0;
int code(const array<uint8_t,7>&a){int c=0;for(int i=0;i<6;i++)c=7*c+a[i];return c;}
vector<array<uint8_t,7>> normTargets;
constexpr int U=24;
int L,K;
int depthMin,depthLimit;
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
const G& group(int s,int i){return cache[i*NS+s];}
void buildGroups(){
 cache.resize(z.size()*NS);
 for(int i=0;i<(int)z.size();i++)for(int s=0;s<NS;s++){
   auto &g=cache[i*NS+s];
   for(int x:z[i].state)g.mask.set(cls[change[s][x]]);
   g.tail=change[s][z[i].end];
 }
}
unordered_set<string> seen;
void dfs(int s,int i,int u,int l,int d,const Mask&m,int flag){
 const int remaining=depthLimit-d;
 const unsigned counts=attainable[U-u][L-l]&depthBits[d];
 if(!(counts&(flag?65535u:65534u)))return;
 if(d==cut && tickets++%jobs!=shard)return;
 chains[d]=i; calls++;
 if(calls%100000000==0)cerr<<"progress "<<shard<<" "<<calls<<" "<<tries<<"\n";
 const auto &g=group(s,i);const Mask cover=m.add(g.mask);const int tail=g.tail;
 if((counts&1)&&flag){
  string row=to_string(K)+":"+cover.hex()+":-1,"+spells[chains[0]];
  for(int j=1;j<=d;j++)row+=";"+to_string(hops[j])+","+spells[chains[j]];
  seen.insert(row);
 }
 for(int j:eligible[d][U-u][L-l]){
  int a=u+z[j].d,b=l+z[j].l;
  uint64_t kMask=links[i][j];if(flag)kMask&=255;else if(remaining==1)kMask&=~uint64_t(255);while(kMask){
   int k=__builtin_ctzll(kMask);kMask&=kMask-1;
   ++tries;hops[d+1]=k; const auto t=T[tail][k];const auto &ng=group(t,j);
   if(!cover.overlap(ng.mask))dfs(t,j,a,b,d+1,cover,flag||k>=8);
  }
 }
}
int main(int argc,char**argv){
 if(argc!=7)return 2;
 depthMin=atoi(argv[2]);depthLimit=atoi(argv[3]);jobs=atoi(argv[4]);string pre=argv[5];K=atoi(argv[6]);
 if(K<0||K>4)return 2;L=4-K;
 if(jobs<1||jobs>12||depthMin<1||depthMin>depthLimit||depthLimit>(90-7*K)/6)return 2;
 cut=min(3,depthLimit);
 corridors(3);corridors(4);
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
   for(int j=0;j<NS;j++){const auto &q=st[j];int c=0;for(int k=0;k<6;k++)c=7*c+p[q[k]];change[u][j]=ids[c];}
 }
 ifstream in(argv[1]);int d,l;string steps;
 while(in>>d>>l>>steps){spells.push_back(steps); Shape v{d,l,0,{0}};int u=0;for(int j=0;j<(int)steps.size();j++){for(int k=0;k<steps[j]-'0';k++){u=O[u];v.state.push_back(u);}if(j+1<(int)steps.size()){u=A[u];v.state.push_back(u);}}v.end=u;z.push_back(move(v));}
 buildGroups();links.assign(z.size(),vector<BridgeBits>(z.size()));
 attainable[0][0]=1;
 // Bit n indicates arithmetic attainability with exactly n more chains.
 for(int n=1;n<=depthLimit;n++)for(int d=0;d<=U;d++)for(int l=0;l<=L;l++)for(const auto &h:z)
   if(h.d<=d&&h.l<=l&&(attainable[d-h.d][l-h.l]&(1u<<(n-1)))){
     attainable[d][l]|=1u<<n;break;
   }
 // Translate the requested terminal depths to remaining chain counts.
 for(int a=0;a<=depthLimit;a++){
   for(int d=max(a,depthMin);d<=depthLimit;d++)depthBits[a]|=1u<<(d-a);
   const unsigned nextBits=depthBits[a]>>1;
   for(int d=0;d<=U;d++)for(int l=0;l<=L;l++)for(int j=0;j<(int)z.size();j++)
     if(z[j].d<=d&&z[j].l<=l&&(attainable[d-z[j].d][l-z[j].l]&nextBits))
       eligible[a][d][l].push_back(j);
 }
 for(int i=0;i<(int)z.size();i++)for(int j=0;j<(int)z.size();j++){
  if(z[i].d+z[j].d>U||z[i].l+z[j].l>L)continue;
  const auto g=group(0,i);const int tail=g.tail;
  for(int k=0;k<52;k++)if(const auto &ng=group(T[tail][k],j); !g.mask.overlap(ng.mask))links[i][j]|=1ULL<<k;
 }

 vector<int> order(z.size());iota(order.begin(),order.end(),0);
 stable_sort(order.begin(),order.end(),[](int a,int b){return z[a].d+3*z[a].l<z[b].d+3*z[b].l;});
 vector<pid_t> children;
 for(int k=0;k<jobs;k++){
  pid_t child=fork();if(child<0)abort();
  if(child==0){
   shard=k;
   // Every prefix at the split depth has the same ticket in every worker.
   for(int i:order)if(z[i].l<=L)dfs(0,i,z[i].d,z[i].l,0,Mask{},false);
   ofstream out(pre+"."+to_string(k));for(const auto &line:seen)out<<line<<'\n';out.close();
   if(!out)_exit(3);
   cerr<<"shard "<<k<<" calls "<<calls<<" tries "<<tries<<" profiles "<<seen.size()<<endl;
   _exit(0);
  }
  children.push_back(child);
 }
 for(pid_t child:children){int status;if(waitpid(child,&status,0)!=child||!WIFEXITED(status)||WEXITSTATUS(status))return 5;}
}


