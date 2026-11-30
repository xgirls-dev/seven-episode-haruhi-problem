#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;
using P=array<int,7>;
using Mask=array<uint64_t,12>;
int enc(const P&a){int v=0;for(int x:a)v=7*v+x;return v;}
P perm(const string&s){P a{};assert(s.size()==7);for(int j=0;j<7;j++)a[j]=s[j]-'0';return a;}
int cls(P a){rotate(a.begin(),find(a.begin(),a.end(),0),a.end());return enc(a);}
struct Hash{size_t operator()(const Mask&a)const{uint64_t x=14695981039346656037ull;for(uint64_t y:a)x=(x^y)*1099511628211ull;return x;}};
struct Template{int h,d;P end;vector<int> cs;};
struct Left{Mask m;vector<uint16_t> cs;int id,p;};
struct Right{int id,p;};
struct Run{int end;array<int,10> h;Mask m;};
template<class F> void each(const Mask&m,F f){for(int j=0;j<12;j++)for(uint64_t b=m[j];b;b&=b-1)f(64*j+countr_zero(b));}
int main(int argc,char**argv){
 if(argc!=6)throw runtime_error("usage: double-end grid zero-runs lo hi bits|literal");
 const int lo=stoi(argv[3]),hi=stoi(argv[4]);string mode=argv[5];const bool lit=mode=="literal";
 if(!lit&&mode!="bits")throw runtime_error("unknown mode");
 vector<P> ps,cs;P p{0,1,2,3,4,5,6};
 do{ps.push_back(p);if(!p[0])cs.push_back(p);}while(next_permutation(p.begin(),p.end()));
 vector<int> pr(823543,-1),cr(823543,-1);
 for(int i=0;i<5040;i++)pr[enc(ps[i])]=i;
 for(int i=0;i<720;i++)cr[enc(cs[i])]=i;
 vector<array<uint16_t,720>> cm(5040);
 for(int i=0;i<5040;i++)for(int j=0;j<720;j++){
  P a;for(int k=0;k<7;k++)a[k]=ps[i][cs[j][k]];cm[i][j]=cr[cls(a)];
 }
 ifstream grid(argv[1]);array<array<int,43>,11> cap;
 for(auto&r:cap)for(int&v:r)grid>>v;
 int n;grid>>n;assert(n==9766);
 vector<Template> ts;
 for(int i=0;i<n;i++){
  int h,d,k;string e;grid>>h>>d>>e>>k;assert(h%2==0&&0<=h&&h<=42&&k>0&&k<=720);
  Template t{h,d,perm(e),{}};
  for(int a=0;a<k;a++){string w;grid>>w;int c=cr[cls(perm(w))];assert(c>=0);t.cs.push_back(c);}
  if(d==7||d==5){assert(k==30+11*h-6*d);ts.push_back(std::move(t));}
 }
 assert(grid&&ts.size()==9763);
 ifstream src(argv[2],ios::binary);
 auto one=[&]()->uint32_t{array<unsigned char,4>a{};if(!src.read(reinterpret_cast<char*>(a.data()),4))throw runtime_error("truncated input");return uint32_t(a[0])|(uint32_t(a[1])<<8)|(uint32_t(a[2])<<16)|(uint32_t(a[3])<<24);};
 // The independent zero-run build stores its cap table then records of depths 0 through 10.
 for(int j=0;j<43;j++)assert(int32_t(one())==cap[0][j]);
 for(const auto&r:cap)for(int x:r)assert(int32_t(one())==x);
 vector<Run> mid;
 for(int k=0;k<=10;k++){
  const int nr=one();assert(nr>=0&&nr<1000000);
  for(int i=0;i<nr;i++){
   const int e=one(),np=one(),num=one();assert(np==k+1&&num>=0&&num<=720);
   array<int,11> h{};for(int j=0;j<np;j++)h[j]=one();
   for(int j=0;j<np;j++)assert(one()==0);
   Mask mask;for(auto&x:mask){x=one();x|=uint64_t(one())<<32;}
   int z=0;each(mask,[&](int c){assert(c<720);z++;});assert(z==num);
   if(k==9){assert(e>=0&&e<823543&&pr[e]>=0&&num==270+11*h[9]);Run a{pr[e],{},mask};copy_n(h.begin(),10,a.h.begin());mid.push_back(a);}
  }
 }
 assert(src.peek()==EOF&&mid.size()==4408&&0<=lo&&lo<=hi&&hi<=int(mid.size()));
 array<vector<Left>,43> left;
 array<unordered_map<Mask,Right,Hash>,43> right;
 P end{3,4,5,6,0,1,2},start{4,5,6,0,1,2,3};
 for(int j=0;j<int(ts.size());j++){
  const auto&t=ts[j];
  if(t.d==7)do{
   P lab;for(int k=0;k<7;k++)lab[t.end[k]]=end[k];
   const int q=pr[enc(lab)];Left l{{},{},j,pr[enc(end)]};if(lit)l.cs.reserve(t.cs.size());
   for(int c:t.cs){const int u=cm[q][c];l.m[u>>6]|=1ull<<(u&63);if(lit)l.cs.push_back(u);}
   left[t.h].push_back(std::move(l));
  }while(next_permutation(end.begin(),end.begin()+4));
  if(t.d==5)do{
   Mask m{};int q=pr[enc(start)];
   for(int c:t.cs){const int u=cm[q][c];m[u>>6]|=1ull<<(u&63);}
   right[t.h].emplace(m,Right{j,q});
  }while(next_permutation(start.begin()+3,start.end()));
 }
 uint64_t shapes=0,tries=0,disjoint=0,positive=0;
 const auto rem=[&](int q,const Mask& u){Mask x{};for(int a=0;a<720;a++)if(!((u[a>>6]>>(a&63))&1)){int b=cm[q][a];x[b>>6]|=1ull<<(b&63);}return x;};
 for(int r=lo;r<hi;r++){
  const auto& m=mid[r];P inv;for(int j=0;j<7;j++)inv[ps[m.end][j]]=j;int q=pr[enc(inv)];
  array<uint8_t,720> marks{};if(lit)each(m.m,[&](int c){marks[c]=1;});
  for(int hl=0;hl<=42;hl++){
   const int hr=42-m.h[9]-hl;if(hr<0||left[hl].empty()||right[hr].empty())continue;
   // Reverse the path when needed to put the shortfall-seven mark first.
   array<int,12> h{},d{};for(int j=1;j<=10;j++){h[j]=hl+m.h[j-1];d[j]=7;}h[11]=42;d[11]=12;
   bool ok=true;
   for(int a=0;a<11&&ok;a++)for(int b=a+1;b<=11;b++){int x=h[b]-h[a];if(x<0||x>42||5*(b-a)+2*x-d[b]+d[a]>cap[b-a-1][x]){ok=false;break;}}
   if(!ok)continue;
   shapes++;
   for(const auto& l:left[hl]){
    tries++;
    bool hit=false;
    if(lit){for(int c:l.cs)if(marks[c]){hit=true;break;}}
    else for(int j=0;j<12;j++)if(l.m[j]&m.m[j]){hit=true;break;}
    if(hit)continue;
    ++disjoint;
    Mask u,x{};
    if(lit){
     for(int c:l.cs)marks[c]=1;
     for(int a=0;a<720;a++)if(!marks[a]){int b=cm[q][a];x[b>>6]|=1ull<<(b&63);}
     for(int c:l.cs)marks[c]=0;
    }else{
     for(int j=0;j<12;j++)u[j]=m.m[j]|l.m[j];
     x=rem(q,u);
    }
    const auto z=right[hr].find(x);
    if(z!=right[hr].end()){
     ++positive;cout<<"FOUND "<<r<<" "<<hl<<" "<<hr<<" "<<l.id<<" "<<l.p<<" "<<z->second.id<<" "<<z->second.p<<"\n";
     return 0;
    }
   }
  }
 }
 cout<<lo<<" "<<hi<<" "<<shapes<<" "<<tries<<" "<<disjoint<<" "<<positive<<"\n";
}
