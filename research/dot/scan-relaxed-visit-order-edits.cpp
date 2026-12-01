#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
constexpr int N=5040,C=720,K=7,INF=16000;
using V=array<int,K>;
using Mat=array<uint16_t,K*K>;
int enc(const string&s){int n=0;for(char a:s)n=8*n+int(a-'0');return n;}
V dot(const V& v,const Mat&m){
 V d;d.fill(INF);
 for(int i=0;i<K;i++)for(int j=0;j<K;j++)d[j]=min(d[j],v[i]+m[K*i+j]);
 return d;
}
Mat mul(const Mat&a,const Mat&b){
 Mat m;m.fill(INF);
 for(int i=0;i<K;i++)for(int k=0;k<K;k++){
  int x=a[i*K+k];
  for(int j=0;j<K;j++)m[i*K+j]=min<int>(m[i*K+j],x+b[k*K+j]);
 }
 return m;
}
int main(int argc,char**argv){
 if(argc<5)return 2;
 const int cap=stoi(argv[1]),keep=stoi(argv[2]);
 const string output=argv[3];filesystem::create_directories(output);
 assert(cap>=5900&&cap<=5910&&keep>=0);
 const bool controls=getenv("HARUHI_ORDER_CONTROLS");
 vector<string> perms;vector<int> ids(1<<21,-1);
 string z="1234567";do{ids[enc(z)]=perms.size();perms.push_back(z);}while(next_permutation(z.begin(),z.end()));
 vector<array<int,K>> pre(N),suf(N),ph(C);
 vector<int> cl(N),rot(N);
 assert(perms.size()==N && perms[C-1][0]=='1'&&perms[C][0]=='2');
 for(int u=0;u<N;u++){
  for(int k=1;k<7;k++){pre[u][k]=enc(perms[u].substr(0,k));suf[u][k]=enc(perms[u].substr(7-k));}
  rot[u]=ids[enc(perms[u].substr(1)+perms[u][0])];
  int a=perms[u].find('1');cl[u]=ids[enc(perms[u].substr(a)+perms[u].substr(0,a))];
  assert(cl[u]>=0&&cl[u]<C);ph[cl[u]][(7-a)%7]=u;
 }
 auto edge=[&](int i,int j){int a=6;for(;a>0;a--)if(suf[i][a]==pre[j][a])break;return 7-a;};
 vector<array<Mat,2>> tm(size_t(C)*C);
 for(int a=0;a<C;a++)for(int b=0;b<C;b++){
  auto& pair=tm[size_t(a)*C+b];
  for(int p=0;p<K;p++){
   V start;
   for(int s=0;s<K;s++)start[s]=edge(ph[a][p],ph[b][s]);
   for(int e=0;e<K;e++){
    const int full=(e+1)%7;
    pair[0][p*K+e]=start[full];int r=INF;
    for(int j=0;j<K;j++)if(j!=full)r=min(r,start[j]);
    pair[1][p*K+e]=r;
   }
  }
 }
 const Mat Id=[](){Mat x;x.fill(INF);for(int j=0;j<K;j++)x[K*j+j]=0;return x;}();
 for(int a=4;a<argc;a++){
  ifstream f(argv[a]);string w,s;while(f>>s)w+=s;
  assert(w.size()>=5904&&w.size()<=5910);
  vector<int> q;array<int,C> times{};array<bool,N> seen{};
  int prev=-1,used=0;
  for(size_t j=0;j+7<=w.size();j++){
   int u=ids[enc(w.substr(j,7))];
   if(u<0||seen[u])continue;
   seen[u]=true;++used;
   if(prev<0||rot[prev]!=u){q.push_back(cl[u]);++times[cl[u]];}
   prev=u;
  }
  assert(used==N&&all_of(times.begin(),times.end(),[](int n){return n>=1&&n<=2;}));
  const int n=q.size(),inside=5047-n;
  const auto t=[&](int x,int y)->const Mat&{return tm[size_t(q[x])*C+q[y]][times[q[y]]==2];};
  vector<Mat>D(size_t(n)*n),R(size_t(n)*n);
  for(int lo=0;lo<n;lo++){
   D[size_t(lo)*n+lo]=Id;
   for(int hi=lo+1;hi<n;hi++)D[size_t(lo)*n+hi]=mul(D[size_t(lo)*n+hi-1],t(hi-1,hi));
  }
  for(int hi=0;hi<n;hi++){
   R[size_t(hi)*n+hi]=Id;
   for(int lo=hi-1;lo>=0;lo--)R[size_t(lo)*n+hi]=mul(R[size_t(lo+1)*n+hi],t(lo+1,lo));
  }
  vector<V>L(n),B(n);L[0].fill(0);B.back().fill(0);
  for(int i=1;i<n;i++)L[i]=dot(L[i-1],t(i-1,i));
  for(int i=n-2;i>=0;i--){
   const auto& k=t(i,i+1);auto& x=B[i];x.fill(INF);
   for(int u=0;u<K;u++)for(int v=0;v<K;v++)x[u]=min(x[u],k[K*u+v]+B[i+1][v]);
  }
  const int base=inside+*min_element(L.back().begin(),L.back().end());
  assert(base<=int(w.size()));
  struct Part{int first,last,dir;};
  array<uint64_t,4> tests{},low{};array<int,4> best;best.fill(INF);
  int saved=0;uint64_t audit=0;
  auto eval=[&](int i,int j,int op,const vector<Part>& part){
   V v{};int previous=i?i-1:-1;
   if(i)v=L[i-1];
   for(auto [x,y,d]:part){
    if((y-x)*d<0)continue;
    if(previous>=0)v=dot(v,t(previous,x));
    if(x!=y)v=dot(v,(d==1?D:R)[size_t(min(x,y))*n+max(x,y)]);
    previous=y;
   }
   assert(previous>=0);
   if(j+1<n){v=dot(v,t(previous,j+1));for(int a=0;a<K;a++)v[a]+=B[j+1][a];}
   int cost=inside+*min_element(v.begin(),v.end());
   ++tests[op];best[op]=min(best[op],cost);
   auto sequence=[&](){
    vector<int> out;out.reserve(n);
    for(int k=0;k<i;k++)out.push_back(k);
    for(auto[x,y,d]:part)for(int u=x;(y-u)*d>=0;u+=d)out.push_back(u);
    for(int k=j+1;k<n;k++)out.push_back(k);
    assert(int(out.size())==n);
    return out;
   };
   if(controls&&((tests[op]&4095)==0||(i==0&&(j==1||j==n-1)))){
    // Direct forward 7-phase traversal of the edited order, no stored
    // interval products, audited at interior and endpoint fixtures.
    auto list=sequence();V reference{};
    for(int u=1;u<n;u++)reference=dot(reference,t(list[u-1],list[u]));
    if(inside+*min_element(reference.begin(),reference.end())!=cost)
     throw runtime_error("segment product does not match direct forward scan");
    ++audit;
   }
   if(cost<=cap){
    ++low[op];
    if(saved<keep){
     const string where=output+"/pattern-"+to_string(a-3)+"-"+to_string(++saved)+".txt";
     ofstream of(where);
     for(int j:sequence())of<<perms[q[j]]<<"\n";
     cout<<"PATTERN "<<argv[a]<<" "<<op<<" "<<i<<" "<<j<<" "<<cost<<" "<<where<<endl;
    }
   }
  };
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
   if(q[i]!=q[j])eval(i,j,0,{{j,j,1},{i+1,j-1,1},{i,i,1}});
   eval(i,j,1,{{i+1,j,1},{i,i,1}});
   eval(i,j,2,{{j,j,1},{i,j-1,1}});
   eval(i,j,3,{{j,i,-1}});
  }
  cout<<"ORDER "<<argv[a]<<" "<<n<<" "<<base<<" "<<audit;
  for(int op=0;op<4;op++)cout<<" "<<tests[op]<<" "<<best[op]<<" "<<low[op];
  cout<<endl;
 }
}
