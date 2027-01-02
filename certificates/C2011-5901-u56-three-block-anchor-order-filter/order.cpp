#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
using namespace std;
map<pair<int,int>,array<int,3>> adj;
map<array<int,5>,bool> tri;
int POS=-1;
bool can(const array<int,6>&t,int pat){
 array<int,6> p=t;array<int,5> seam=pat?array<int,5>{3,3,3,4,4}:array<int,5>{3,3,3,3,5};
 do{
  if(POS>=0&&p[POS]!=t[0]&&p[5-POS]!=t[0])continue;
  array<array<int,3>,5> edge;
  for(int i=0;i<5;++i){auto it=adj.find({p[i],p[i+1]});edge[i]=it==adj.end()?array<int,3>{1,1,1}:it->second;}
  int must=0,canAlt=0,alt=pat?4:5;bool impossible=false;
  for(auto e:edge){if(!e[0]&&!e[alt-3]){impossible=true;break;}must+=!e[0];canAlt+=e[alt-3];}
  if(impossible||must>(pat?2:1)||canAlt<(pat?2:1))continue;
  auto j=seam;
  do{
   bool ok=true;for(int i=0;i<5;++i)if(!edge[i][j[i]-3]){ok=false;break;}
   if(!ok)continue;
   for(int i=0;i<4;++i){auto it=tri.find({p[i],p[i+1],p[i+2],j[i],j[i+1]});if(it!=tri.end()&&!it->second){ok=false;break;}}
   if(ok)return true;
  }while(next_permutation(j.begin(),j.end()));
 }while(next_permutation(p.begin(),p.end()));
 return false;
}
int main(int argc,char**argv){assert(argc==5);POS=stoi(argv[4]);assert(-1<=POS&&POS<=2);ifstream a(argv[1]),b(argv[2]),f(argv[3]);string h;getline(a,h);int l,r,x,y,z;while(a>>l>>r>>x>>y>>z)assert(adj.emplace(make_pair(l,r),array<int,3>{x,y,z}).second);assert(a.eof());getline(b,h);int c,j,k,v;while(b>>l>>r>>c>>j>>k>>v)assert(tri.emplace(array<int,5>{l,r,c,j,k},bool(v)).second);assert(b.eof());array<int,6>t;array<int,4> n{};cout<<"r0\tr1\tr2\tr3\tr4\tr5\tp0\tp1\n";while(f>>t[0]>>t[1]>>t[2]>>t[3]>>t[4]>>t[5]){assert(is_sorted(t.begin(),t.end()));bool a=can(t,0),b=can(t,1);++n[2*a+b];if(!a||!b){for(int v:t)cout<<v<<'\t';cout<<a<<'\t'<<b<<'\n';}}assert(f.eof());cerr<<"counts both-fail,p0-fail,p1-fail,both-pass "<<n[0]<<' '<<n[1]<<' '<<n[2]<<' '<<n[3]<<'\n';}
