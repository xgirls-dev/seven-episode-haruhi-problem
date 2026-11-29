#define HARUHI_TAIL_HELPERS_ONLY
#include "verify-residual15-optimal-tail.cc"
vector<unsigned char> wtab(5040*5040);
inline int w(int a,int b){return wtab[a*5040+b];}
string spell_open(const vector<int>& y){
 string out=ps[y[0]]+ps[y[0]].substr(0,6);
 for(size_t i=1;i<y.size();++i){
  const auto& q=ps[y[i]];
  assert(out.substr(out.size()-7)==ps[ie[y[i-1]]]);
  int g=1;
  while(out.substr(out.size()-7+g)!=q.substr(0,7-g))++g;
  assert(g==w(y[i-1],y[i])&&g>=2);
  const size_t start=out.size()-7+g;
  out+=q.substr(7-g)+q.substr(0,6);
  for(int k=0;k<7;++k)assert(out.substr(start+k,7)==q.substr(k)+q.substr(0,k));
 }
 return out;
}
bool verified(const vector<int>& y,vector<int> alt){
 auto b=y,c=alt;
 sort(b.begin(),b.end());sort(c.begin(),c.end());
 assert(b==c);
 assert(spell_open(alt).size()<spell_open(y).size());
 return true;
}
// Both endpoints are free: there is no join before or after the kernel.
bool freecut(const vector<int>& y){
 const int n=y.size(),f=y.front(),l=y.back(),rotation=w(l,f);
 vector<int> e(n);
 for(int i=1;i<n;++i){
  e[i]=w(y[i-1],y[i]);
  if(e[i]>rotation){
   auto z=y; rotate(z.begin(),z.begin()+i,z.end());return verified(y,z);
  }
 }
 for(int i=1;i<n-1;++i){
  const int returnB=w(l,y[i]);
  for(int j=i+1;j<n;++j){
   int before=e[i]+e[j],toC=w(y[i-1],y[j]),toA=w(y[j-1],f);
   int mode=0;
   if(before>returnB+toC)mode=1;
   else if(before>toA+toC)mode=2;
   else if(before>returnB+toA)mode=3;
   if(mode){
    vector<int> z;
    auto part=[&](int a,int b){z.insert(z.end(),y.begin()+a,y.begin()+b);};
    if(mode==1){part(0,i);part(j,n);part(i,j);}
    if(mode==2){part(i,j);part(0,i);part(j,n);}
    if(mode==3){part(j,n);part(i,j);part(0,i);}
    return verified(y,z);
   }
  }
 }
 return false;
}
int unt[5040], H=6;
bool exact=false;
array<array<vector<int>,5>,5040> backward;
using Tallies=array<array<long long,40>,15>;
Tallies tot,live;
vector<int> rev,es;
long long checked=0, extra=0;
int max_calls=0;
bool strict(const vector<int>& y){
 const int n=y.size();
 Matrix a(n+1,vector<int>(n+1,INF));
 for(int p=0;p<n;++p){
   a[n][p]=a[p][n]=0;
   for(int q=0;q<n;++q)if(p!=q)a[p][q]=w(y[p],y[q])-2;
 }
 int budget=0;
 for(int p=1;p<n;++p)budget+=a[p-1][p];
 calls=0;
 const bool res=solve(a,budget-1);
 max_calls=max(max_calls,calls);
 if(!res)return false;
 vector<int> cand;
 for(int at=feasible_tour[n];at!=n;at=feasible_tour[at]){
  assert(at>=0&&at<n&&cand.size()<y.size());
  cand.push_back(y[at]);
 }
 return verified(y,cand);
}
void walk(int last,int m,int h){
 int included=0;
 for(int len=1,p=last;len<=6;++len,p=unt[p]){
  int cl=cls[p];if(used[cl])break;
  used[cl]=true;rev.push_back(p);++included;
  int hh=h+6-len;if(hh>H)continue;
  ++tot[hh][m];
  vector<int> y(rev.rbegin(),rev.rend());y.insert(y.end(),es.begin(),es.end());
  bool bad=freecut(y);
  if(exact&&m==5&&hh<=1&&!bad){
   ++checked;
   if(strict(y)){++extra;bad=true;}
  }
  if(!bad)++live[hh][m];
  for(int q:backward[p][3])if(!used[cls[q]])walk(q,m+1,hh);
 }
 while(included--){used[cls[rev.back()]]=false;rev.pop_back();}
}
#ifndef HARUHI_WHOLE_KERNEL_HELPERS_ONLY
int main(int argc,char**argv){
 if(argc>1&&string(argv[1])=="--exact")exact=true;
 else if(argc>1)return 2;
 if(exact)H=1;
 prep();plain(0,1,0,9);
 for(int p=0;p<5040;++p){
  unt[tau[p]]=p;
  for(int q:nexts[ie[p]][3])if(cls[p]!=cls[q])backward[q][3].push_back(p);
 }
 for(int a=0;a<5040;++a)for(int b=0;b<5040;++b)wtab[a*5040+b]=wt(ps[ie[a]],ps[b]);
 const long long zero_outer[]={24,24,48,46,24,46}, zero_live[]={22,22,45,44,22,44};
 int ti=0;
 for(int h=0;h<4;++h)for(auto suf:dear[h]){
  es=suf;tot={};live={};checked=extra=0;max_calls=0;
  for(int e:es)used[cls[e]]=true;
  for(int p=0;p<5040;++p)if(!used[cls[p]]&&w(p,es.front())==5)walk(p,1,0);
  for(int e:es)used[cls[e]]=false;
  assert(tot[0][5]==zero_outer[ti] && live[0][5]==zero_live[ti]);
  assert(tot[1][5]==2*zero_outer[ti] && live[1][5]==tot[1][5]);
  if(exact)assert(extra==0 && checked==zero_live[ti]+2*zero_outer[ti]);
  ++ti;
  cout<<ps[ie[es.back()]];
  if(exact)cout<<" residual exact tests "<<checked<<" extra shorter "<<extra<<" max nodes "<<max_calls;
  cout<<endl;
  for(int k=0;k<=H;++k){
   int old=39,cap=39;
   while(old&&!tot[k][old])--old;
   while(cap&&!live[k][cap])--cap;
   const int cap_expected[]={5,5,9,9,13,13,16};
   assert(old==cap_expected[k] && cap==cap_expected[k]);
   cout<<k<<" "<<old<<":"<<tot[k][old]<<" "<<cap<<":"<<live[k][cap]<<endl;
  }
 }
}
#endif
