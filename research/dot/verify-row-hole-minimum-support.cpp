#include "row-hole-syndrome.hpp"
#include <chrono>
#include <iostream>
#include <map>
#include <set>
#include <vector>

int main(){
 using P=RowHoleSyndrome::P;
 using S=RowHoleSyndrome::S;
 std::vector<P> classes;
 P p{0,1,2,3,4,5,6};
 do{classes.push_back(p);}while(std::next_permutation(p.begin()+1,p.end()));
 std::vector<int> ids(823543,-1);
 for(int i=0;i<720;i++)ids[RowHoleSyndrome::enc(classes[i])]=i;
 RowHoleSyndrome q(classes,ids);
 std::map<std::pair<int,std::array<int,6>>,std::vector<int>> byDeletion;
 for(int c=0;c<720;c++)for(int a=0;a<7;a++){
  std::array<int,6> other{},norm{};int j=0;
  for(auto x:classes[c])if(x!=a)other[j++]=x;
  std::rotate_copy(other.begin(),std::min_element(other.begin(),other.end()),other.end(),norm.begin());
  byDeletion[{a,norm}].push_back(c);
 }
 std::set<std::array<int,6>> lines;
 for(auto& [which,l]:byDeletion){
  if(l.size()!=6)throw std::runtime_error("bad deletion line");
  std::array<int,6> row;
  std::copy(l.begin(),l.end(),row.begin());
  if(!lines.insert(row).second)throw std::runtime_error("duplicate deletion line");
 }
 if(lines.size()!=840)throw std::runtime_error("bad deletion line count");
 // A fixed linear bucketing map. Distinct actual syndromes that collide
 // are never discarded or treated as equal. Equality is tested in all
 // 227 independent quotient coordinates below.
 uint64_t state=0x1170fb97efbc1941ull;
 auto next=[&](){uint64_t v=(state+=0x9e3779b97f4a7c15ull);
  v=(v^(v>>30))*0xbf58476d1ce4e5b9ull;v=(v^(v>>27))*0x94d049bb133111ebull;return v^(v>>31);};
 std::array<uint64_t,227> rnd{};
 for(auto& x:rnd)x=next();
 std::array<uint64_t,720> h{};
 for(int i=0;i<720;i++)for(int w=0;w<4;w++)
  for(uint64_t z=q.v[i][w];z;z&=z-1)h[i]^=rnd[64*w+std::countr_zero(z)];
 struct T {uint64_t key;uint32_t leg;};
 const auto get=[](uint32_t x){return std::array<int,3>{int(x>>20),int(x>>10&1023),int(x&1023)};};
 std::vector<T> t;t.reserve(61949040);
 for(int i=0;i<720;i++)for(int j=i+1;j<720;j++)for(int k=j+1;k<720;k++)
  t.push_back({h[i]^h[j]^h[k],uint32_t((i<<20)|(j<<10)|k)});
 if(t.size()!=720ull*719*718/6)throw std::runtime_error("bad triples");
 std::cerr<<"generated "<<t.size()<<std::endl;
 std::sort(t.begin(),t.end(),[](const T&a,const T&b){return a.key<b.key;});
 std::cerr<<"sorted "<<t.size()<<std::endl;
 uint64_t hits=0,hashOnly=0;
 std::map<std::array<int,6>,int> codewords;
 auto sig=[&](const std::array<int,3>& a)->S{return q.xored(q.xored(q.v[a[0]],q.v[a[1]]),q.v[a[2]]);};
 for(size_t i=0,j=0;i<t.size();i=j){
  for(j=i+1;j<t.size()&&t[j].key==t[i].key;j++){}
  if(j==i+1)continue;
  for(size_t a=i;a<j;a++){
   const auto x=get(t[a].leg);const auto s=sig(x);
   for(size_t b=a+1;b<j;b++){
    const auto y=get(t[b].leg);
    if(s!=sig(y)){++hashOnly;continue;}
    ++hits;
    std::array<int,6> u;
    std::merge(x.begin(),x.end(),y.begin(),y.end(),u.begin());
    if(std::adjacent_find(u.begin(),u.end())!=u.end())throw std::runtime_error("shorter dependent support");
    ++codewords[u];
   }
  }
 }
 size_t other=0;
 for(const auto& [v,n]:codewords){
  if(n!=10)throw std::runtime_error("wrong number of triple partitions");
  if(!lines.contains(v))++other;
 }
 for(const auto& l:lines)if(!codewords.contains(l))throw std::runtime_error("missing full row");
 std::cout<<"triples "<<t.size()<<" equal_pairs "<<hits<<" short_codewords "<<codewords.size()
   <<" insertion_rows "<<lines.size()<<" other "<<other<<" hash_only "<<hashOnly<<std::endl;
}
