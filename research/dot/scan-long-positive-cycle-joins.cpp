#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using Mask=array<uint64_t,12>;
int code(const string&s){int k=0;for(char c:s)k=k*7+(c-'1');return k;}
string norm(string w){auto i=find(w.begin(),w.end(),'1');rotate(w.begin(),i,w.end());return w;}
void mark(Mask& m,int c){m[c>>6]|=1ull<<(c&63);}
int size(const Mask&m){int r=0;for(auto v:m)r+=popcount(v);return r;}
int both(const Mask&a,const Mask&b,int lim=720){
 int r=0;for(size_t i=0;i<12;i++){r+=popcount(a[i]&b[i]);if(r>lim)break;}return r;
}
Mask merge(const Mask&a,const Mask&b){Mask m;for(int i=0;i<12;i++)m[i]=a[i]|b[i];return m;}
bool has(const Mask&a,int c){return (a[c>>6]>>(c&63))&1u;}
bool sameHubs(const vector<int>&a,const vector<int>&b){
 for(size_t i=0,j=0;i<a.size()&&j<b.size();){if(a[i]==b[j])return true;if(a[i]<b[j])i++;else j++;}return false;
}
struct Shape{int group,period,score;string word;vector<int> c,h;};
struct Piece{Mask f{};vector<int> h;int len,s,group,shape,action;string path;};
string rename(string u,const string& p){for(char&c:u)c=p[c-'1'];return u;}
uint64_t denseHash(const Piece&x){
 uint64_t h=0xcbf29ce484222325ull;
 auto add=[&](uint64_t v){h=(h^v)*0x100000001b3ull;};
 add(x.len);for(auto u:x.f)add(u);for(auto u:x.h)add(u);
 return h;
}

int main(int argc,char**argv){
 if(argc<5)return 2;
 const int budget=stoi(argv[1]),keep=stoi(argv[2]);
 if(budget<5900||budget>5910||keep<0)return 2;
 const uint64_t pairCap=getenv("HARUHI_LONG_PAIR_CAP")?stoull(getenv("HARUHI_LONG_PAIR_CAP")):500000000;
 vector<string> perms,C;vector<int> ids(823543,-1),st(117649,-1);
 string p="1234567";
 do{perms.push_back(p);if(p[0]=='1'){ids[code(p)]=C.size();C.push_back(p);}}while(next_permutation(p.begin(),p.end()));
 assert(C.size()==720&&perms.size()==5040);
 for(int c=0;c<720;c++)for(int j=0;j<7;j++){
  string z=C[c].substr(j)+C[c].substr(0,j);
  st[code(z.substr(0,6))]=c;
 }
 vector<array<uint16_t,720>> project(5040);
 for(int a=0;a<5040;a++)for(int c=0;c<720;c++){
  int id=ids[code(norm(rename(C[c],perms[a])))];assert(id>=0);project[a][c]=id;
 }
 auto read=[&](const string& word,bool cycle,bool simple,Piece& x){
  string z=word;if(cycle)z+=word.substr(0,5);
  vector<int> states;
  for(size_t i=0;i+6<=z.size();i++){
   int u=code(z.substr(i,6));states.push_back(u);
   if(st[u]>=0)mark(x.f,st[u]);else x.h.push_back(u);
  }
  if(states.empty()||(!cycle&&(st[states.front()]<0||st[states.back()]<0)))return false;
  if(simple){sort(states.begin(),states.end());if(adjacent_find(states.begin(),states.end())!=states.end())return false;}
  sort(x.h.begin(),x.h.end());x.h.erase(unique(x.h.begin(),x.h.end()),x.h.end());
  x.len=word.size();
  x.s=cycle?6*size(x.f)-5*x.len:6*(size(x.f)-1)-5*(x.len-6);
  return true;
 };
 vector<array<uint16_t,6>> lines;
 for(char a='1';a<='7';a++){
  string rest;for(char c='1';c<='7';c++)if(c!=a)rest+=c;
  do{
   array<uint16_t,6> row;
   for(int j=1;j<=6;j++){int id=ids[code(norm(rest.substr(0,j)+a+rest.substr(j)))];assert(id>=0);row[j-1]=id;}
   lines.push_back(row);
  }while(next_permutation(rest.begin()+1,rest.end()));
 }
 assert(lines.size()==840);
 auto append=[&](vector<Piece>& bank,unordered_multimap<uint64_t,int>& table,Piece&& p){
  const uint64_t k=denseHash(p);
  auto [i,j]=table.equal_range(k);
  for(;i!=j;i++){const auto& a=bank[i->second];if(a.len==p.len&&a.f==p.f&&a.h==p.h)return;}
  table.emplace(k,bank.size());bank.push_back(std::move(p));
 };
 vector<Shape> shapes;
 ifstream fs(argv[3]);int flag,l,s;string word;
 while(fs>>flag>>l>>s>>word){
  assert((flag==0||flag==1)&&int(word.size())==l&&s>0);
  Piece x;if(!read(word,true,true,x)||x.s!=s)throw runtime_error("invalid cycle extraction");
  Shape a{flag,l,s,word,{},x.h};
  for(int i=0;i<720;i++)if(has(x.f,i))a.c.push_back(i);
  shapes.push_back(std::move(a));
 }
 if(shapes.empty())throw runtime_error("missing cycle data");
 vector<Piece> donors;
 unordered_multimap<uint64_t,int> dTable;
 for(int i=0;i<int(shapes.size());i++){
  const auto& s=shapes[i];vector<array<int,6>> h;
  for(int u:s.h){array<int,6> v;for(int j=5;j>=0;j--){v[j]=u%7;u/=7;}assert(u==0);h.push_back(v);}
  for(int k=0;k<5040;k++){
   Piece d;d.group=s.group;d.s=s.score;d.len=s.period;d.shape=i;d.action=k;
   for(int c:s.c)mark(d.f,project[k][c]);
   for(const auto& a:h){int u=0;for(int j:a)u=7*u+(perms[k][j]-'1');d.h.push_back(u);}
   sort(d.h.begin(),d.h.end());
   append(donors,dTable,std::move(d));
  }
 }
 vector<Piece> paths;unordered_multimap<uint64_t,int> pTable;
 for(int arg=4;arg<argc;arg++){
  ifstream f(argv[arg]);if(!f)throw runtime_error("missing path data");
  while(getline(f,word)){
   if(word.starts_with("\xef\xbb\xbf"))word.erase(0,3);
   if(!word.empty()&&word.back()=='\r')word.pop_back();
   if(word.size()<6||word.size()>budget-5040||any_of(word.begin(),word.end(),[](char c){return c<'1'||c>'7';}))continue;
   string lab(7,' ');int assigned=0;
   for(char c:word.substr(0,6))if(lab[c-'1']==' ')lab[c-'1']='1'+assigned++;
   if(assigned!=6)continue;
   for(char&v:lab)if(v==' ')v='1'+assigned++;
   word=rename(word,lab);
   Piece p;if(!read(word,false,true,p))continue;
   p.path=std::move(word);append(paths,pTable,std::move(p));
  }
 }
 vector<int> large,small;int maxLarge=0,maxSmall=0;
 for(int i=0;i<int(donors.size());i++){
  const auto& p=donors[i];
  if(p.group){large.push_back(i);maxLarge=max(maxLarge,p.s);}
  else{small.push_back(i);maxSmall=max(maxSmall,p.s);}
 }
 cout<<"INPUT "<<paths.size()<<" "<<shapes.size()<<" "<<large.size()<<" "<<small.size()<<" "<<maxLarge<<" "<<maxSmall<<endl;
 if(paths.empty()||large.empty()||small.empty())return 3;
 const int minimum=4314-5*(budget-5046);
 array<uint64_t,3> scoreTests{},rankTests{},connectTests{},possible{},unsupported{},outsideBudget{},distinct{};
 uint64_t work=0,written=0, rootTests=0;
 set<vector<Mask>> dedup;
 auto run=[&](int type,const Piece&r,int i,int j,int ov){
  const auto& a=donors[i];const Piece*b=j<0?nullptr:&donors[j];
  if(r.s+a.s+(b?b->s:0)-6*ov<minimum)return;
  ++scoreTests[type];
  vector<const Piece*> z{&r,&a};if(b)z.push_back(b);
  int n=z.size();vector<int> own(n);iota(own.begin(),own.end(),0);
  for(int x=0;x<n;x++)for(int y=x+1;y<n;y++)
   if(both(z[x]->f,z[y]->f,0)||sameHubs(z[x]->h,z[y]->h)){
    int prev=own[y],now=own[x];for(int& t:own)if(t==prev)t=now;
   }
  vector<Mask> f;int spent=5040;Mask covered{};
  for(int x=0;x<n;x++){spent+=z[x]->len;covered=merge(covered,z[x]->f);}
  for(int x=0;x<n;x++)if(find(own.begin(),own.begin()+x,own[x])==own.begin()+x){
   Mask a{};for(int y=0;y<n;y++)if(own[y]==own[x])a=merge(a,z[y]->f);
   f.push_back(a);
  }
  const int missing=720-size(covered),rank=missing+int(f.size())-1;
  const int m=(rank+4)/5,maxm=(budget-spent)/6,slack=5*m-rank;
  if(spent>budget||m>maxm){++outsideBudget[type];return;}
  if(maxm>m)unsupported[type]+=maxm-m;
  ++rankTests[type];
  vector<Mask> key=f;sort(key.begin(),key.end());Mask t{};t[0]=m;t[1]=type;key.push_back(t);
  if(!dedup.insert(key).second)return;
  ++distinct[type];
  array<int,720> g;g.fill(-1);
  for(int i=0;i<int(f.size());i++)for(int u=0;u<720;u++)if(has(f[i],u))g[u]=i;
  Mask hit{};int touch=0;
  for(const auto& row:lines){
   int roots=0,rank=0;
   for(int u:row){
    int i=g[u];if(i<0)rank++;
    else if(!(roots&(1<<i))){rank++;roots|=1<<i;}
   }
   if(rank<6-slack)continue;
   touch|=roots;
   for(int u:row)if(g[u]<0)mark(hit,u);
  }
  if(size(hit)!=missing||((missing||f.size()>1)&&touch!=((1<<f.size())-1)))return;
  ++connectTests[type];
  if(written>=uint64_t(keep)){++possible[type];return;}
  ++written;++possible[type];
  cout<<R"({"type":)"<<type<<R"(,"path":")"<<r.path<<R"(","circles":[")"
      <<rename(shapes[a.shape].word,perms[a.action])<<'"';
  if(b)cout<<R"(,")"<<rename(shapes[b->shape].word,perms[b->action])<<'"';
  cout<<R"(],"ordinarySlots":)"<<m<<R"(,"missingClasses":)"<<missing<<R"(,"rankSlack":)"<<slack<<"}"<<endl;
 };
 bool capped=false;
 for(const auto& r:paths){
  const int boundL=(r.s+maxLarge+max(maxLarge,maxSmall)-minimum)/6;
  if(r.s+maxLarge+max(maxLarge,maxSmall)<minimum)continue;
  vector<pair<int,int>> L,S;
  for(int d:large){
   ++rootTests;const auto& x=donors[d];
   if(r.s+x.s+max(maxLarge,maxSmall)<minimum)continue;
   const int o=both(r.f,x.f,boundL);
   if(r.s+x.s+max(maxLarge,maxSmall)-6*o<minimum)continue;
   L.push_back({d,o});
   run(0,r,d,-1,o);
  }
  if(L.empty())continue;
  for(int d:small){
   ++rootTests;const auto& x=donors[d];
   if(r.s+x.s+maxLarge<minimum)continue;
   int maxo=(r.s+x.s+maxLarge-minimum)/6;
   int o=both(r.f,x.f,maxo);
   if(o<=maxo)S.push_back({d,o});
  }
  auto pairScan=[&](int type,int a,int x,int b,int y){
   if(++work>pairCap){capped=true;return;}
   const auto& u=donors[a];const auto& v=donors[b];
   const int room=r.s+u.s+v.s-minimum-6*(x+y);
   if(room<0)return;
   int ov=0;for(int k=0;k<12;k++){
    ov+=popcount(u.f[k]&v.f[k]&~r.f[k]);if(6*ov>room)return;
   }
   run(type,r,a,b,x+y+ov);
  };
  for(size_t i=0;i<L.size()&&!capped;i++){
   for(auto[b,y]:S){pairScan(1,L[i].first,L[i].second,b,y);if(capped)break;}
   for(size_t j=i;j<L.size()&&!capped;j++)pairScan(2,L[i].first,L[i].second,L[j].first,L[j].second);
  }
  if(capped)break;
 }
 cout<<"COUNTS "<<rootTests<<" "<<work<<" "<<written<<" "<<capped<<endl;
 for(int i=0;i<3;i++)cout<<"MODE "<<i<<" "<<scoreTests[i]<<" "<<rankTests[i]<<" "<<outsideBudget[i]<<" "<<distinct[i]
  <<" "<<possible[i]<<" "<<unsupported[i]<<endl;
 return capped?4:0;
}
