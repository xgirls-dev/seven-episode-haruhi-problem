#pragma once
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <stdexcept>
#include <unordered_map>

struct RowHoleSyndrome {
 using P=std::array<int,7>;
 using Mask=std::array<uint64_t,12>;
 using S=std::array<uint64_t,4>;
 struct Hash {
  size_t operator()(const S& a)const{
   uint64_t h=0xcbf29ce484222325ull;
   for(auto x:a)h=(h^x)*0x100000001b3ull;
   return h;
  }
 };
 std::array<S,720> v{};
 std::unordered_map<S,int,Hash> one, two;
 static S xored(S a,const S& b){for(int w=0;w<4;w++)a[w]^=b[w];return a;}
 static bool bit(const Mask& a,int i){return (a[i>>6]>>(i&63))&1u;}
 static int enc(const P& p){int v=0;for(auto x:p)v=7*v+x;return v;}
 template<class C,class I> RowHoleSyndrome(const C& cls,const I& byClass) {
  std::array<Mask,720> piv{};
  std::array<bool,720> present{};
  int rows=0,rank=0;
  // Build each full line by insertions, independently of phase tables.
  for(int a=0;a<7;a++){
   std::array<int,6> p{};int r=0;
   for(int b=0;b<7;b++)if(b!=a)p[r++]=b;
   do{
    Mask m{};
    for(int j=0;j<6;j++){
     P q{},z{};int i=0,k=0;
     for(;i<7;i++)q[i]=i==j+1?a:p[k++];
     std::rotate_copy(q.begin(),std::find(q.begin(),q.end(),0),q.end(),z.begin());
     const int c=byClass[enc(z)];
     if(c<0||c>=720||cls[c]!=z||bit(m,c))throw std::runtime_error("bad insertion line");
     m[c>>6]|=1ull<<(c&63);
    }
    ++rows;
    for(int i=0;i<720;i++)if(bit(m,i)){
     if(!present[i]){present[i]=true;piv[i]=m;++rank;break;}
     for(int w=0;w<12;w++)m[w]^=piv[i][w];
    }
   }while(std::next_permutation(p.begin()+1,p.end()));
  }
  if(rows!=840||rank!=493)throw std::runtime_error("bad row incidence rank");
  std::array<int,720> freeId{};
  int free=0;for(int c=0;c<720;c++)if(!present[c])freeId[c]=free++;
  if(free!=227)throw std::runtime_error("bad quotient dimension");
  for(int c=719;c>=0;c--){
   if(!present[c])v[c][freeId[c]>>6]=1ull<<(freeId[c]&63);
   else for(int j=c+1;j<720;j++)if(bit(piv[c],j))v[c]=xored(v[c],v[j]);
  }
  one.reserve(720);two.reserve(258840);
  for(int i=0;i<720;i++){
   if(v[i]==S{}||!one.emplace(v[i],i).second)throw std::runtime_error("bad one-hole syndromes");
   for(int j=0;j<i;j++){
    const S s=xored(v[i],v[j]);
    if(s==S{}||!two.emplace(s,720*i+j).second)throw std::runtime_error("bad two-hole syndromes");
   }
  }
 }
 S complement(const Mask& occupied)const {
  S s{};
  for(int w=0;w<12;w++)for(uint64_t z=(w==11?0xffffull:~0ull)&~occupied[w];z;z&=z-1)s=xored(s,v[64*w+std::countr_zero(z)]);
  return s;
 }
 bool possible(const S& s,int h)const {
  if(h==0)return s==S{};
  if(h==1)return one.contains(s);
  if(h==2)return s==S{}||two.contains(s);
  return true;
 }
};
