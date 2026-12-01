#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
constexpr int N=5040,INF=16000;
int enc(const string&s){int n=0;for(char a:s)n=8*n+int(a-'0');return n;}
struct Opt{int start,end,len;};
struct Visit{
 int cls,original,len,kind=0,slot=-1; // 0 fixed/whole, 1 opening, 2 closing
 vector<Opt> opt;
};
struct Trace{int g;uint64_t from;int option;};
int main(int argc,char**argv){
 if(argc<7)return 2;
 int span=stoi(argv[1]),ceiling=stoi(argv[2]);size_t maxStates=stoull(argv[3]);
 uint64_t maxWork=stoull(argv[4]);
 const string out=argv[5];filesystem::create_directories(out);
 assert(span>=0&&ceiling>=5900&&ceiling<=5910&&maxStates>0&&maxWork>0);
 vector<string> p;vector<int> ids(1<<21,-1);
 string z="1234567";do{ids[enc(z)]=p.size();p.push_back(z);}while(next_permutation(z.begin(),z.end()));
 vector<array<int,7>> pref(N),suf(N),ph(N);
 vector<int> rot(N),cls(N),phase(N);
 for(int i=0;i<N;i++){
  for(int k=1;k<=6;k++){pref[i][k]=enc(p[i].substr(0,k));suf[i][k]=enc(p[i].substr(7-k));}
  rot[i]=ids[enc(p[i].substr(1)+p[i][0])];
  int at=p[i].find('1');cls[i]=ids[enc(p[i].substr(at)+p[i].substr(0,at))];
  phase[i]=(7-at)%7;
  ph[cls[i]][phase[i]]=i;
 }
 for(int i=0;i<N;i++)assert(ph[cls[i]][(phase[i]+1)%7]==rot[i]);
 vector<uint8_t> seam(size_t(N)*N);
 for(int a=0;a<N;a++)for(int b=0;b<N;b++){
  int k=6;for(;k>0;k--)if(suf[a][k]==pref[b][k])break;
  seam[size_t(a)*N+b]=7-k;
 }
 auto edge=[&](int a,int b){return int(seam[size_t(a)*N+b]);};
 for(int arg=6;arg<argc;arg++){
  ifstream f(argv[arg]);string w,chunk;while(f>>chunk)w+=chunk;
  assert(w.size()>=5904&&w.size()<=5910);
  array<bool,N> seen{};vector<Visit> b;vector<vector<int>> at(N);
  int prev=-1;
  for(size_t j=0;j+7<=w.size();j++){
   int u=ids[enc(w.substr(j,7))];if(u<0||seen[u])continue;
   seen[u]=true;
   if(prev<0||rot[prev]!=u){at[cls[u]].push_back(b.size());b.push_back({cls[u],phase[u],1});}
   else ++b.back().len;
   prev=u;
  }
  assert(count(seen.begin(),seen.end(),true)==N);
  int n=b.size(),inside=5047-n,budget=ceiling-inside,pending=0,width=0,opened=0;
  vector<int> active;
  vector<uint64_t> low(n);
  for(int i=0;i<n;i++){
   auto& v=b[i];const auto& u=at[v.cls];
   if(u.size()>2)throw runtime_error("more than two fragments in an input class");
   if(u.size()==1){
    assert(v.len==7);
    for(int s=0;s<7;s++)v.opt.push_back({s,(s+6)%7,7});
   }else{
    assert(u.size()==2&&b[u[0]].len+b[u[1]].len==7);
    if(u[1]-u[0]>span){const int s=v.original,k=v.len;v.opt.push_back({s,(s+k-1)%7,k});}
    else if(i==u[0]){
     v.kind=1;v.slot=active.size();active.push_back(v.cls);++opened;
     for(int s=0;s<7;s++)for(int k=1;k<=6;k++)v.opt.push_back({s,(s+k-1)%7,k});
    }else{
     auto it=find(active.begin(),active.end(),v.cls);assert(it!=active.end());
     v.kind=2;v.slot=it-active.begin();active.erase(it);
     for(int s=0;s<7;s++)for(int k=1;k<=6;k++)v.opt.push_back({(s+k)%7,(s+6)%7,7-k});
    }
   }
   pending=active.size();width=max(width,pending);
   if(width>10)throw runtime_error("frontier exceeds 10 independently split classes");
   if(v.kind==2)low[i]=(1ull<<(3+6*v.slot))-1;
  }
  assert(active.empty());
  // Relax complementary pair consistency only in this suffix bound.
  vector<array<int,7>> suffix(n+1);suffix[n].fill(0);
  for(int i=n-1;i>0;i--)for(int t=0;t<7;t++){
   int g=INF;for(const auto& o:b[i].opt)g=min(g,edge(ph[b[i-1].cls][t],ph[b[i].cls][o.start])+suffix[i+1][o.end]);
   suffix[i][t]=g;
  }
  int relaxed=INF;
  for(const auto o:b.front().opt)relaxed=min(relaxed,inside+suffix[1][o.end]);
  struct Result{int cost=-1,index=-1;size_t peak=0;uint64_t work=0,key=0;};
  auto run=[&](bool save){
   Result r;unordered_map<uint64_t,Trace> cur,nxt;
   cur.emplace(0,Trace{0,0,-1});
   vector<unordered_map<uint64_t,Trace>> hist;if(save)hist.reserve(n);
   for(int i=0;i<n;i++){
    nxt.clear();
    const auto& v=b[i];const int shift=v.kind?3+6*v.slot:0;
    vector<array<int,7>> edges(v.opt.size());
    for(int k=0;k<int(v.opt.size());k++)for(int t=0;t<7;t++)edges[k][t]=i?edge(ph[b[i-1].cls][t],ph[v.cls][v.opt[k].start]):0;
    for(const auto& [key,t]:cur){
     int start=0,stop=v.opt.size();
     uint64_t retained=key&~7ull;
     if(v.kind==2){
      start=int((key>>shift)&63);stop=start+1;assert(stop<=int(v.opt.size()));
      retained=(retained&low[i])|((retained>>6)&~low[i]);
     }
     for(int k=start;k<stop;k++){
      if(++r.work>maxWork){r.index=i;return r;}
      const auto& o=v.opt[k];
      int g=t.g+edges[k][key&7];
      if(g+suffix[i+1][o.end]>budget)continue;
      uint64_t next=retained|uint64_t(o.end);if(v.kind==1)next|=uint64_t(k)<<shift;
      auto [it,add]=nxt.try_emplace(next,Trace{g,key,k});
      if(!add&&g<it->second.g)it->second={g,key,k};
      if(nxt.size()>maxStates){r.index=i;return r;}
     }
    }
    r.peak=max(r.peak,nxt.size());
    if(save)hist.push_back(nxt);
    cur.swap(nxt);
    if(cur.empty()){r.cost=INF;return r;}
   }
   r.cost=INF;
   for(const auto& [key,t]:cur){assert(key<7);if(t.g+inside<r.cost){r.cost=t.g+inside;r.key=key;}}
   if(save&&r.cost<INF){
    vector<int> chosen(n);uint64_t key=r.key;
    for(int i=n-1;i>=0;i--){const auto& t=hist[i].at(key);chosen[i]=t.option;key=t.from;}
    assert(key==0);
    string best;int last=-1,countp=0;
    for(int i=0;i<n;i++){
     auto o=b[i].opt[chosen[i]];
     int j=ph[b[i].cls][o.start];
     for(int v=0;v<o.len;v++){best+=p[j].substr(last<0?0:7-edge(last,j));last=j;j=rot[j];++countp;}
    }
    assert(countp==N&&int(best.size())==r.cost);
    array<bool,N> found{};
    for(size_t i=0;i+7<=best.size();i++){int u=ids[enc(best.substr(i,7))];if(u>=0)found[u]=true;}
    assert(count(found.begin(),found.end(),true)==N);
    ofstream of(out+"/winner-"+to_string(arg-5)+".txt");of<<best<<"\n";
   }
   return r;
  };
  auto r=run(false);
  const bool keep=getenv("HARUHI_FRONTIER_MATERIALIZE");
  if(r.cost>0&&r.cost<INF&&(r.cost<5905||keep)){auto checked=run(true);assert(checked.cost==r.cost);}
  cout<<"FRONTIER "<<argv[arg]<<" "<<span<<" "<<n<<" "<<opened<<" "<<width<<" "<<r.peak<<" "<<r.work
      <<" "<<r.cost<<" "<<r.index<<" "<<relaxed<<endl;
 }
}
