#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>
using namespace std;
using Perm=array<int,7>;
using Mask=array<uint64_t,12>;
int enc(const Perm& p){int n=0;for(int d:p)n=7*n+d;return n;}
int enc(const string& p){int n=0;for(char d:p)n=7*n+d-'0';return n;}
int cls(Perm p){rotate(p.begin(),find(p.begin(),p.end(),0),p.end());return enc(p);}
bool overlap(const Mask&a,const Mask&b){for(int i=0;i<12;i++)if(a[i]&b[i])return true;return false;}
struct Chain{int h,d,exit;vector<int> classes;};
struct Edge{uint16_t i,t;};
int main(int argc,char**argv){
 if(argc!=4)return 2;const int delta=stoi(argv[2]);const string mode=argv[3];if(delta<3||delta>5||(mode!="literal"&&mode!="bits"))return 2;const bool literal=mode=="literal";
 ifstream f(argv[1]);if(!f)return 2;
 int caps[11][43];for(auto&r:caps)for(auto&x:r)f>>x;
 vector<Perm> ps,cs;Perm p{0,1,2,3,4,5,6};do{ps.push_back(p);if(!p[0])cs.push_back(p);}while(next_permutation(p.begin(),p.end()));
 vector<int> praw(823543,-1),craw(823543,-1);
 for(int t=0;t<5040;t++)praw[enc(ps[t])]=t;
 for(int j=0;j<720;j++)craw[enc(cs[j])]=j;
 vector<array<uint16_t,720>> cm(5040);
 vector<array<uint16_t,5040>> mul(5040);
 for(int t=0;t<5040;t++){
  for(int r=0;r<5040;r++){
   Perm q;for(int a=0;a<7;a++)q[a]=ps[t][ps[r][a]];mul[t][r]=praw[enc(q)];
  }
  for(int r=0;r<720;r++){
   Perm q;for(int a=0;a<7;a++)q[a]=ps[t][cs[r][a]];cm[t][r]=craw[cls(q)];
  }
 }
 int n;f>>n;
 vector<Chain> cat(n);
 for(auto&g:cat){int m;string exit;f>>g.h>>g.d>>exit>>m;g.exit=praw[enc(exit)];g.classes.resize(m);
 for(int& k:g.classes){string w;f>>w;Perm q;for(int a=0;a<7;a++)q[a]=w[a]-'0';k=craw[cls(q)];}}
 assert(f&&n==(delta==3?198:delta==4?652:2307));
 vector<array<Mask,5040>> pose(n);
 for(int i=0;i<n;i++)for(int t=0;t<5040;t++)for(int c:cat[i].classes){int b=cm[t][c];pose[i][t][b>>6]|=1ull<<(b&63);}
 vector<array<int,2>> shapes;int shapeID[43][6];for(auto& row:shapeID)for(auto& x:row)x=-1;
 for(const auto& g:cat)if(shapeID[g.h][g.d]<0){shapeID[g.h][g.d]=shapes.size();shapes.push_back({g.h,g.d});}
 vector<vector<vector<Edge>>> joins(n,vector<vector<Edge>>(shapes.size()));
 for(int i=0;i<n;i++){
  const Perm e=ps[cat[i].exit];Perm q;
  copy(e.begin()+4,e.end(),q.begin());copy(e.begin(),e.begin()+4,q.begin()+3);sort(q.begin()+3,q.end());
  do{const int t=praw[enc(q)];for(int j=0;j<n;j++)if(!overlap(pose[i][0],pose[j][t]))joins[i][shapeID[cat[j].h][cat[j].d]].push_back({uint16_t(j),uint16_t(t)});}while(next_permutation(q.begin()+3,q.end()));
 }

 vector<array<int,24>> links(5040);
 for(int e=0;e<5040;e++){
  Perm p;const auto& q=ps[e];copy(q.begin()+4,q.end(),p.begin());copy(q.begin(),q.begin()+4,p.begin()+3);sort(p.begin()+3,p.end());
  int j=0;do{links[e][j++]=praw[enc(p)];}while(next_permutation(p.begin()+3,p.end()));assert(j==24);
 }
 // Independent literal search: filter by arithmetic only, then place in the absolute frame.
 vector<vector<vector<int>>> fit(103,vector<vector<int>>(delta+1));
 for(int h=0;h<=102;h++)for(int d=0;d<=delta;d++)for(int i=0;i<n;i++)
  if(cat[i].h<=h&&cat[i].d<=d)fit[h][d].push_back(i);
 const int entryClass=craw[cls(ps[0])];
 uint64_t visits=1;array<array<array<uint64_t,6>,103>,18> cells{};array<uint8_t,720> occupied{};
 auto go=[&](auto&&self,int k,int h,int d,int prev,int t,const Mask&mask)->void{
  ++visits;
  assert(k<=18&&h<=102&&d<=5);cells[k-1][h][d]++;
  if(literal){
   const int end=mul[t][cat[prev].exit];
   const int room=102-h-6*k;if(room<0)return;
   for(int p:links[end]){
    const auto& m=cm[p];if(occupied[m[entryClass]])continue;
    for(int i:fit[room][delta-d]){
     const auto& g=cat[i];bool bad=false;for(int c:g.classes)if(occupied[m[c]]){bad=true;break;}
     if(bad)continue;
     for(int c:g.classes)occupied[m[c]]=1;
     self(self,k+1,h+g.h,d+g.d,i,p,mask);
     for(int c:g.classes)occupied[m[c]]=0;
    }
   }
  }else for(size_t s=0;s<shapes.size();s++){
   const auto[gh,gd]=shapes[s];if(h+gh+6*k>102||d+gd>delta)continue;
   for(auto e:joins[prev][s]){
    int p=mul[t][e.t];const auto& m=pose[e.i][p];if(overlap(mask,m))continue;
    Mask u=mask;for(int j=0;j<12;j++)u[j]|=m[j];
    self(self,k+1,h+gh,d+gd,e.i,p,u);
   }
  }
 };
 for(int i=0;i<n;i++)if(cat[i].d<=delta){
  if(literal)for(int c:cat[i].classes)occupied[c]=1;
  go(go,1,cat[i].h,cat[i].d,i,0,pose[i][0]);
  if(literal)for(int c:cat[i].classes)occupied[c]=0;
 }
 map<string,uint64_t> hist;
 for(int k=1;k<=18;k++)for(int h=0;h<=102;h++)for(int d=0;d<=delta;d++)if(cells[k-1][h][d])
  hist[to_string(k)+":"+to_string(h)+":"+to_string(d)]=cells[k-1][h][d];
 cout<<visits<<" "<<hist.size()<<endl;uint32_t hash=2166136261;bool first=true;
 for(const auto&[k,v]:hist){string z=k+"="+to_string(v);if(!first)hash=(hash^10)*16777619;first=false;for(char c:z)hash=(hash^c)*16777619;cout<<z<<'\n';}
 cout<<hex<<hash<<endl;
}
