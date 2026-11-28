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
vector<int> eligible[21][6];
vector<vector<uint8_t>> links;
struct G{Mask mask;array<int16_t,8> dest;};
vector<G> cache;
vector<uint8_t> ready;
int O[NS],A[NS],T[NS][8];
long long calls=0,tries=0,raw[17]{};
int code(const array<uint8_t,7>&a){int c=0;for(int i=0;i<6;i++)c=7*c+a[i];return c;}
int skip[8][3]={{1,2,0},{1,2,6},{2,0,1},{2,0,6},{2,1,0},{2,1,6},{2,6,0},{2,6,1}};
G& group(int s,int i){int id=s*z.size()+i;auto &g=cache[id];if(ready[id])return g;ready[id]=1;
 const auto &h=z[i];for(int x:h.state)g.mask.set(cls[change[s][x]]);const int y=change[s][h.end];
 for(int k=0;k<8;k++)g.dest[k]=T[y][k];return g;}
unordered_set<string> seen;
void dfs(int s,int i,int u,int l,int d,const Mask&m){
 if(((20-u)&1)&&5-l<2)return;
 calls++;
 const auto &g=group(s,i);const Mask cover=m.add(g.mask);
 if(u==20&&100-6*d-7*(5-l)>=0){raw[d]++;seen.insert(to_string(5-l)+":"+to_string(d)+":"+cover.hex());}
 if(d==16)return;
 for(int j:eligible[20-u][5-l]){
  int a=u+z[j].d,b=l+z[j].l;if(((20-a)&1)&&5-b<2)continue;
  int kMask=links[i][j];while(kMask){
   int k=__builtin_ctz(kMask);kMask&=kMask-1;
   ++tries;const auto t=g.dest[k];if(cover.overlap(group(t,j).mask))continue;
   dfs(t,j,a,b,d+1,cover);
  }
 }
}
int main(int argc,char**argv){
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
 cache.resize(NS*z.size());ready.resize(NS*z.size());links.assign(z.size(),vector<uint8_t>(z.size()));for(int d=0;d<=20;d++)for(int l=0;l<=5;l++)for(int j=0;j<(int)z.size();j++)if(z[j].d<=d&&z[j].l<=l)eligible[d][l].push_back(j);
 for(int i=0;i<(int)z.size();i++)for(int j=0;j<(int)z.size();j++){
  if(z[i].d+z[j].d>20||z[i].l+z[j].l>5)continue;
  auto& g=group(0,i);
  for(int k=0;k<8;k++)if(!g.mask.overlap(group(g.dest[k],j).mask))links[i][j]|=1<<k;
 }
 for(int i=0;i<(int)z.size();i++)dfs(0,i,z[i].d,z[i].l,0,Mask{});
 cerr<<"calls "<<calls<<" tries "<<tries<<" unique "<<seen.size()<<endl;for(auto &x:seen)cout<<x<<'\n';
}
