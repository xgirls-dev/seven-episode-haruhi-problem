#include <bits/stdc++.h>
using namespace std;
using Mask=bitset<720>;
Mask parse(const string& s){
 Mask p;int k=0;
 for(auto i=s.rbegin();i!=s.rend();i++){
  int v=isdigit(*i)?*i-'0':*i-'a'+10;
  for(int j=0;j<4;j++,k++)if(v&(1<<j)){if(k>=720)abort();p[k]=true;}
 }
 return p;
}
vector<int> idx(const Mask&p){vector<int> r;for(int i=0;i<720;i++)if(p[i])r.push_back(i);return r;}
struct Item{int type;Mask m;vector<int> cls;};
struct Row{int id;vector<int> cols;};
struct Solver{
 const vector<Item>&items;
 vector<Row> rows;
 vector<int> col[720],cat[3],trail,byID[2604];
 vector<uint8_t> active;
 int counts[720]{},ds[720],sz[720],budget[3]{};
 int initial;Mask missing;
 vector<pair<int,int>> uf;
 long long visits=0;
 int root(int i){while(ds[i]!=i)i=ds[i];return i;}
 void unite(int a,int b){
  if(sz[a]<sz[b])swap(a,b);
  ds[b]=a;sz[a]+=sz[b];uf.push_back({a,b});
 }
 void ufundo(size_t n){while(uf.size()>n){auto [p,c]=uf.back();uf.pop_back();ds[c]=c;sz[p]-=sz[c];}}
 void del(int row){if(active[row]){active[row]=false;trail.push_back(row);for(int c:rows[row].cols)--counts[c];}}
 void undo(size_t n){while(trail.size()>n){int r=trail.back();trail.pop_back();active[r]=true;for(int c:rows[r].cols)++counts[c];}}
 Solver(const vector<Item>&i,const Mask&p,int c,int k,int x):items(i),missing(~p){
  budget[0]=c;budget[1]=k;budget[2]=x;
  iota(ds,ds+720,0);fill(sz,sz+720,1);
  auto pp=idx(p);initial=pp.front();for(int j:pp)if(j!=initial){ds[j]=initial;sz[initial]++;}
  for(unsigned h=0;h<i.size();h++){
   const auto &q=i[h];
   if(!budget[q.type])continue;
   Mask pm=q.m&p;if(pm.count()>1)continue;
   for(int pivot:q.cls){
    if(pm.any()&&!p[pivot])continue;
    auto ch=q.cls;ch.erase(find(ch.begin(),ch.end(),pivot));
    int r=rows.size();
    for(int j:ch){col[j].push_back(r);counts[j]++;}
    byID[h].push_back(r);cat[q.type].push_back(r);
    rows.push_back({(int)h,std::move(ch)});
   }
  }
  active.resize(rows.size(),true);
 }
 bool dfs(int n){
  ++visits;
  if(!n)return !budget[0]&&!budget[1]&&!budget[2]&&sz[root(initial)]==720;
  int c=-1,b=INT_MAX;
  for(int i=0;i<720;i++)if(missing[i]&&counts[i]<b){
   if(!counts[i])return false;
   c=i;b=counts[i];
   // Keep scanning for zero-count columns, even after finding a singleton.
  }
  if(c<0)abort();
  for(int r:col[c])if(active[r]){
   const auto& row=rows[r];const auto&item=items[row.id];int t=item.type;
   if(!budget[t])abort();
   int rs[88],m=0;bool repeat=false;
   for(int j:item.cls){int a=root(j);if(find(rs,rs+m,a)!=rs+m){repeat=true;break;}rs[m++]=a;}
   if(repeat)continue;
   size_t b0=trail.size(),u0=uf.size();
   int a=rs[0];for(int j=1;j<m;j++){unite(a,rs[j]);a=root(a);}
   for(int z:byID[row.id])del(z);
   for(int j:row.cols){if(!missing[j])abort();for(int z:col[j])del(z);missing[j]=false;}
   if(!--budget[t])for(int z:cat[t])del(z);
   if(dfs(n-row.cols.size()))return true;
   budget[t]++;for(int j:row.cols)missing[j]=true;
   undo(b0);ufundo(u0);
  }
  return false;
 }
};
int main(int argc,char**argv){
 if(argc!=5)return 2;
 ifstream ic(argv[1]);vector<Item> items;int t;string h;
 while(ic>>t>>h){Mask m=parse(h);items.push_back({t,m,idx(m)});}
 if(items.size()!=2604)return 3;
 int base=atoi(argv[3]),x=atoi(argv[4]);
 ifstream ip(argv[2]);string line;
 map<int,array<long long,3>> result;
 while(ip>>line){
  int a=line.find(':'),b=line.find(':',a+1),c=line.find(':',b+1),k=stoi(line.substr(a+1,b-a-1)),d=stoi(line.substr(b+1,c-b-1));
  Mask p=parse(line.substr(c+1));int C=base-6*d-7*k,n=720-p.count();
  if(C<0||n!=5*C+29*k+87*x)return 4;
  Solver solver(items,p,C,k,x);bool hit=solver.dfs(n);
  auto &o=result[k];o[0]++;o[1]+=solver.visits;o[2]=max(o[2],solver.visits);
  if(hit){cout<<"HIT "<<line<<'\n';return 5;}
 }
 for(auto &[k,v]:result)cout<<k<<' '<<v[0]<<' '<<v[1]<<' '<<v[2]<<'\n';
}
