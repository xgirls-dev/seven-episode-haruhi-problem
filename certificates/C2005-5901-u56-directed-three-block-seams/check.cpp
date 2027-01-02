#include "u24-geometry.hpp"
using namespace u24;
struct W{int r,off,d,e,q;string w;};
struct Shape{Mask mask;int end;};
array<int,N> qm,bm;
#ifdef FORWARD_ORACLE
uint16_t forwardClass[N][C];
#endif
array<int,117649> ids{};
int action(int s,int t){State x;for(int i=0;i<7;++i)x[i]=states[s][states[t][i]];return ids[code(x)];}
Shape literal(const W&w,int s){int p=s;Mask m{};add(m,cls[p]);auto put=[&]{require(!contains(m,cls[p]),"repeat");add(m,cls[p]);};for(char c:w.w){if(c=='A'){p=A[Right][p];put();}else if(c=='B'){p=bm[p];put();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q");}else{require('0'<=c&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];put();}}}require(sizeOf(m)==30+11*w.d-6*w.e+5*w.q,"size");return{m,p};}
int main(int argc,char**argv){
 require(argc==3,"words pairs");geometry();for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
#ifdef FORWARD_ORACLE
 for(int st=0;st<N;++st){
  require(action(st,O[Right][0])==O[Right][st],"O equivariance");
  require(action(st,A[Right][0])==A[Right][st],"A equivariance");
  require(action(st,bm[0])==bm[st],"B equivariance");
  require(action(st,qm[0])==qm[st],"q equivariance");
  for(int c=0;c<C;++c){forwardClass[st][c]=cls[action(st,c)];require(normalize[st][forwardClass[st][c]]==c,"inverse class action");}
 }
#endif
 array<vector<int>,7> rel;for(int j=3;j<=5;++j){
#ifdef LITERAL_ORACLE
  unsigned total=1;for(int i=0;i<j;++i)total*=7;
  for(unsigned n=0;n<total;++n){unsigned x=n;int w[12]{0,1,2,3,4,5};for(int k=0;k<j;++k){w[6+k]=x%7;x/=7;}if(!good(w+j))continue;bool ok=true;for(int k=1;k<j;++k)if(good(w+k)){ok=false;break;}if(!ok)continue;State t;copy_n(w+j,6,t.begin());unsigned mask=0;for(int k=0;k<6;++k)mask|=1u<<t[k];t[6]=countr_zero((~mask)&127);rel[j].push_back(ids[code(t)]);}
#else
 for(int t=0;t<N;++t){bool ok=true;for(int i=0;i<6-j;++i)if(states[t][i]!=j+i){ok=false;break;}if(!ok)continue;int stream[12]{0,1,2,3,4,5};for(int i=0;i<j;++i)stream[6+i]=states[t][6-j+i];for(int cut=1;cut<j;++cut)if(good(stream+cut)){ok=false;break;}if(ok)rel[j].push_back(t);}
#endif
 sort(rel[j].begin(),rel[j].end());require(rel[j].size()==size_t(j==3?8:j==4?44:296),"join census");}
 map<int,vector<W>> words;map<int,vector<Shape>> shapes;{ifstream f(argv[1]);string h;getline(f,h);W w;while(f>>w.r>>w.off>>w.d>>w.e>>w.q>>w.w){words[w.r].push_back(w);shapes[w.r].push_back(literal(w,0));}require(f.eof(),"words");}
 ifstream f(argv[2]);string h;getline(f,h);int a,b,c,j,k;
 cout<<"left\tmiddle\tright\tj\tk\tpossible"<<endl;
 auto norm=[](const Mask&m,int s){Mask n{};for(int u=0;u<12;++u)for(uint64_t v=m[u];v;v&=v-1)add(n,normalize[s][u*64+countr_zero(v)]);return n;};
#ifdef FORWARD_ORACLE
 auto placed=[](const Mask&m,int s){Mask n{};for(int u=0;u<12;++u)for(uint64_t v=m[u];v;v&=v-1)add(n,forwardClass[s][u*64+countr_zero(v)]);return n;};
#endif
 while(f>>a>>b>>c>>j>>k){
  require(3<=j&&j<=5&&3<=k&&k<=5&&j+k<=8,"seam scope");
  bool ok=false;uint64_t tests=0;
  for(const auto& l:shapes.at(a)){
   for(int x:rel[j]){
    int t=action(l.end,x);if(contains(l.mask,cls[t]))continue;
#ifndef LITERAL_ORACLE
    Mask n=norm(l.mask,t);
    for(const auto&m:shapes.at(b)){
     if(!disjoint(n,m.mask))continue;
     Mask unionMask=mergeMasks(n,m.mask);
     for(int y:rel[k]){
      int h=action(m.end,y);if(contains(unionMask,cls[h]))continue;
      Mask v=norm(unionMask,h);
      for(const auto&r:shapes.at(c)){++tests;if(disjoint(v,r.mask)){ok=true;break;}}
      if(ok)break;
     }
     if(ok)break;
    }
#else
    for(const auto&m:shapes.at(b)){
     Mask mm=placed(m.mask,t);if(!disjoint(l.mask,mm))continue;Mask unionMask=mergeMasks(l.mask,mm);
     int end=action(t,m.end);
     for(int y:rel[k]){
      int h=action(end,y);if(contains(unionMask,cls[h]))continue;
      for(const auto&r:shapes.at(c)){++tests;bool clear=true;for(int u=0;u<12&&clear;++u)for(uint64_t v=r.mask[u];v;v&=v-1)if(contains(unionMask,forwardClass[h][u*64+countr_zero(v)])){clear=false;break;}if(clear){ok=true;break;}}
      if(ok)break;
     }
     if(ok)break;
    }
#endif
    if(ok)break;
   }
   if(ok)break;
  }
  cout<<a<<'\t'<<b<<'\t'<<c<<'\t'<<j<<'\t'<<k<<'\t'<<int(ok)<<endl;
 }
 require(f.eof(),"triples");
}
