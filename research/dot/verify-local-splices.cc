#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <random>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using U=__uint128_t;
int bit(U x){uint64_t lo=x;return lo?__builtin_ctzll(lo):64+__builtin_ctzll(uint64_t(x>>64));}
struct Hash{
 size_t operator()(U x) const {return uint64_t(x) ^ (uint64_t(x>>64)*0x9e3779b97f4a7c15ULL);}
};
using P=uint32_t;
constexpr int MAX=128, BINS=32;
struct Window { P p; int pos; };
struct Seen { int first,last; };
int weight(P p,P q){
 if(p==q || !q)return 0;
 if(!p)return 7;
 for(int t=1;t<7;++t){
   int b=3*(7-t);
   if((p&((1u<<b)-1))==(q>>(3*t)))return t;
 }
 return 7;
}
vector<Window> scan(const string& word){
 vector<Window> out;
 for(int i=0;i+7<=int(word.size());++i){
   int mask=0;P p=0;
   for(int j=i;j<i+7;++j){int v=word[j]-'0';assert(v>=1&&v<=7);mask|=1<<v;p=(p<<3)|v;}
   if(mask==254)out.push_back({p,i});
 }
 return out;
}
bool covers(const string& word){
 set<P> check;for(auto w:scan(word))check.insert(w.p);return check.size()==5040;
}
P rename_perm(P p,const array<int,8>& m){
 P q=0;for(int k=6;k>=0;--k)q=(q<<3)|m[(p>>(3*k))&7];return q;
}
string key(const vector<P>& p,int budget){
 array<int,8> rename{};
 P anchor=p[0]?p[0]:p.back();
 for(int i=0;i<7;++i)rename[(anchor>>(18-3*i))&7]=i+1;
 string out{char(budget),char(budget>>8)};
 for(P v:p){P q=rename_perm(v,rename);for(int s:{0,8,16})out+=char(q>>s);}
 return out;
}
struct Solver{
 int n,sink,visited=0,cap;
 array<array<uint8_t,MAX>,MAX> w{};
 array<array<U,BINS>,MAX> out{},in{};
 array<unordered_map<U,int,Hash>,MAX> memo;
 vector<int> path{0};
 explicit Solver(int n,int cap):n(n),sink(n-1),cap(cap){}
 void prep(){
   for(int i=0;i<n;++i)for(int j=0;j<n;++j)if(i!=j&&i!=sink&&j!=0){
     unsigned c=w[i][j];if(c<BINS){out[i][c]|=U(1)<<j;in[j][c]|=U(1)<<i;}
   }
 }
 int lower(int cur,U mask,int budget) const{
   U to=mask|(U(1)<<sink), from=mask|(U(1)<<cur);
   int s=0,t=0;
   for(U a=from;a;a&=a-1){
     int i=bit(a);
     for(int d=0;d<BINS;++d)if(out[i][d]&to){s+=d;break;}
     if(s>budget)return s;
   }
   for(U a=to;a;a&=a-1){
     int i=bit(a);
     for(int d=0;d<BINS;++d)if(in[i][d]&from){t+=d;break;}
     if(t>budget)return t;
   }
   return max(s,t);
 }
 // Returns 1 for a witness, 0 for exhaustion, -1 if the cap intervenes.
 int rec(int cur,U mask,int budget){
   if(!mask)return w[cur][sink]<=budget;
   if(lower(cur,mask,budget)>budget)return 0;
   if(++visited>cap)return -1;
   auto &old=memo[cur][mask];
   if(old>budget)return 0; // saved budget is one more than the proved failure
   for(int d=0;d<BINS&&d<=budget;++d){
     for(U options=out[cur][d]&mask;options;options&=options-1){
       int j=bit(options);path.push_back(j);
       int ans=rec(j,mask^(U(1)<<j),budget-d);
       if(ans==1)return 1;
       path.pop_back();
       if(ans<0)return -1;
     }
   }
   old=max(old,budget+1);return 0;
 }
 int reduce(int budget){
   // Minimum predecessor assignment: tail rows 0..sink-1, columns 1..sink.
   // Paths are a subset of assignments, with equal amounts of each row and column.
   array<int,MAX> u{},v{},p{},way{};
   for(int i=1;i<=sink;++i){
     p[0]=i;int j0=0;
     array<int,MAX> mn;mn.fill(1000000);
     array<bool,MAX> used{};
     do{
       used[j0]=true;int i0=p[j0],delta=1000000,j1=0;
       for(int j=1;j<=sink;++j)if(!used[j]){
         int c=(i0-1==j?10000:w[i0-1][j])-u[i0]-v[j];
         if(c<mn[j]){mn[j]=c;way[j]=j0;}
         if(mn[j]<delta){delta=mn[j];j1=j;}
       }
       for(int j=0;j<=sink;++j)if(used[j]){u[p[j]]+=delta;v[j]-=delta;}else mn[j]-=delta;
       j0=j1;
     }while(p[j0]);
     do{int j1=way[j0];p[j0]=p[j1];j0=j1;}while(j0);
   }
   const int slack=budget+v[0];
   if(slack<0)return -1;
   if(slack>=BINS-1)return budget; // rather than discarding a potentially usable arc
   for(int i=0;i<sink;++i)for(int j=1;j<=sink;++j)if(i!=j){
     int c=int(w[i][j])-u[i+1]-v[j];assert(c>=0);
     w[i][j]=min(c,BINS-1);
   }
   return slack;
 }
 int solve(int budget){
   const int r=reduce(budget);
   if(r<0)return 0;
   prep();return rec(0,((U(1)<<sink)-1)^1,r);
 }
};
int brute(const Solver& s){
 vector<int> order;for(int i=1;i<s.sink;++i)order.push_back(i);
 int opt=1e9;
 do{int v=0,cur=0;for(int i:order){v+=s.w[cur][i];cur=i;}opt=min(opt,v+s.w[cur][s.sink]);}
 while(next_permutation(order.begin(),order.end()));
 return opt;
}
void selftest(){
 mt19937 rand(6709);
 for(int n=2;n<=9;++n)for(int r=0;r<40;++r){
   Solver s(n,200000);
   for(int i=0;i<n;++i)for(int j=0;j<n;++j)s.w[i][j]=rand()%8;
   int opt=brute(s);Solver yes(n,200000);yes.w=s.w;
   assert(s.solve(opt-1)==0);assert(yes.solve(opt)==1);
 }
}
string assemble(const string& word,Window a,Window b,const vector<P>& p,const vector<int>& path){
 string out=word.substr(0,a.pos+7);int cur=0;
 auto add=[&](int j){
   int step=weight(p[cur],p[j]);
   for(int s=step-1;s>=0;--s)out+=char('0'+((p[j]>>(3*s))&7));
   cur=j;
 };
 for(size_t i=1;i<path.size();++i)add(path[i]);
 add(p.size()-1);
 out+=word.substr(b.pos+7);return out;
}

struct Count{long long all=0, trivial=0, cached=0, failed=0, capped=0;};
unordered_map<string,int> cache;
int run(const string& file,int minspan,int span,int cap){
 ifstream f(file);string word,extra;f>>word;assert(word.size()==5905&&covers(word)&&!(f>>extra));
 auto w=scan(word);
 w.insert(w.begin(),Window{0,-7});
 w.push_back({0,int(word.size())-7});
 unordered_map<P,Seen> extent;
 for(int i=0;i<int(w.size());++i){
   auto [it,inserted]=extent.try_emplace(w[i].p,Seen{i,i});
   it->second.last=i;
 }
 Count c;
 for(int a=0;a+1<int(w.size());++a){
   for(int b=a+minspan;b<int(w.size())&&b-a<=span;++b){
     ++c.all;vector<P> p{w[a].p};
     for(int i=a+1;i<b;++i){
       auto x=extent.at(w[i].p);
       if(x.first==i&&x.first>a&&x.last<b)p.push_back(w[i].p);
     }
     p.push_back(w[b].p);
     int budget=w[b].pos-w[a].pos-1;
     // All interior required windows are distinct and differ from both anchors.
     if(p.front()&&p.back()&&p.size()>2&&int(p.size())-1>budget){++c.trivial;continue;}
     string k=key(p,budget);
     if(auto it=cache.find(k);it!=cache.end()){
       if(!it->second)++c.cached;else ++c.capped;
       continue;
     }
     Solver s(p.size(),cap);
     for(int i=0;i<int(p.size());++i)
       for(int j=0;j<int(p.size());++j)s.w[i][j]=weight(p[i],p[j]);
     int result=s.solve(budget);
     if(result==1){
       auto out=assemble(word,w[a],w[b],p,s.path);assert(out.size()<word.size()&&covers(out));
       cout<<"SHORTER "<<out.size()<<" "<<file<<" "<<a<<" "<<b<<" "<<out<<"\n";
       return 1;
     }
     cache.emplace(move(k),result);
     if(result<0)++c.capped;else ++c.failed;
   }
 }
 cout<<file<<"\t"<<c.all<<"\t"<<c.trivial<<"\t"<<c.cached<<"\t"<<c.failed<<"\t"<<c.capped<<"\n";
 return 0;
}
int main(int argc,char**argv){
 selftest();if(argc<5){cerr<<"usage: verify-local-splices MIN_GAP MAX_GAP NODE_CAP WORD...\n";return 2;}
 int minspan=stoi(argv[1]),span=stoi(argv[2]),cap=stoi(argv[3]);assert(1<=minspan&&minspan<=span&&span<MAX&&cap>0);
 for(int i=4;i<argc;++i)if(run(argv[i],minspan,span,cap))return 1;
 return 0;
}
