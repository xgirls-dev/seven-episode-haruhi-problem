#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <filesystem>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <tuple>
#include <cstdlib>
#include <vector>
using namespace std;
constexpr int INF=16000;
using V=array<int,7>;
struct Block{int n;array<int,7> start{},end{};int dim()const{return n==7?7:1;}};
int enc(const string&s){int n=0;for(char a:s)n=8*n+int(a-'0');return n;}
string canonical(const string&w){
 auto f=[](const string&s){array<char,8> d{};for(int i=0;i<7;i++){int j=s[i]-'0';assert(j>=1&&j<=7&&!d[j]);d[j]='1'+i;}
  string q=s;for(char&c:q)c=d[c-'0'];return q;};
 return min(f(w),f(string(w.rbegin(),w.rend())));
}
struct Line{array<int,6> cls,start,end;};
int main(int argc,char**argv){
 if(argc<7)return 2;
 const int maxKeep=stoi(argv[1]),width=stoi(argv[2]),cap=stoi(argv[3]);
 const string mode=argv[4];const bool fragmented=mode=="fragment";
 assert(width>=2&&width<=6&&(mode=="fragment"||mode=="complete"));
 assert(maxKeep>=0&&cap>=5900&&cap<=5910);
 const bool tight=getenv("HARUHI_FLEX_TIGHT_ONLY");
 filesystem::create_directories(argv[5]);
 vector<string> p;vector<int> ids(1<<21,-1);
 string z="1234567";do{ids[enc(z)]=p.size();p.push_back(z);}while(next_permutation(z.begin(),z.end()));
 constexpr int N=5040;
 assert(p.size()==N);
 vector<array<int,7>> pref(N),suf(N);vector<int> rot(N),cls(N),tau(N),inv(N);
 for(int a=0;a<N;a++){
  for(int k=1;k<=6;k++){pref[a][k]=enc(p[a].substr(0,k));suf[a][k]=enc(p[a].substr(7-k));}
  rot[a]=ids[enc(p[a].substr(1)+p[a][0])];
  inv[a]=ids[enc(p[a].substr(6)+p[a].substr(0,6))];
  tau[a]=ids[enc(p[a].substr(1,5)+p[a][0]+p[a][6])];
  size_t i=p[a].find('1');cls[a]=ids[enc(p[a].substr(i)+p[a].substr(0,i))];
 }
 vector<uint8_t> seam(size_t(N)*N);
 for(int a=0;a<N;a++)for(int b=0;b<N;b++){
  int k=6;for(;k>0;k--)if(suf[a][k]==pref[b][k])break;
  seam[size_t(a)*N+b]=7-k;
 }
 const auto edge=[&](int a,int b){return int(seam[size_t(a)*N+b]);};
 vector<Line> lines;
 for(char a='1';a<='7';a++){
  string rest;for(char c='1';c<='7';c++)if(c!=a)rest+=c;
  do{
   Line l;int u=ids[enc(rest+a)];
   for(int j=0;j<6;j++){l.start[j]=u;l.cls[j]=cls[u];u=tau[u];}
   for(int j=0;j<6;j++)l.end[j]=inv[l.start[(j+5)%6]];
   for(int j=0;j<6;j++)assert(edge(inv[l.start[j]],l.start[(j+1)%6])==2);
   auto test=l.cls;sort(test.begin(),test.end());assert(adjacent_find(test.begin(),test.end())==test.end());
   lines.push_back(l);
  }while(next_permutation(rest.begin()+1,rest.end()));
 }
 assert(lines.size()==840);
 auto block=[&](int s,int n,bool free){
  Block b{n};int u=s;
  for(int i=0;i<(free?b.dim():1);i++){b.start[i]=u;int v=u;for(int j=1;j<n;j++)v=rot[v];b.end[i]=v;u=rot[u];}
  if(!free&&n==7)for(int i=1;i<7;i++){b.start[i]=b.start[0];b.end[i]=b.end[0];}
  return b;
 };

 // Complete minimum internal cost between every endpoint combination
 // for every order and phase of k distinct circular classes in one
 // consecutive insertion segment. Alphabet bijections carry the
 // representative tau phases componentwise to any other segment.
 struct Route{int cost,a,b;vector<int> order;};
 const int T=7*width,S=1<<width,ALL=S-1;
 auto phaseIDs=[&](const Line& l,int off){
  vector<int> a(T);
  for(int x=0;x<width;x++){
   int u=l.start[(off+x)%6];for(int y=0;y<7;y++){a[7*x+y]=u;u=rot[u];}
  }
  return a;
 };
 const auto r=phaseIDs(lines[0],0);
 vector<Route> routes;
 for(int A=0;A<T;A++){
  vector<int> dp(S*T,INF),par(S*T,-1);
  dp[(1<<(A/7))*T+A]=0;
  for(int m=1;m<S;m++)for(int u=0;u<T;u++)if(dp[m*T+u]<INF){
   for(int v=0;v<T;v++)if(!(m>>(v/7)&1)){
    const int M=m|(1<<(v/7));const int d=dp[m*T+u]+edge(inv[r[u]],r[v]);
    if(d<dp[M*T+v]){dp[M*T+v]=d;par[M*T+v]=u;}
   }
  }
  for(int B=0;B<T;B++){
   const int c=dp[ALL*T+B];
   if(c==INF||(tight&&c>2*(width-1)))continue;
   vector<int> path;
   for(int m=ALL,u=B;u>=0;){
    path.push_back(u);const int prev=par[m*T+u];m^=1<<(u/7);u=prev;
   }
   reverse(path.begin(),path.end());
   assert(int(path.size())==width&&path.front()==A&&path.back()==B);
   routes.push_back({c,A,B,std::move(path)});
  }
 }
 if(getenv("HARUHI_FLEX_VERIFY_ROUTES")){
  vector<int> brute(T*T,INF),edgePhase(T*T);
  for(int a=0;a<T;a++)for(int b=0;b<T;b++)edgePhase[a*T+b]=edge(inv[r[a]],r[b]);
  vector<int> order(width);iota(order.begin(),order.end(),0);
  uint64_t enumerated=0;
  do{
   auto walk=[&](auto&& self,int k,int first,int last,int cost)->void{
    if(k==width){brute[first*T+last]=min(brute[first*T+last],cost);++enumerated;return;}
    for(int f=0;f<7;f++){
     const int id=7*order[k]+f;
     self(self,k+1,k?first:id,id,cost+(k?edgePhase[last*T+id]:0));
    }
   };
   walk(walk,0,-1,-1,0);
  }while(next_permutation(order.begin(),order.end()));
  if(tight)for(auto& v:brute)if(v>2*(width-1))v=INF;
  vector<int> subset(T*T,INF);for(const auto& route:routes)subset[route.a*T+route.b]=route.cost;
  if(brute!=subset)throw runtime_error("endpoint route control disagrees");
  cout<<"ROUTE_CONTROL "<<width<<" "<<enumerated<<endl;
 }
 sort(routes.begin(),routes.end(),[](auto&a,auto&b){return tie(a.cost,a.a,a.b)<tie(b.cost,b.a,b.b);});
 assert(!routes.empty()&&routes[0].cost==2*(width-1));
 cout<<"ROUTES "<<width<<" "<<mode<<" "<<tight<<" "<<routes.size()<<endl;
 set<string> known,novel;
 vector<string> words;
 for(int a=6;a<argc;a++){
  ifstream f(argv[a]);string w,t;while(f>>t)w+=t;assert(w.size()>=5046&&w.size()<=5910);
  assert(all_of(w.begin(),w.end(),[](char c){return c>='1'&&c<='7';}));
  known.insert(canonical(w));words.push_back(std::move(w));
 }
 int best=5911;
 for(size_t index=0;index<words.size();index++){
  const string& w=words[index];
  array<uint8_t,N> seen{};vector<vector<int>> raw;
  for(int i=0;i+7<=int(w.size());i++){
   int id=ids[enc(w.substr(i,7))];if(id<0||seen[id])continue;
   seen[id]=1;if(raw.empty()||rot[raw.back().back()]!=id)raw.push_back({});raw.back().push_back(id);
  }
  assert(accumulate(seen.begin(),seen.end(),0)==N);
  vector<Block> orig;vector<vector<int>> at(N);
  for(const auto& v:raw){
   assert(!v.empty()&&v.size()<=7);
   at[cls[v[0]]].push_back(orig.size());
   orig.push_back(block(v[0],v.size(),true));
  }
  const int n=orig.size(),inside=5047-n;
  vector<V> front(n),tail(n);
  auto ctx=[&](const vector<Block>& q){
   assert(q.size()<=size_t(n));for(auto&v:front)v.fill(INF);for(auto&v:tail)v.fill(INF);
   for(int x=0;x<q[0].dim();x++)front[0][x]=0;
   for(int i=1;i<int(q.size());i++)for(int x=0;x<q[i-1].dim();x++)
    for(int y=0;y<q[i].dim();y++)front[i][y]=min(front[i][y],front[i-1][x]+edge(q[i-1].end[x],q[i].start[y]));
   for(int x=0;x<q.back().dim();x++)tail[q.size()-1][x]=0;
   for(int i=int(q.size())-2;i>=0;i--)for(int x=0;x<q[i].dim();x++)for(int y=0;y<q[i+1].dim();y++)
    tail[i][x]=min(tail[i][x],edge(q[i].end[x],q[i+1].start[y])+tail[i+1][y]);
   return *min_element(front[q.size()-1].begin(),front[q.size()-1].end());
  };
  const int base=inside+ctx(orig);assert(base<=int(w.size()));
  auto materialize=[&](const vector<Block>& q,int expect){
   const int n=q.size(),inside=5047-n;
   vector<V> dp(n);vector<array<int,7>> back(n);for(auto& x:dp)x.fill(INF);
   for(int x=0;x<q[0].dim();x++)dp[0][x]=0;
   for(int i=1;i<n;i++)for(int x=0;x<q[i-1].dim();x++)for(int y=0;y<q[i].dim();y++){
    int u=dp[i-1][x]+edge(q[i-1].end[x],q[i].start[y]);
    if(u<dp[i][y]){dp[i][y]=u;back[i][y]=x;}
   }
   int ph=min_element(dp.back().begin(),dp.back().end())-dp.back().begin();
   assert(dp.back()[ph]+inside==expect);
   vector<int> which(n);for(int i=n-1;i>=0;i--){which[i]=ph;if(i)ph=back[i][ph];}
   string out;int last=-1;
   for(int i=0;i<n;i++){
    int u=q[i].start[which[i]];
    for(int j=0;j<q[i].n;j++){out+=p[u].substr(last<0?0:7-edge(last,u));last=u;u=rot[u];}
   }
   assert(int(out.size())==expect);array<bool,N> hit{};
   for(int i=0;i+7<=expect;i++){int id=ids[enc(out.substr(i,7))];if(id>=0)hit[id]=true;}
   assert(all_of(hit.begin(),hit.end(),[](bool x){return x;}));
   return out;
  };

  uint64_t placements=0,priced=0,examined=0,ties=0,strict=0,affordable=0;
  int accepted=0,lo=INF;
  vector<Block> q;q.reserve(n);
  for(size_t ll=0;ll<lines.size();ll++){
   const auto& l=lines[ll];
   for(int off=0;off<(width==6?1:6);off++){
    vector<int> cut;
    for(int j=0;j<width;j++){
     const auto& z=at[l.cls[(off+j)%6]];assert(!z.empty());cut.insert(cut.end(),z.begin(),z.end());
    }
    const int removed=cut.size();
    if(fragmented!=(removed>width))continue;
    sort(cut.begin(),cut.end());assert(adjacent_find(cut.begin(),cut.end())==cut.end());
    // Match the tight complete-partial scout, which omitted moves of
    // already consecutive blocks. Full-width covers those as a control.
    if(!fragmented&&width<6&&cut.back()-cut.front()==width-1)continue;
    ++accepted;q.clear();
    for(int j=0,k=0;j<n;j++){if(k<removed&&j==cut[k])++k;else q.push_back(orig[j]);}
    const int m=n-removed,inside2=5047-(m+width),target=cap-inside2;
    assert(int(q.size())==m);ctx(q);
    const auto a=phaseIDs(l,off);
    for(int pos=0;pos<=m;pos++){
     ++placements;
     int bound=routes[0].cost;
     if(pos)bound+=2+*min_element(front[pos-1].begin(),front[pos-1].end());
     if(pos<m)bound+=2+*min_element(tail[pos].begin(),tail[pos].end());
     if(bound>target)continue;
     ++priced;
     vector<int> L(T,0),R(T,0);
     for(int u=0;u<T;u++){
      if(pos){int cost=INF;const auto& b=q[pos-1];for(int j=0;j<b.dim();j++)
       cost=min(cost,front[pos-1][j]+edge(b.end[j],a[u]));L[u]=cost;}
      if(pos<m){int cost=INF;const auto& b=q[pos];for(int j=0;j<b.dim();j++)
       cost=min(cost,edge(inv[a[u]],b.start[j])+tail[pos][j]);R[u]=cost;}
     }
     const int budget=target-*min_element(L.begin(),L.end())-*min_element(R.begin(),R.end());
     for(const auto& route:routes){
      if(route.cost>budget)break;
      ++examined;
      const int cost=inside2+route.cost+L[route.a]+R[route.b];if(cost>cap)continue;
      ++affordable;lo=min(lo,cost);ties+=cost==base;strict+=cost<base;
      if(cost<best||(cost<=5905&&int(novel.size())<maxKeep)){
       vector<Block> build(q.begin(),q.begin()+pos);
       int prior=-1,ds=0;
       for(int u:route.order){if(prior>=0)ds+=edge(inv[a[prior]],a[u]);prior=u;build.push_back(block(a[u],7,false));}
       assert(ds==route.cost);
       build.insert(build.end(),q.begin()+pos,q.end());
       const string result=materialize(build,cost),key=canonical(result);
       if(cost<best){best=cost;ofstream out(string(argv[5])+"/best.txt");out<<result<<"\n";
        cout<<"BEST "<<best<<" "<<argv[index+6]<<" line "<<ll<<" segment "<<off<<" pos "<<pos<<" internal "<<route.cost<<endl;}
       if(cost<=5905&&!known.contains(key)&&novel.insert(key).second){
        ofstream out(string(argv[5])+"/novel-"+to_string(novel.size())+".txt");out<<key<<"\n";
        cout<<"NOVEL "<<novel.size()<<" "<<cost<<" "<<argv[index+6]<<" "<<ll<<" "<<off<<" "<<pos<<" "<<route.cost<<endl;
       }
      }
     }
    }
   }
  }
  cout<<"SCAN "<<width<<" "<<mode<<" "<<argv[index+6]<<" "<<n<<" "<<base<<" "<<accepted<<" "<<placements
      <<" "<<priced<<" "<<examined<<" "<<affordable<<" "<<(lo==INF?-1:lo)<<" "<<ties<<" "<<strict<<endl;
 }
}
