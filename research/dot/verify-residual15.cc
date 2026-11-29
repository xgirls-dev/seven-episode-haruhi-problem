#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <map>
#include <set>
#include <string>
#include <tuple>
#include <vector>
using namespace std;

vector<string> ps;
map<string,int> id;
array<int,5040> cls,tau,ie;
array<array<vector<int>,5>,5040> nexts;
int wt(const string &p,const string &q) {
 for(int w=1;w<=7;++w) if(p.compare(w,7-w,q,0,7-w)==0)return w;
 abort();
}
void prep(){
 string p="0123456";
 do{ id[p]=ps.size();ps.push_back(p); }while(next_permutation(p.begin(),p.end()));
 for(int i=0;i<5040;++i){
   auto p=ps[i];int z=p.find('0');
   cls[i]=id.at(p.substr(z)+p.substr(0,z));
   tau[i]=id.at(p.substr(1,5)+p[0]+p[6]);
   ie[i]=id.at(p.substr(6)+p.substr(0,6));
   for(int w=2;w<=4;++w){
     auto s=p.substr(0,w);sort(s.begin(),s.end());
     do{auto q=p.substr(w)+s;if(wt(p,q)==w)nexts[i][w].push_back(id.at(q));}
     while(next_permutation(s.begin(),s.end()));
   }
 }
}
array<bool,720> used{};
vector<int> ep;
set<tuple<int,int,int,vector<int>>> found; // attachment cost, seam excess, row count, owned entries
void walk(int e,int a,int w0,int m,int h,int j,int lim){
 auto before=ep.size();
 for(int l=1;l<=6;++l,e=tau[e]){
   int q=cls[e];
   if(used[q])break;
   used[q]=true;ep.push_back(e);
   int hh=h+6-l,c=m+a+j;
   if(hh+6*(a+j)>lim)continue;
   if(ep.size()<=size_t(5*c)&&ep.size()+4>=size_t(5*c)&&wt(ps[ie[e]],"1234560")==w0) found.emplace(a,j,m,ep);
   // G4/G5 and RX(0..8) <= 16; a single heavy seam cuts
   // the cyclic geometry into a chain of at most 2 holes (at most 9 rows).
   if(m<((j?10:17)-a))
     for(int n:nexts[ie[e]][3])walk(n,a,w0,m+1,hh,j,lim);
   if(m<10-a&&!j&&hh+6*(a+1)<=lim)
     for(int n:nexts[ie[e]][4])walk(n,a,w0,m+1,hh,1,lim);
 }
 while(ep.size()>before){used[cls[ep.back()]]=false;ep.pop_back();}
}
long long counts[4][10]={};
set<vector<int>> dear[4];
void plain(int e,int m,int h,int limit){
 auto before=ep.size();
 for(int l=1;l<=6;l++,e=tau[e]){
   int q=cls[e];
   if(used[q])break;
   used[q]=true;ep.push_back(e);
   int hh=h+6-l;
   if(hh>3)continue;
   counts[hh][m]++;
   if(m>=6+hh)dear[hh].insert(ep);
   if(m<limit)
     for(int n:nexts[ie[e]][3])plain(n,m+1,hh,limit);
 }
 while(ep.size()>before){used[cls[ep.back()]]=false;ep.pop_back();}
}
int main(int argc,char** argv){
 if(argc==2&&(string(argv[1])=="--dear"||string(argv[1])=="--dear-entries")){
   prep();plain(0,1,0,9);
   const long long d[4][10]={
    {0,1,1,1,1,1,0,0,0,0},
    {0,1,2,2,2,2,0,0,0,0},
    {0,1,9,7,7,8,6,3,2,1},
    {0,1,14,25,26,29,28,15,6,3}};
   for(int h=0;h<=3;h++)for(int m=1;m<=9;m++)assert(counts[h][m]==d[h][m]);
   for(int h=0;h<=3;h++)for(const auto &es:dear[h]){
     // 6*m-h equals owned class count; g=1 and q=0 cost m+2.
     int m=(int(es.size())+h)/6;
     cout<<m+2;
     if(string(argv[1])=="--dear-entries")for(int e:es)cout<<" "<<ps[e];
     else cout<<" "<<h+12<<" "<<5*(m+2)-es.size()<<" "<<es.size();
     cout<<"\n";
   }
   return 0;
 }
 bool entries = argc==2 && string(argv[1])=="--entries";
 if(argc!=1 && !entries)return 2;
 prep();used[0]=true;
 for(int a=0;a<=1;++a)for(int w1=2;w1<=2+a;++w1)
   for(int p:nexts[0][w1])walk(p,a,4+a-w1,1,0,0,15);
 map<tuple<int,int,int,int>,int> freq;
 for(const auto& [a,j,m,e]:found){
    int c=m+a+j,b=e.size(),w=6*c-b,v=b-5*c;
    ++freq[{w,c,b,v}];
    if(entries){cout<<c;for(int p:e)cout<<" "<<ps[p];cout<<"\n";}
 }
 const map<tuple<int,int,int,int>,int> expected={
   {{1,1,5,0},1},{{7,6,29,-1},6},{{13,11,53,-2},81},{{15,13,63,-2},16}
 };
 assert(freq==expected);
 if(entries)return 0;
 for(auto [t,n]:freq){auto[w,c,b,v]=t;cout<<w<<" "<<c<<" "<<b<<" "<<v<<" "<<n<<"\n";}
}
