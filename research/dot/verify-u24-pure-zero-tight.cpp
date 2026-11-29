#include <bits/stdc++.h>
#include <sys/wait.h>
#include <unistd.h>
using namespace std;
const int NS=5040, NZ=12;
struct Mask {
  uint64_t v[NZ]{};
  int common(const Mask&b)const{int n=0;for(int i=0;i<NZ&&n<2;i++)n+=__builtin_popcountll(v[i]&b.v[i]);return n;}
  void set(int x){v[x>>6]|=1ULL<<(x&63);}
  bool overlap(const Mask&b)const{for(int i=0;i<NZ;i++)if(v[i]&b.v[i])return true;return false;}
  Mask add(const Mask&b)const{Mask c;for(int i=0;i<NZ;i++)c.v[i]=v[i]|b.v[i];return c;}
  string hex()const{ostringstream s;s<<std::hex;for(int i=NZ-1;i>=0;i--){if(i==NZ-1)s<<v[i];else s<<setfill('0')<<setw(16)<<v[i];}return s.str();}
};
int ids[117649],cls[NS];
array<uint8_t,7> st[NS];
uint16_t change[NS][NS];
int c0,limitK,allowFour,mode,minK=0;
int canonical=0,firstDeficit=0,localRank[100000],offset[32][12][32][12],rowSpan[32][12],binsize[32][12];
int shard=0,jobs=1,cut=3;
long long tickets=0;
struct Shape{int d,l,end;vector<int> state;};
vector<Shape> z;
vector<int> eligible[32][12],exact[32][12];
int minChain[32][12];
using BridgeBits=uint8_t;
vector<vector<BridgeBits>> links;
struct G{Mask mask;uint32_t key=0;uint16_t tail=0;};
vector<G> cache;
#ifndef CACHE_BITS
#define CACHE_BITS 19
#endif
const size_t cacheSize=1u<<CACHE_BITS;
int O[NS],A[NS],T[NS][52];
long long calls=0,tries=0;
int code(const array<uint8_t,7>&a){int c=0;for(int i=0;i<6;i++)c=7*c+a[i];return c;}
vector<array<uint8_t,7>> normTargets;
int U,L,depthLimit;
BridgeBits &link(int i,int j){
 const auto &a=z[i],&b=z[j];
 return links[i][offset[U-a.d][L-a.l][b.d][b.l]+localRank[j]];
}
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
G& group(int s,int i){
 uint32_t id=uint32_t(s*z.size()+i+1);
 auto &g=cache[(id*uint32_t(2654435761u))>>(32-CACHE_BITS)];
 if(g.key==id)return g;
 g.key=id;g.mask=Mask{};
 const auto &h=z[i];for(int x:h.state)g.mask.set(cls[change[s][x]]);
 g.tail=change[s][h.end];return g;
}
unordered_set<string> seen;
void dfs(int s,int i,int u,int l,int d,const Mask&m,int flag){
 if(((U-u)&1)&&L-l<2)return;
 if(d==cut && tickets++%jobs!=shard)return;
 calls++;
 if(calls%100000000==0)cerr<<"progress "<<shard<<" "<<calls<<" "<<tries<<"\n";
 const auto &g=group(s,i);const Mask cover=m.add(g.mask);const int tail=g.tail;
 if(mode==2||mode==3){
  if(mode==2||find(T[tail],T[tail]+8,0)!=T[tail]+8)
    seen.insert(to_string(d+(mode==3))+":"+to_string(u)+":"+to_string(l)+":"+cover.hex());
 }else if((d>=cut||shard==0)&&u==U&&L-l>=minK&&L-l<=limitK&&c0-6*d-7*(L-l)>=0&&(!canonical||!d||z[i].d>=firstDeficit))
  seen.insert(to_string(flag)+":"+to_string(L-l)+":"+to_string(d)+":"+cover.hex());
 if(d+(mode==3)>=depthLimit||(canonical&&U-u<firstDeficit))return;
 const int remaining=depthLimit-d;
 const auto &next=remaining==1?exact[U-u][L-l]:eligible[U-u][L-l];
 for(int j:next){
  int a=u+z[j].d,b=l+z[j].l;if(minChain[U-a][L-b]>=remaining||(((U-a)&1)&&L-b<2))continue;
  if(canonical&&!(U-a>=firstDeficit || (a==U&&b==L&&z[j].d>=firstDeficit)))continue;
  uint64_t kMask=link(i,j);if(allowFour&&flag)kMask&=255;while(kMask){
   int k=__builtin_ctzll(kMask);kMask&=kMask-1;
   ++tries;const auto t=T[tail][k];const auto &ng=group(t,j);
   if(mode==1){const int c=cover.common(ng.mask);if(c+flag<=1)dfs(t,j,a,b,d+1,cover,flag+c);}
   else if(!cover.overlap(ng.mask))dfs(t,j,a,b,d+1,cover,flag||k>=8);
  }
 }
}
int main(int argc,char**argv){
 if(argc!=15)return 2; canonical=atoi(argv[14]);
 cut=atoi(argv[11]);int first=atoi(argv[12]),number=atoi(argv[13]);
 U=atoi(argv[2]);L=atoi(argv[3]);c0=atoi(argv[4]);limitK=atoi(argv[5]);allowFour=atoi(argv[6]);depthLimit=c0/6;mode=atoi(argv[7]);minK=atoi(argv[8]);jobs=atoi(argv[9]);string pre=argv[10];if(jobs<1||jobs>4096||allowFour||cut<1||first<0||number<1||number>12||first+number>jobs)return 2;
 corridors(3);if(allowFour)corridors(4);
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
 while(in>>d>>l>>steps){Shape v{d,l,0,{0}};int u=0;for(int j=0;j<(int)steps.size();j++){for(int k=0;k<steps[j]-'0';k++){u=O[u];v.state.push_back(u);}if(j+1<(int)steps.size()){u=A[u];v.state.push_back(u);}}v.end=u;z.push_back(move(v));}
 if(z.size()>100000||U!=24||L!=9||mode!=0||limitK!=0||minK!=0||canonical<0||canonical>1)return 2;
 for(int j=0;j<(int)z.size();j++){
  if(z[j].d<0||z[j].d>U||z[j].l<0||z[j].l>L)return 2;
  localRank[j]=binsize[z[j].d][z[j].l]++;exact[z[j].d][z[j].l].push_back(j);
 }
 for(int d=0;d<=U;d++)for(int l=0;l<=L;l++)
  for(int a=0;a<=d;a++)for(int b=0;b<=l;b++){
   offset[d][l][a][b]=rowSpan[d][l];rowSpan[d][l]+=binsize[a][b];
  }
 for(int d=0;d<=U;d++)for(int l=0;l<=L;l++){
  minChain[d][l]=(d||l)?1000:0;
  for(int a=0;a<=d;a++)for(int b=0;b<=l;b++)
    if((a||b)&&binsize[a][b])minChain[d][l]=min(minChain[d][l],1+minChain[d-a][l-b]);
 }
 cache.resize(cacheSize);links.resize(z.size());
 for(int i=0;i<(int)z.size();i++)links[i].resize(rowSpan[U-z[i].d][L-z[i].l]);for(int d=0;d<=U;d++)for(int l=0;l<=L;l++)for(int j=0;j<(int)z.size();j++)if(z[j].d<=d&&z[j].l<=l)eligible[d][l].push_back(j);
 for(int i=0;i<(int)z.size();i++)for(int j:eligible[U-z[i].d][L-z[i].l]){
  const auto g=group(0,i);const int tail=g.tail;
  for(int k=0;k<8+44*allowFour;k++)if(const auto &ng=group(T[tail][k],j); mode==1?g.mask.common(ng.mask)<=1:!g.mask.overlap(ng.mask))link(i,j)|=1ULL<<k;
 }

 vector<int> order(z.size());iota(order.begin(),order.end(),0);
 stable_sort(order.begin(),order.end(),[](int a,int b){return z[a].d+3*z[a].l<z[b].d+3*z[b].l;});
 vector<pid_t> children;
 for(int k=first;k<first+number;k++){
  pid_t child=fork();if(child<0)abort();
  if(child==0){
   shard=k;
   // Every prefix at the split depth has the same ticket in every worker.
   for(int i:order){firstDeficit=z[i].d;dfs(0,i,z[i].d,z[i].l,0,Mask{},false);}
   const string final=pre+"."+to_string(k),tmp=final+".tmp";
   ofstream out(tmp);for(const auto &line:seen)out<<line<<'\n';out.close();
   if(!out||rename(tmp.c_str(),final.c_str()))_exit(3);
   cerr<<"shard "<<k<<" calls "<<calls<<" tries "<<tries<<" profiles "<<seen.size()<<endl;
   _exit(0);
  }
  children.push_back(child);
 }
 for(pid_t child:children){int status;if(waitpid(child,&status,0)!=child||!WIFEXITED(status)||WEXITSTATUS(status))return 5;}
}


