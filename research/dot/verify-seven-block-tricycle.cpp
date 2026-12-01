#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <initializer_list>
#include <numeric>
#include <set>
#include <string>
#include <vector>
using namespace std;
constexpr int INF=16000;
using V=array<uint16_t,7>;
struct Block{int n;array<uint16_t,7> start{},end{};int dim()const{return n==7?7:1;}};
int enc(const string&s){int n=0;for(char a:s)n=8*n+int(a-'0');return n;}
int main(int argc,char**argv){
 if(argc<4)return 2;
 const string job=argv[1];assert(job=="tricycle");
 vector<string> p;vector<int> ids(1<<21,-1);
 string z="1234567";do{ids[enc(z)]=p.size();p.push_back(z);}while(next_permutation(z.begin(),z.end()));
 const int N=p.size();assert(N==5040);
 vector<array<int,7>> pref(N),suf(N);vector<int> rot(N);
 for(int a=0;a<N;a++){
  for(int k=1;k<=6;k++){pref[a][k]=enc(p[a].substr(0,k));suf[a][k]=enc(p[a].substr(7-k));}
  rot[a]=ids[enc(p[a].substr(1)+p[a][0])];
 }
 vector<uint8_t> seam(size_t(N)*N);
 for(int a=0;a<N;a++)for(int b=0;b<N;b++){
  int k=6;for(;k>0;k--)if(suf[a][k]==pref[b][k])break;
  seam[size_t(a)*N+b]=7-k;
 }
 const auto edge=[&](const Block&a,int i,const Block&b,int j){return int(seam[size_t(a.end[i])*N+b.start[j]]);};
 int best=5906;
 for(int arg=3;arg<argc;arg++){
  ifstream f(argv[arg]);string w,t;while(f>>t)w+=t;assert(w.size()==5905||w.size()==5906);
  array<uint8_t,5040> seen{};vector<vector<int>> raw;
  for(int i=0;i+7<=int(w.size());i++){
   int id=ids[enc(w.substr(i,7))];if(id<0||seen[id])continue;seen[id]=1;
   if(raw.empty()||rot[raw.back().back()]!=id)raw.push_back({});
   raw.back().push_back(id);
  }
  assert(accumulate(seen.begin(),seen.end(),0)==5040);
  vector<Block>b;for(const auto&r:raw){
   assert(!r.empty()&&r.size()<=7);
   Block a{int(r.size())};
   int j=r[0];for(int q=0;q<a.dim();q++){a.start[q]=j;int u=j;for(int k=1;k<a.n;k++)u=rot[u];a.end[q]=u;j=rot[j];}
   b.push_back(a);
  }
  const int n=b.size(),inside=5047-n;
  vector<V> before(n),after(n);
  for(auto&v:before)v.fill(INF);for(auto&v:after)v.fill(INF);
  for(int i=0;i<b[0].dim();i++)before[0][i]=0;
  for(int i=1;i<n;i++)for(int y=0;y<b[i].dim();y++)for(int x=0;x<b[i-1].dim();x++)
   before[i][y]=min<int>(before[i][y],before[i-1][x]+edge(b[i-1],x,b[i],y));
  for(int i=0;i<b[n-1].dim();i++)after[n-1][i]=0;
  for(int i=n-2;i>=0;i--)for(int x=0;x<b[i].dim();x++)for(int y=0;y<b[i+1].dim();y++)
   after[i][x]=min<int>(after[i][x],edge(b[i],x,b[i+1],y)+after[i+1][y]);
  const int base=inside+*min_element(before.back().begin(),before.back().end());
  assert(base<=int(w.size()));
  auto save=[&](const vector<int>& order,int target){
   vector<V>d(n);vector<array<int,7>> pr(n);
   for(auto& v:d)v.fill(INF);
   for(int x=0;x<b[order[0]].dim();x++)d[0][x]=0;
   for(int i=1;i<n;i++)for(int y=0;y<b[order[i]].dim();y++)for(int x=0;x<b[order[i-1]].dim();x++){
    int z=d[i-1][x]+edge(b[order[i-1]],x,b[order[i]],y);
    if(z<d[i][y]){d[i][y]=z;pr[i][y]=x;}
   }
   int phase=min_element(d.back().begin(),d.back().end())-d.back().begin();
   assert(inside+d.back()[phase]==target);
   vector<int> phases(n);for(int i=n-1;i>=0;i--){phases[i]=phase;if(i)phase=pr[i][phase];}
   string w;int last=-1;
   for(int i=0;i<n;i++){
    const auto&a=b[order[i]];int q=a.start[phases[i]];
    for(int k=0;k<a.n;k++){
     w+=p[q].substr(last<0?0:7-seam[size_t(last)*N+q]);last=q;q=rot[q];
    }
   }
   assert(int(w.size())==target);
   set<int> check;for(int i=0;i+7<=target;i++){int k=ids[enc(w.substr(i,7))];if(k>=0)check.insert(k);}
   assert(check.size()==5040);
   ofstream out(argv[2]);out<<w<<"\n";
  };
  vector<int> fixed(n);iota(fixed.begin(),fixed.end(),0);
  if(base<best){best=base;save(fixed,best);cout<<"FOUND "<<best<<" "<<argv[arg]<<" fixed"<<endl;}
  using M=array<uint16_t,49>;
  vector<M> transfer(size_t(n)*n);
  assert(n<1000);
  for(int a=0;a<n;a++){
   auto& z=transfer[a*n+a];z.fill(INF);
   for(int t=0;t<b[a].dim();t++)z[7*t+t]=0;
   for(int c=a+1;c<n;c++){
    auto& z=transfer[a*n+c];const auto& p=transfer[a*n+c-1];z.fill(INF);
    for(int i=0;i<b[a].dim();i++)for(int j=0;j<b[c-1].dim();j++){
     int x=p[i*7+j];if(x>=INF)continue;
     for(int k=0;k<b[c].dim();k++)z[i*7+k]=min<int>(z[i*7+k],x+edge(b[c-1],j,b[c],k));
    }
   }
  }
  using S=pair<int,int>;
  auto score=[&](initializer_list<S> segments){
   V v;v.fill(INF);int last=-1;
   for(auto [l,r]:segments){
    if(l>r)continue;
    if(last<0){for(int q=0;q<b[l].dim();q++)v[q]=0;}
    else{
     V next;next.fill(INF);
     for(int i=0;i<b[last].dim();i++)for(int j=0;j<b[l].dim();j++)
      next[j]=min<int>(next[j],v[i]+edge(b[last],i,b[l],j));
     v=next;
    }
    if(l<r){
     V next;next.fill(INF);const auto& trans=transfer[l*n+r];
     for(int i=0;i<b[l].dim();i++)for(int j=0;j<b[r].dim();j++)
      next[j]=min<int>(next[j],v[i]+trans[i*7+j]);
     v=next;
    }
    last=r;
   }
   return inside+*min_element(v.begin(),v.end());
  };
  vector<uint16_t> minTransfer(size_t(n)*n),minEdge(size_t(n)*n);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){
   int x=INF;for(int a=0;a<b[i].dim();a++)for(int c=0;c<b[j].dim();c++)x=min(x,edge(b[i],a,b[j],c));
   minEdge[i*n+j]=x;
   if(i<=j)minTransfer[i*n+j]=*min_element(transfer[i*n+j].begin(),transfer[i*n+j].end());
  }
  auto lower=[&](initializer_list<S> segments){
   int sum=inside,last=-1;
   for(auto [l,r]:segments){
    if(l>r)continue;
    if(last>=0)sum+=minEdge[last*n+l];
    sum+=minTransfer[l*n+r];last=r;
   }
   return sum;
  };
  int first=0,last=n;
  if(const auto x=getenv("HARUHI_TRICYCLE_FIRST"))first=stoi(x);
  if(const auto x=getenv("HARUHI_TRICYCLE_LAST"))last=stoi(x);
  assert(0<=first&&first<=last&&last<=n);
  uint64_t cycles=0,approved=0;
  int minBound=INF,exactBest=INF;
  auto test=[&](initializer_list<S> slots,int i,int j,int k,int side){
   ++cycles;const int v=lower(slots);minBound=min(minBound,v);
   if(v>=best)return;
   ++approved;const int cost=score(slots);assert(v<=cost);exactBest=min(exactBest,cost);
   if(cost<best){
    vector<int> order;for(auto [l,r]:slots)for(int p=l;p<=r;p++)order.push_back(p);
    assert(int(order.size())==n);
    vector<int> census(n);for(int p:order)census[p]++;
    assert(all_of(census.begin(),census.end(),[](int x){return x==1;}));
    best=cost;save(order,best);
    cout<<"FOUND "<<best<<" "<<argv[arg]<<" tricycle "<<i<<" "<<j<<" "<<k<<" "<<side<<endl;
   }
  };
  for(int i=first;i<last;i++){
   for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){
    test({{0,i-1},{j,j},{i+1,j-1},{k,k},{j+1,k-1},{i,i},{k+1,n-1}},i,j,k,0);
    test({{0,i-1},{k,k},{i+1,j-1},{i,i},{j+1,k-1},{j,j},{k+1,n-1}},i,j,k,1);
   }
   if((i-first+1)%25==0)cout<<"progress "<<i+1<<" "<<cycles<<" "<<approved<<endl;
  }
  cout<<"CYCLE "<<argv[arg]<<" "<<n<<" "<<base<<" "<<first<<" "<<last<<" "<<cycles<<" "<<approved<<" "<<minBound<<" "<<exactBest<<" "<<best<<endl;
 }
}
