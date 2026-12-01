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
 assert(width==6&&(mode=="fragment"||mode=="complete"));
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


  struct PairOpt{int first,second;};
  size_t groups=0,ties=0,strict=0;int lo=INF;
  vector<Block> q;q.reserve(n);
  // slots: 0..6 most recent outside phase, 7..12 most recent pair+phase,
  // 13 start sentinel. DP consumes outside blocks in order and each pair
  // exactly once, at arbitrary interleaving positions.
  constexpr int K=14,M=8;
  int target=cap,controlLeft=getenv("HARUHI_THREE_PAIR_CONTROL")?3:0;
  for(size_t ll=0;ll<lines.size();ll++){
   const auto& l=lines[ll];vector<int> cut;
   for(int j=0;j<6;j++){const auto& z=at[l.cls[j]];assert(!z.empty());cut.insert(cut.end(),z.begin(),z.end());}
   const int removed=cut.size();if(fragmented!=(removed>6))continue;
   sort(cut.begin(),cut.end());assert(adjacent_find(cut.begin(),cut.end())==cut.end());
   if(!fragmented&&cut.back()-cut.front()==5)continue;
   q.clear();
   for(int j=0,k=0;j<n;j++){if(k<removed&&j==cut[k])++k;else q.push_back(orig[j]);}
    for(int parity=0;parity<2;parity++){
    ++groups;
    array<array<PairOpt,2>,3> P{};
    for(int i=0;i<3;i++){
     const int L=(2*i+parity)%6,R=(L+1)%6;int out=0;
     for(int swap=0;swap<2;swap++){
      int a=l.start[swap?R:L];
      for(int p0=0;p0<7;p0++,a=rot[a]){
       int b=l.start[swap?L:R];
       for(int p1=0;p1<7;p1++,b=rot[b])if(edge(inv[a],b)==2){
        if(out>=2)throw runtime_error("too many pair seams");
        P[i][out++]={a,b};
       }
      }
     }
     if(out!=2)throw runtime_error("wrong pair seam count");
    }
    auto scan=[&](const vector<Block>& q,bool save){
     const int m=q.size(),inside2=5047-(m+6);
     vector<int> dp((m+1)*M*K,INF),parent;
     if(save)parent.assign(dp.size(),-1);
     auto id=[&](int i,int mask,int p){return (i*M+mask)*K+p;};
     dp[id(0,0,13)]=0;
     auto put=[&](int to,int cost,int prior){if(cost<dp[to]){dp[to]=cost;if(save)parent[to]=prior;}};
     for(int i=0;i<=m;i++)for(int x=0;x<M;x++)for(int j=0;j<K;j++){
      const int from=id(i,x,j),score=dp[from];
      if(score>=INF)continue;
      const int end=j==13?-1:j<7?q[i-1].end[j]:inv[P[(j-7)/2][(j-7)%2].second];
      if(i<m)for(int a=0;a<q[i].dim();a++)put(id(i+1,x,a),score+(end<0?0:edge(end,q[i].start[a])),from);
      for(int h=0;h<3;h++)if(!(x>>h&1))
       for(int a=0;a<2;a++)put(id(i,x|(1<<h),7+2*h+a),score+2+(end<0?0:edge(end,P[h][a].first)),from);
     }
     int best=id(m,7,0);
     for(int j=1;j<13;j++)if(dp[id(m,7,j)]<dp[best])best=id(m,7,j);
     assert(dp[best]<INF);
     const int cost=inside2+dp[best];
     if(save){
      vector<Block> out;
      for(int index=best;parent[index]>=0;index=parent[index]){
       const int j=index%K,i=index/(M*K);
       if(j<7)out.push_back(block(q[i-1].start[j],q[i-1].n,false));
       else{
        const auto v=P[(j-7)/2][(j-7)%2];
        out.push_back(block(v.second,7,false));
        out.push_back(block(v.first,7,false));
       }
      }
      reverse(out.begin(),out.end());
      const string hit=materialize(out,cost);
      ofstream outFile(string(argv[5])+"/best.txt");outFile<<hit<<"\n";
     }
     return cost;
    };
    if(controlLeft){
     --controlLeft;
     vector<Block> mini;
     const int wanted=3+controlLeft;
     for(size_t j=0;j<q.size()&&int(mini.size())<wanted;j++)
      if(j%41==0)mini.push_back(q[j]);
     if(int(mini.size())!=wanted)throw runtime_error("short reference fixture");
     const int w=mini.size();
     int brute=INF;
     uint64_t scored=0;
     array<int,3> order{0,1,2};
     // Fix a permutation of the three pair chunks and the three weakly
     // ordered insertion gaps. Price each resulting full order by
     // enumerating all of its phases, without the used-subset recurrence.
     do{
      for(int a=0;a<=w;a++)for(int b=a;b<=w;b++)for(int c=b;c<=w;c++){
       const array<int,3> where{a,b,c};
       struct Option{int begin,end,cost;};
       vector<vector<Option>> fixture;
       for(int i=0,j=0;i<=w;i++){
        while(j<3&&where[j]==i){
         fixture.push_back({});
         for(const auto& p:P[order[j]])fixture.back().push_back({p.first,inv[p.second],2});
         ++j;
        }
        if(i<w){
         fixture.push_back({});
         for(int r=0;r<mini[i].dim();r++)fixture.back().push_back({mini[i].start[r],mini[i].end[r],0});
        }
       }
       const auto eval=[&](auto&& self,size_t i,int p,int score)->void{
        if(i==fixture.size()){brute=min(brute,score);++scored;return;}
        for(const auto z:fixture[i])self(self,i+1,z.end,score+z.cost+(p<0?0:edge(p,z.begin)));
       };
       eval(eval,0,-1,0);
      }
     }while(next_permutation(order.begin(),order.end()));
     if(scan(mini,false)-(5047-(w+6))!=brute)throw runtime_error("literal three-pair interleaving control differs");
     cout<<"CONTROL "<<mode<<" "<<ll<<" "<<parity<<" "<<w<<" "<<scored<<" "<<brute<<endl;
    }
    const int cost=scan(q,false);lo=min(lo,cost);ties+=cost==base;strict+=cost<base;
    if(cost<=target&&cost<best){
     best=cost;assert(scan(q,true)==cost);
     cout<<"BEST "<<best<<" "<<argv[index+6]<<" line "<<ll<<" parity "<<parity<<endl;
    }
   }
  }
  cout<<"SCAN "<<mode<<" "<<argv[index+6]<<" "<<n<<" "<<base<<" "<<groups<<" "<<lo<<" "<<ties<<" "<<strict<<endl;
 }
}
