#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <fstream>
#include <cstdlib>
#include <cerrno>
#include <cstring>
#include <filesystem>
#include <fcntl.h>
#include <unistd.h>
#include <stdexcept>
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
 if(argc!=7)return 2;
 ifstream f(argv[1]);const string output=argv[2],mode=argv[3];
 if(!f||(mode!="bits"&&mode!="literal"))return 2;
 const bool literal=mode=="literal";const int maxDepth=stoi(argv[4]);
 const int debt=stoi(argv[5]),step=stoi(argv[6]);
 const bool typed=step<=0,countOnly=getenv("HARUHI_COUNT_ONLY")!=nullptr,compare=getenv("HARUHI_COMPARE_PACKED")!=nullptr;
 const int first=step==-6?2:1;
 const int second=step==-5?4:(step==-3||step==-6||step==-7)?3:2;
 const int m1=step==-9?3:(step==-4||step==-7)?2:1,m2=step==-8?2:1;
 if(maxDepth<1||maxDepth>10||debt<0||debt>5||step<-9||step==-1||step>5||(typed?debt!=m1*first+m2*second:debt%step))return 2;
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
 vector<Chain> cat;
 for(int g=0;g<n;g++){
  Chain row;int m;string exit;f>>row.h>>row.d>>exit>>m;
  row.exit=praw[enc(exit)];row.classes.resize(m);
  for(int& k:row.classes){string w;f>>w;Perm q;for(int a=0;a<7;a++)q[a]=w[a]-'0';k=craw[cls(q)];}
  if(row.h%2==0&&(typed?(row.d==0||row.d==first||row.d==second):(row.d==0||row.d==step)))cat.push_back(std::move(row));
 }
 assert(f&&(n==652||n==9766)&&!cat.empty());n=cat.size();
 vector<array<Mask,5040>> pose(n);
 for(int i=0;i<n;i++)for(int t=0;t<5040;t++)for(int c:cat[i].classes){int b=cm[t][c];pose[i][t][b>>6]|=1ull<<(b&63);}
 vector<array<int,24>> links(5040);
 for(int e=0;e<5040;e++){
  Perm p;const auto& q=ps[e];copy(q.begin()+4,q.end(),p.begin());copy(q.begin(),q.begin()+4,p.begin()+3);sort(p.begin()+3,p.end());
  int j=0;do{links[e][j++]=praw[enc(p)];}while(next_permutation(p.begin()+3,p.end()));assert(j==24);
 }
 array<uint64_t,11> census{},presumed{},pos{},endPos{};
 array<int,11> hh{},dd{};
 array<uint8_t,720> occupied{};
 bool writePhase=false;
 int fd=-1;
 array<vector<unsigned char>,11> buf;
 vector<unsigned char> comparison;
 auto bytes=[&](uint64_t offset,const vector<unsigned char>& a){
  size_t done=0;
  if(compare)comparison.resize(a.size());
  while(done<a.size()){
   const ssize_t n=compare?pread(fd,comparison.data()+done,a.size()-done,offset+done)
                          :pwrite(fd,a.data()+done,a.size()-done,offset+done);
   if(n<0&&errno==EINTR)continue;
   if(n<=0)throw runtime_error("packed I/O failure");
   done+=size_t(n);
  }
  if(compare&&memcmp(a.data(),comparison.data(),a.size()))throw runtime_error("packed independent replay mismatch");
 };
 auto put=[](vector<unsigned char>& a,int v){
  for(int i=0;i<4;i++)a.push_back((uint32_t(v)>>(8*i))&255);
 };
 auto flush=[&](int k){
  auto& a=buf[k];
  if(a.empty())return;
  if(pos[k]+a.size()>endPos[k])throw runtime_error("record count changed");
  bytes(pos[k],a);pos[k]+=a.size();a.clear();
 };
 auto good=[&](int k,int h,int d){
  if(h>42||d>debt)return false;
  for(int j=0;j<k;j++){int x=h-hh[j];if(5*(k-j)+2*x-(d-dd[j])>caps[k-j-1][x])return false;}
  return true;
 };
 auto go=[&](auto&&self,int k,int h,int d,int ix,const Mask&mask,int n1,int n2)->void{
  ++census[k];hh[k]=h;dd[k]=d;
  if(writePhase){
  auto& o=buf[k];const int nc=30*k+11*h-6*d;
  put(o,k?enc(ps[ix]):0);put(o,k+1);put(o,nc);
  for(int j=0;j<=k;j++)put(o,hh[j]);for(int j=0;j<=k;j++)put(o,dd[j]);
  Mask data;
  if(literal){data.fill(0);for(int j=0;j<720;j++)if(occupied[j])data[j>>6]|=1ull<<(j&63);}
  else data=mask;
  int count=0;
  for(uint64_t j:data){count+=std::popcount(j);put(o,uint32_t(j));put(o,uint32_t(j>>32));}
  assert(count==nc);
  if(o.size()>=(1u<<20))flush(k);
  }
  if(k==maxDepth)return;
  for(int j=0;j<n;j++){
   const auto&g=cat[j];if(!good(k+1,h+g.h,d+g.d))continue;
   if(typed&&((g.d==first&&n1>=m1)||(g.d==second&&n2>=m2)))continue;
   for(int a=0;a<(k?24:1);a++){
    int t=k?links[ix][a]:0, e=mul[t][g.exit];
    if(literal){
     bool bad=false;for(int c:g.classes)if(occupied[cm[t][c]]){bad=true;break;}if(bad)continue;
     for(int c:g.classes)occupied[cm[t][c]]=1;
     self(self,k+1,h+g.h,d+g.d,e,mask,n1+(g.d==first),n2+(g.d==second));
     for(int c:g.classes)occupied[cm[t][c]]=0;
    }else{
     const auto& m=pose[j][t];if(overlap(mask,m))continue;
     Mask u;for(int q=0;q<12;q++)u[q]=mask[q]|m[q];
     self(self,k+1,h+g.h,d+g.d,e,u,n1+(g.d==first),n2+(g.d==second));
    }
   }
  }
 };
 go(go,0,0,0,0,Mask{},0,0);
 const uint64_t base=4*(43+43*11);
 uint64_t size=base;
 for(int k=0;k<=10;k++){
  size+=4;pos[k]=size;
  size+=(12+8*(k+1)+96)*census[k];endPos[k]=size;
 }
 if(countOnly){
  for(auto n:census)cout<<n<<" ";cout<<endl;
  cout<<"bytes "<<size<<endl;
  return 0;
 }
 if(compare){
  if(filesystem::file_size(output)!=size)throw runtime_error("wrong packed input size");
  fd=open(output.c_str(),O_RDONLY);
 }else{
  const auto dir=filesystem::path(output).parent_path();
  if(filesystem::space(dir.empty()?filesystem::path("."):dir).available<size)throw runtime_error("insufficient scratch space for packed output");
  fd=open(output.c_str(),O_CREAT|O_EXCL|O_RDWR,0600);
 }
 if(fd<0||(!compare&&ftruncate(fd,size)))throw runtime_error("cannot prepare packed file");
 vector<unsigned char> header;
 for(int h=0;h<=42;h++)put(header,caps[0][h]);
 for(const auto&r:caps)for(int b:r)put(header,b);
 bytes(0,header);
 for(int k=0;k<=10;k++){header.clear();put(header,census[k]);bytes(pos[k]-4,header);}
 presumed=census;census.fill(0);writePhase=true;
 go(go,0,0,0,0,Mask{},0,0);
 for(int k=0;k<=10;k++){flush(k);if(pos[k]!=endPos[k]||census[k]!=presumed[k])throw runtime_error("packed output count mismatch");}
 if(close(fd))throw runtime_error("closing packed output failed");
 for(auto n:census)cout<<n<<" ";cout<<endl;
}
