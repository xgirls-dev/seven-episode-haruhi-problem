#include "u24-geometry.hpp"
#include <random>
using namespace u24;
using R=std::array<int,6>;using Table=array<array<int,6>,64>;
vector<R> rightCycles,leftCycles;
Table a{},b{};
void init(){
 geometry();array<bool,N> seen{};for(int start=0;start<N;++start)if(!seen[start]){R r;int t=start;for(int j=0;j<6;++j){seen[t]=true;r[j]=cls[t];t=O[Right][t];}require(t==start,"rightCycles cycle");rightCycles.push_back(r);}
 for(int start=0;start<N;++start){int t=O[Left][start],lo=start;while(t!=start){lo=min(lo,t);t=O[Left][t];}if(lo!=start)continue;R r;t=start;for(int j=0;j<6;++j){r[j]=cls[t];t=O[Left][t];}require(t==start,"leftCycles cycle");leftCycles.push_back(r);}
 require(rightCycles.size()==840&&leftCycles.size()==840,"ring count");
 for(int p=0;p<64;++p)for(int j=0;j<6;++j)if(p>>j&1){int L=1;if(p==63)L=6;else {for(int k=1;k<6&&(p>>((j+k)%6)&1);++k)++L;for(int k=1;k<6&&(p>>((j+6-k)%6)&1);++k)++L;}a[p][j]=L;}
 for(int p=0;p<64;++p)for(int st=0;st<6;++st)for(int L=1;L<=6;++L){unsigned m=0;for(int k=0;k<L;++k)m|=1u<<((st+k)%6);if((m&p)==m)for(int k=0;k<L;++k)b[p][(st+k)%6]=max(b[p][(st+k)%6],L);}
 require(a==b,"independent segment tables");
}
array<int,C> derive(const Mask& occ,const vector<R>& rings,const Table& tab){
 array<int,C> best{},value{};for(auto&r:rings){int p=0;for(int j=0;j<6;++j)p|=int(!contains(occ,r[j]))<<j;for(int j=0;j<6;++j)best[r[j]]=max(best[r[j]],tab[p][j]);}
 for(int c=0;c<C;++c)if(!contains(occ,c)){require(best[c]>0,"free vertex");value[c]=60/best[c]-10;}
 vector<vector<int>> segments;array<vector<int>,C> incidence;
 auto segment=[&](const R&r,int st,int L){int index=segments.size();segments.emplace_back();for(int j=0;j<L;++j){int c=r[(st+j)%6];segments.back().push_back(c);incidence[c].push_back(index);}};
 for(auto&r:rings){
  int p=0;for(int j=0;j<6;++j)p|=int(!contains(occ,r[j]))<<j;
  if(p==63){segment(r,0,6);continue;}
  for(int j=0;j<6;++j)if((p>>j&1)&&!(p>>((j+5)%6)&1)){int L=1;while(L<6&&(p>>((j+L)%6)&1))++L;segment(r,j,L);}
 }
 vector<int> slack;for(auto&s:segments){int sum=0;for(int c:s)sum+=value[c];int residual=10*(6-int(s.size()))-sum;require(residual>=0,"initial feasibility");slack.push_back(residual);}
 for(int L=1;L<=6;++L)for(int c=0;c<C;++c)if(best[c]==L){
  require(incidence[c].size()==7,"seven run incidences");int inc=60;for(int i:incidence[c])inc=min(inc,slack[i]);require(inc>=0,"greedy nonnegative");value[c]+=inc;for(int i:incidence[c])slack[i]-=inc;
 }
 // Independently audit every contiguous free segment, not just maximal ones.
 for(auto&r:rings)for(int st=0;st<6;++st){int sum=0;for(int L=1;L<=6;++L){int c=r[(st+L-1)%6];if(contains(occ,c))break;sum+=value[c];require(sum<=10*(6-L),"dual segment capacity");}}
 return value;
}
int main(){init();mt19937 rng(20270102);uint64_t total=0;for(int j=0;j<720;++j){Mask m{};for(int c=0;c<C;++c)if((rng()%720)<unsigned(j))add(m,c);auto x=derive(m,rightCycles,a),y=derive(m,leftCycles,b);require(x==y,"rightCycles/leftCycles feasible dual vectors");for(int v:x)total+=v;}cout<<"840 rightCycles/leftCycles cycles; 64 patterns; 720 dual vectors agree; every free segment audited; checksum "<<total<<"\n";}
