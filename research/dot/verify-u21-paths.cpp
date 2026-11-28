#include <bits/stdc++.h>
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
struct Shape{int d,l,end;vector<int> state;};
vector<Shape> z;
vector<int> eligible[32][12];
struct Link{uint16_t j;uint8_t k;};
vector<vector<uint8_t>> links;
struct G{Mask mask;array<int16_t,8> dest;};
vector<unique_ptr<G>> cache;
vector<uint8_t> ready;
int O[NS],A[NS],T[NS][8];
long long calls=0,tries=0,raw[32]{};
int code(const array<uint8_t,7>&a){int c=0;for(int i=0;i<6;i++)c=7*c+a[i];return c;}
int skip[8][3]={{1,2,0},{1,2,6},{2,0,1},{2,0,6},{2,1,0},{2,1,6},{2,6,0},{2,6,1}};
int U,L,depthLimit,gateD,gateU; long long probes=0,prunes=0;
vector<Mask> ringMasks;
int suffix[32];
G& group(int s,int i){int id=s*z.size()+i;auto &v=cache[id];if(v)return *v;v=make_unique<G>();auto &g=*v;
 const auto &h=z[i];for(int x:h.state)g.mask.set(cls[change[s][x]]);const int y=change[s][h.end];
 for(int k=0;k<8;k++)g.dest[k]=T[y][k];return g;}
void suffixDFS(int s,int i,int u,int length,const Mask&m) {
  auto &g=group(s,i);Mask P=m.add(g.mask);suffix[u]=max(suffix[u],length);
  if(length==depthLimit)return;
  for(int j:eligible[U-u][0]){
    int kMask=links[i][j];while(kMask){
      int k=__builtin_ctz(kMask);kMask&=kMask-1;
      int t=g.dest[k];if(!P.overlap(group(t,j).mask))suffixDFS(t,j,u+z[j].d,length+1,P);
    }
  }
}
bool prefixBad(const Mask& P,int u,int d){
  ++probes;
  int rem=U-u, depthMax=min(depthLimit-d,suffix[rem]);
  if(depthMax<0)return true;
  // For a surviving loss-zero suffix there are 30 states per chain plus 11
  // additional states per unit of deficit. Allowing extra depth is safe.
  int cap=30*depthMax+11*rem;
  Mask cover;
  for(auto &c:ringMasks){
    int t=0;for(int i=0;i<NZ&&t<2;i++)t+=__builtin_popcountll(c.v[i]&P.v[i]);
    if(t<2)for(int i=0;i<NZ;i++)cover.v[i]|=c.v[i];
  }
  int forced=0;for(int i=0;i<NZ;i++){
    uint64_t x=~(P.v[i]|cover.v[i]);
    if(i==NZ-1)x&=(1ULL<<16)-1;
    forced+=__builtin_popcountll(x);
  }
  return forced>cap;
}
unordered_set<string> seen;
void dfs(int s,int i,int u,int l,int d,const Mask&m){
 if(((U-u)&1)&&L-l<2)return;
 calls++;
 const auto &g=group(s,i);const Mask cover=m.add(g.mask);
 if(gateD>=0&&l==L&&d>=gateD&&U-u<=gateU&&prefixBad(cover,u,d)){++prunes;return;}
 if(u==U&&120-U-6*d-7*(L-l)>=0){raw[d]++;seen.insert(to_string(L-l)+":"+to_string(d)+":"+cover.hex());}
 if(d==depthLimit)return;
 for(int j:eligible[U-u][L-l]){
  int a=u+z[j].d,b=l+z[j].l;if(((U-a)&1)&&L-b<2)continue;
  int kMask=links[i][j];while(kMask){
   int k=__builtin_ctz(kMask);kMask&=kMask-1;
   ++tries;const auto t=g.dest[k];if(cover.overlap(group(t,j).mask))continue;
   dfs(t,j,a,b,d+1,cover);
  }
 }
}
int main(int argc,char**argv){
 U=atoi(argv[2]);L=atoi(argv[3]);depthLimit=(120-U)/6;
 gateD=argc>4?atoi(argv[4]):-1;gateU=argc>5?atoi(argv[5]):0;
 fill(ids,ids+117649,-1);array<uint8_t,7> a{0,1,2,3,4,5,6};int i=0;
 do{ids[code(a)]=i;st[i++]=a;}while(next_permutation(a.begin(),a.end()));
 map<array<uint8_t,7>,int> cl;
 for(int u=0;u<NS;u++){const auto &p=st[u];auto x=p;rotate(x.begin(),find(x.begin(),x.end(),0),x.end());auto [it,_]=cl.emplace(x,cl.size());cls[u]=it->second;
   auto y=p;rotate(y.begin(),y.begin()+1,y.begin()+6);O[u]=ids[code(y)];
   y={p[2],p[3],p[4],p[5],p[1],p[0],p[6]};A[u]=ids[code(y)];
   for(int k=0;k<8;k++){y={p[3],p[4],p[5],p[skip[k][0]],p[skip[k][1]],p[skip[k][2]],0};T[u][k]=ids[code(y)];}
   for(int j=0;j<NS;j++){const auto &q=st[j];int c=0;for(int k=0;k<6;k++)c=7*c+p[q[k]];change[u][j]=ids[c];}
 }
 ifstream in(argv[1]);int d,l;string steps;
 while(in>>d>>l>>steps){Shape v{d,l,0,{0}};int u=0;for(int j=0;j<(int)steps.size();j++){for(int k=0;k<steps[j]-'0';k++){u=O[u];v.state.push_back(u);}if(j+1<(int)steps.size()){u=A[u];v.state.push_back(u);}}v.end=u;z.push_back(move(v));}
 cache.resize(NS*z.size());ready.resize(NS*z.size());links.assign(z.size(),vector<uint8_t>(z.size()));for(int d=0;d<=U;d++)for(int l=0;l<=L;l++)for(int j=0;j<(int)z.size();j++)if(z[j].d<=d&&z[j].l<=l)eligible[d][l].push_back(j);
 for(int i=0;i<(int)z.size();i++)for(int j=0;j<(int)z.size();j++){
  if(z[i].d+z[j].d>U||z[i].l+z[j].l>L)continue;
  auto& g=group(0,i);
  for(int k=0;k<8;k++)if(!g.mask.overlap(group(g.dest[k],j).mask))links[i][j]|=1<<k;
 }
 if(gateD>=0){
  set<array<uint64_t,NZ>> distinct;
  for(int s=0;s<NS;s++){
   Mask r;int t=s;for(int j=0;j<6;j++){r.set(cls[t]);t=O[t];}
   array<uint64_t,NZ> a;copy(r.v,r.v+NZ,a.begin());
   if(distinct.insert(a).second)ringMasks.push_back(r);
  }
  if(ringMasks.size()!=840)abort();
  fill(suffix,suffix+32,-1);suffix[0]=0;
  for(int i:eligible[U][0])suffixDFS(0,i,z[i].d,1,Mask{});
 }
 for(int i=0;i<(int)z.size();i++)dfs(0,i,z[i].d,z[i].l,0,Mask{});
 cerr<<"probes "<<probes<<" pruned "<<prunes<<endl;
 cerr<<"calls "<<calls<<" tries "<<tries<<" unique "<<seen.size()<<endl;for(auto &x:seen)cout<<x<<'\n';
}
