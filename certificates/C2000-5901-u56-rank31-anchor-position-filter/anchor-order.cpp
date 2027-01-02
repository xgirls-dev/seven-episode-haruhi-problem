#include <algorithm>
#include <array>
#include <cassert>
#include <fstream>
#include <iostream>
#include <map>
using namespace std;
map<pair<int,int>,array<int,3>> adj;
int POS=0;
bool can(const array<int,6>&t,int pat){
 array<int,6> p=t;
 do{
  if(p[POS]!=t[0]&&p[5-POS]!=t[0])continue;
  int bad=0,m=0,n=0;
  for(int i=0;i<5;++i){auto it=adj.find({p[i],p[i+1]});array<int,3> c=it==adj.end()?array<int,3>{1,1,1}:it->second;
   int alt=c[pat?1:2];if(!c[0]&&!alt){bad=1;break;}m+=!c[0];n+=alt;
  }
  if(!bad&&m<=(pat?2:1)&&n>=(pat?2:1))return true;
 }while(next_permutation(p.begin(),p.end()));
 return false;
}
int main(int argc,char**argv){assert(argc==4);POS=stoi(argv[3]);assert(POS>=0&&POS<=2);ifstream a(argv[1]),f(argv[2]);string h;getline(a,h);int l,r,x,y,z;while(a>>l>>r>>x>>y>>z)assert(adj.emplace(make_pair(l,r),array<int,3>{x,y,z}).second);assert(a.eof());array<int,6>t;array<int,4> n{};cout<<"r0\tr1\tr2\tr3\tr4\tr5\tp0\tp1\n";while(f>>t[0]>>t[1]>>t[2]>>t[3]>>t[4]>>t[5]){assert(is_sorted(t.begin(),t.end()));bool a=can(t,0),b=can(t,1);++n[2*a+b];if(!a||!b){for(int v:t)cout<<v<<'\t';cout<<a<<'\t'<<b<<'\n';}}assert(f.eof());cerr<<"counts both-fail,p0-fail,p1-fail,both-pass "<<n[0]<<' '<<n[1]<<' '<<n[2]<<' '<<n[3]<<'\n';}
