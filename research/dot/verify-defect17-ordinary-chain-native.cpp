#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using namespace std;
using P=array<int,7>;
int enc(const P &p){int v=0;for(int x:p)v=7*v+x;return v;}
int main(int argc,char **argv){
 assert(argc==5);
 ifstream in(argv[1]);assert(in);
 int n,limit;string mode=argv[2];assert(mode=="window"||mode=="literal");
 limit=stoi(argv[3]);assert(limit>=0);
 in>>n;assert(n>=43&&n<=103);
 vector<int> cap(n);for(int &c:cap)in>>c;assert(in);
 vector<P> ps;vector<int> ids(823543,-1);
 P q{0,1,2,3,4,5,6};
 do{ids[enc(q)]=ps.size();ps.push_back(q);}while(next_permutation(q.begin(),q.end()));
 assert(ps.size()==5040);
 vector<array<int,6>> links(5040);
 vector<int> classes(5040),tau(5040),exit(5040);
 vector<string> str(5040);
 for(int i=0;i<5040;i++){
  auto p=ps[i];for(int j:p)str[i]+=char('0'+j);
  auto x=p;rotate(x.begin(),find(x.begin(),x.end(),0),x.end());
  classes[i]=ids[enc(x)];assert(classes[i]>=0&&classes[i]<720);
  x=p;rotate(x.begin(),x.begin()+1,x.begin()+6);tau[i]=ids[enc(x)];
  x=p;rotate(x.begin(),x.end()-1,x.end());exit[i]=ids[enc(x)];
  P y;copy(x.begin()+3,x.end(),y.begin());
  int at=0;
  for(int a=0;a<3;a++)for(int b=0;b<3;b++)if(a!=b){
   y[4]=x[a];y[5]=x[b];y[6]=x[3-a-b];links[i][at++]=ids[enc(y)];
  }
  assert(at==6);
 }
 ifstream ask(argv[4]);int N;ask>>N;assert(ask&&N>=1);
 for(int t=0;t<N;t++){
  int H,R;ask>>H>>R;
  assert(ask&&H>=0&&H<n&&R>=1&&R<=121&&R<=cap[H]);
  array<uint8_t,720> used{};
  array<int,122> hole{};
  vector<int> seq;seq.reserve(720);
  uint64_t visits=0,found=0;
  bool stopped=false;
  auto dfs=[&](auto &&self,int first,int h,int r)->void{
   visits++;
   const size_t mark=seq.size();
   for(int k=1,p=first;k<=6&&!stopped;k++,p=tau[p]){
    int c=classes[p];if(used[c])break;
    used[c]=1;seq.push_back(p);
    const int rest=h-6+k,left=R-r-1,prefix=H-rest;
    if(rest<0||rest>5*left||left>cap[rest])continue;
    if(mode=="window"){
     bool bad=false;
     for(int j=0;j<=r;j++)if(r+1-j>cap[prefix-hole[j]]){bad=true;break;}
     if(bad)continue;
    }
    if(!left){
     assert(seq.size()==size_t(6*R-H)&&!rest);found++;
     cout<<H<<" "<<R<<" "<<str[exit[p]]<<" "<<seq.size();
     for(int v:seq)cout<<" "<<str[v];
     cout<<"\n";
     if(limit&&found>=uint64_t(limit))stopped=true;
    }else{
     hole[r+1]=prefix;
     for(int q:links[p])if(!used[classes[q]]&&!stopped)self(self,q,rest,r+1);
    }
   }
   while(seq.size()>mark){used[classes[seq.back()]]=0;seq.pop_back();}
  };
  dfs(dfs,0,H,0);
  assert(seq.empty());
  cerr<<"QUERY "<<H<<" "<<R<<" "<<found<<" "<<visits<<" "<<(stopped?"BOUNDED":"COMPLETE")<<"\n";
 }
}
