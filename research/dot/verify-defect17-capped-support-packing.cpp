#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
using namespace std;
using Perm=array<int,7>;
using Mask=array<uint64_t,12>;
int encode(const Perm& p){int n=0;for(int x:p)n=7*n+x;return n;}
int cid(Perm p){rotate(p.begin(),find(p.begin(),p.end(),0),p.end());return encode(p);}
bool hit(const Mask&a,const Mask&b){for(int i=0;i<12;i++)if(a[i]&b[i])return true;return false;}
struct Type{int id,r,sz;vector<vector<int>> rows;vector<vector<Mask>> poses;};
int main(int argc,char**argv){
 if(argc!=6)throw runtime_error("usage: pack input from to budget bits|literal");
 ifstream f(argv[1]);int lo=stoi(argv[2]),hi=stoi(argv[3]);uint64_t budget=stoull(argv[4]);const bool literal=string(argv[5])=="literal";
 if(string(argv[5])!="bits"&&!literal)throw runtime_error("bad mode");
 int nt=0;f>>nt;if(!f||nt<1||nt>160)throw runtime_error("type count");
 vector<Perm> all,classes;Perm p{0,1,2,3,4,5,6};
 do{all.push_back(p);if(!p[0])classes.push_back(p);}while(next_permutation(p.begin(),p.end()));
 vector<int> ids(823543,-1);for(int i=0;i<720;i++)ids[encode(classes[i])]=i;
 vector<array<uint16_t,720>> map(5040);
 for(int t=0;t<5040;t++)for(int i=0;i<720;i++){Perm q;for(int j=0;j<7;j++)q[j]=all[t][classes[i][j]];map[t][i]=ids[cid(q)];}
 vector<Type>a(nt);
 for(auto& x:a){
  int s,h,r,n;f>>s>>h>>r>>n;if(!f||s<0||s>3||h<0||h>=64||n<=0||n>120)throw runtime_error("type data");
  x.id=s*64+h;x.r=r;x.sz=6*r-h;x.rows.resize(n);x.poses.resize(n);
  for(int i=0;i<n;i++){
   auto& row=x.rows[i];auto& pose=x.poses[i];row.resize(x.sz);pose.resize(5040);
   int prev=-1;for(int& z:row){
    string w;f>>w;if(w.size()!=7)throw runtime_error("class word");Perm u;
    for(int j=0;j<7;j++){u[j]=w[j]-'0';if(u[j]<0||u[j]>6)throw runtime_error("class letter");}
    z=ids[encode(u)];if(z<=prev)throw runtime_error("unordered circle");prev=z;
   }
   for(int t=0;t<5040;t++)for(int z:row){const int q=map[t][z];pose[t][q>>6]|=1ull<<(q&63);}
  }
 }
 int tests;f>>tests;if(!f||lo<0||lo>hi||hi>tests)throw runtime_error("shard range");
 for(int k=0;k<tests;k++){
  int W,n;f>>W>>n;vector<int> order(n);int sz=0;
  for(int& x:order){f>>x;if(x<0||x>=nt)throw runtime_error("type index");sz+=a[x].sz;}
  if(n<2||n>4||(W!=0&&(W<96||W>102||sz!=210+5*W)))throw runtime_error("case accounting");
  if(k<lo||k>=hi)continue;
  stable_sort(order.begin(),order.end(),[&](int x,int y){return a[x].sz>a[y].sz;});
  uint64_t checks=0,terminal=0;
  bool found=false,capped=false;array<uint8_t,720> marks{};
  auto walk=[&](auto&& self,int depth,const Mask& used)->void{
   if(depth==n){
    terminal++;found=true;return;
   }
   const auto& t=a[order[depth]];
   for(size_t r=0;r<t.rows.size();r++)for(int z=0;z<(depth?5040:1);z++){
    if(++checks>budget){capped=true;return;}
    const Mask& m=t.poses[r][z];
    if(literal){
     bool blocked=false;for(int v:t.rows[r])if(marks[map[z][v]]){blocked=true;break;}
     if(blocked)continue;
     for(int v:t.rows[r])marks[map[z][v]]=1;
    }else if(hit(used,m))continue;
    Mask u=used;for(int j=0;j<12;j++)u[j]|=m[j];
    self(self,depth+1,u);
    if(literal)for(int v:t.rows[r])marks[map[z][v]]=0;
    if(found||capped)return;
   }
  };
  walk(walk,0,Mask{});
  cout<<k<<" "<<W<<" "<<n<<" "<<checks<<" "<<terminal<<" "<<found<<" "<<capped<<endl;
 }
}
