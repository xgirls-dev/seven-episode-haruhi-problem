#include <bits/stdc++.h>
using namespace std;
using Mask=array<uint64_t,12>;
Mask parse(string h){
 Mask p{};int n=h.size();
 for(int i=0;n>0;i++,n-=16)p[i]=stoull(h.substr(max(0,n-16),min(n,16)),nullptr,16);
 return p;
}
int main(int argc,char**argv){
 if(argc!=5)return 2;
 int base=atoi(argv[3]),x=atoi(argv[4]);
 vector<pair<int,Mask>> items;ifstream is(argv[1]);int z;string h;
 while(is>>z>>h)items.emplace_back(z,parse(h));
 if(items.size()!=2604)return 3;
 ifstream ip(argv[2]);string line;map<pair<int,int>,array<long long,2>> counts;
 while(ip>>line){
  int a=line.find(':'),b=line.find(':',a+1),c=line.find(':',b+1),f=stoi(line.substr(0,a)),k=stoi(line.substr(a+1,b-a-1)),d=stoi(line.substr(b+1,c-b-1));
  int limit[3]{base-6*d-7*k,k,x};Mask p=parse(line.substr(c+1)),r=p;
  int visit=0;for(auto m:p)visit+=__builtin_popcountll(m);
  if(720-visit!=5*limit[0]+29*k+87*x)return 4;
  auto &res=counts[{f,k}];res[0]++;
  for(auto &[t,m]:items){
   if(!limit[t])continue;
   int n=0;for(int i=0;i<12&&n<2;i++)n+=__builtin_popcountll(p[i]&m[i]);
   if(n<2)for(int i=0;i<12;i++)r[i]|=m[i];
  }
  bool ok=r[11]==65535;for(int i=0;i<11;i++)ok&=r[i]==UINT64_MAX;
  if(ok){cout<<line<<'\n';res[1]++;}
 }
 for(auto &[fk,r]:counts)cerr<<fk.first<<' '<<fk.second<<' '<<r[0]<<' '<<r[1]<<'\n';
}
