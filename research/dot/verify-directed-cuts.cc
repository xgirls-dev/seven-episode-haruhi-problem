#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <random>
#include <set>
#include <string>
#include <vector>
using namespace std;

struct Move { int gain=0; vector<int> cuts, to; };
struct Answers { Move three,four,five; };
using Vec=vector<uint32_t>;
using Mat=vector<int8_t>;

Answers search(const Mat &d, int n){
 auto D=[&](int i,int j){return int(d[size_t(i)*n+j]);};
 Answers out;
 for(int i=0;i<n;++i)for(int j=0;j<n;++j)if(D(i,j)<0){
   auto test=[&](int k){
     int v=D(i,j)+D(j,k)+D(k,i);
     if(v<out.three.gain)out.three={v,{i,j,k},{j,k,i}};
   };
   if(i<j){for(int k=j+1;k<n;++k)test(k);for(int k=0;k<i;++k)test(k);}
   if(i>j)for(int k=j+1;k<i;++k)test(k);
 }
 // For row j, arg[j,k] minimizes symmetric exchange(j,l) over l>k.
 vector<uint16_t> arg(size_t(n)*n);
 auto X=[&](int i,int j){return D(i,j)+D(j,i);};
 for(int j=0;j<n;++j){
   int best=n-1;
   for(int k=n-2;k>j;--k){
     int l=k+1;
     if(X(j,l)<X(j,best))best=l;
     arg[size_t(j)*n+k]=best;
   }
 }
 for(int k=2;k<n-1;++k){
   int bestj=k-1,bestl=arg[size_t(bestj)*n+k];
   for(int i=k-2;i>=0;--i){
     int j=i+1,l=arg[size_t(j)*n+k];
     if(X(j,l)<X(bestj,bestl)){bestj=j;bestl=l;}
     int v=X(i,k)+X(bestj,bestl);
     if(v<out.four.gain)out.four={v,{i,bestj,k,bestl},{k,bestl,i,bestj}};
   }
 }
 // A valid five-cut assignment is even; a derangement on five is
 // either a 5-cycle or a (2,3) decomposition, the latter odd.
 // If at most one changed edge increases cost, put it at closure.
 vector<vector<int>> cheap(n);
 for(int i=0;i<n;++i)for(int j=0;j<n;++j)if(i!=j&&D(i,j)<=0)cheap[i].push_back(j);
 array<int,5> p;
 auto visit=[&](auto&& self,int len,int delta)->void{
   if(len==5){
     int v=delta+D(p[4],p[0]);
     if(v>=out.five.gain)return;
     array<int,5> cuts=p;
     sort(cuts.begin(),cuts.end());
     array<int,5> next{};
     for(int l=0;l<5;++l){
       int a=find(cuts.begin(),cuts.end(),p[l])-cuts.begin();
       int b=find(cuts.begin(),cuts.end(),p[(l+1)%5])-cuts.begin();
       next[a]=(b+1)%5;
     }
     int j=0,m=0;do{j=next[j];++m;}while(j!=0);
     if(m==5)out.five={v,{p.begin(),p.end()},{p[1],p[2],p[3],p[4],p[0]}};
     return;
   }
   for(int j:cheap[p[len-1]])if(find(p.begin(),p.begin()+len,j)==p.begin()+len){
     p[len]=j;self(self,len+1,delta+D(p[len-1],j));
   }
 };
 if(n>=5)for(int i=0;i<n;++i){p[0]=i;visit(visit,1,0);}
 return out;
}

// Test on arbitrary directed cost deltas, not just overlap costs.
// Enumerate all successor assignments and independently test one cycle.
int brute(const Mat &d,int n,int changes){
 vector<int> p(n);iota(p.begin(),p.end(),0);int best=0;
 do{
   int v=0,m=0,raised=0;
   for(int i=0;i<n;++i)if(p[i]!=i){++m;int w=d[size_t(i)*n+p[i]];v+=w;raised+=w>0;}
   if(m!=changes||v>=best||(changes==5&&raised>1))continue;
   int cur=0,k=0;
   do{cur=(p[cur]+1)%n;++k;}while(cur!=0);
   if(k==n)best=v;
 }while(next_permutation(p.begin(),p.end()));
 return best;
}

void selftest(){
 mt19937 r(7823);
 for(int n=3;n<=8;++n)for(int rep=0;rep<80;++rep){
   Mat d(size_t(n)*n);
   for(int i=0;i<n;++i)for(int j=0;j<n;++j)if(i!=j)d[size_t(i)*n+j]=int(r()%14)-6;
   auto a=search(d,n);
   assert(a.three.gain==brute(d,n,3));
   assert(a.four.gain==brute(d,n,4));
   assert(a.five.gain==brute(d,n,5));
 }
}

int wt(uint32_t p,uint32_t q){
 if(!p||!q||p==q)return 0;
 for(int t=1;t<7;++t){
   int b=3*(7-t);
   if((p&((1u<<b)-1))==(q>>(3*t)))return t;
 }
 return 7;
}

Vec windows(const string& word){
 Vec p{0};
 for(size_t i=0;i+7<=word.size();++i){
   int mask=0;uint32_t v=0;
   for(size_t j=i;j<i+7;++j){
     int a=word[j]-'0';assert(1<=a&&a<=7);
     mask|=1<<a;v=(v<<3)|a;
   }
   if(mask==254)p.push_back(v);
 }
 assert(set<uint32_t>(p.begin(),p.end()).size()==5041);
 return p;
}

string spell(const Vec& p,const Move& m,int expect){
 const int n=p.size();
 vector<int> succ(n);
 for(int i=0;i<n;++i)succ[i]=(i+1)%n;
 for(size_t j=0;j<m.cuts.size();++j)succ[m.cuts[j]]=(m.to[j]+1)%n;
 string word;int prev=0,cur=succ[0],visits=0;
 while(cur){
   assert(++visits<n);
   int t=prev?wt(p[prev],p[cur]):7;
   for(int i=t-1;i>=0;--i)word += char('0'+((p[cur]>>(3*i))&7));
   prev=cur;cur=succ[cur];
 }
 assert(visits==n-1&&word.size()==size_t(expect));
 windows(word);return word;
}

int scan(const string& file,const Vec& p,int dropped){
 int n=p.size(), base=7;
 Mat d(size_t(n)*n);
 for(int i=0;i<n;++i){
   int old=wt(p[i],p[(i+1)%n]);base+=old;
   auto* row=d.data()+size_t(i)*n;
   for(int j=0;j<n;++j)row[j]=wt(p[i],p[(j+1)%n])-old;
 }
 auto a=search(d,n);
 cout<<file<<"\t"<<dropped<<"\t"<<n-1<<"\t"<<base<<"\t"<<a.three.gain<<"\t"<<a.four.gain<<"\t"<<a.five.gain<<"\n";
 array<const Move*,3> moves{&a.three,&a.four,&a.five};
 auto best=*min_element(moves.begin(),moves.end(),
                        [](const Move* x,const Move* y){return x->gain<y->gain;});
 int gain=best->gain;
 if(base+gain<5905){
   auto res=spell(p,*best,base+gain);
   cout<<"SHORTER "<<res.size()<<" "<<res<<"\n";return 1;
 }
 return 0;
}

int run(const string& file,bool drop){
 ifstream f(file);string word,extra;f>>word;assert(word.size()==5905&&!(f>>extra));
 Vec p=windows(word);
 if(scan(file,p,0))return 1;
 if(drop){
   for(size_t i=1;i<p.size();++i)
     if(count(p.begin(),p.end(),p[i])>1){
       Vec q=p;q.erase(q.begin()+i);
       if(scan(file,q,i))return 1;
     }
 }
 return 0;
}

int main(int argc,char**argv){
 selftest();
 bool drop = argc>1 && string(argv[1])=="--drop-one";
 if(argc<2+drop){cerr<<"usage: verify-directed-cuts [--drop-one] WORD.txt ...\n";return 2;}
 for(int i=1+drop;i<argc;++i)if(run(argv[i],drop))return 1;
 return 0;
}
