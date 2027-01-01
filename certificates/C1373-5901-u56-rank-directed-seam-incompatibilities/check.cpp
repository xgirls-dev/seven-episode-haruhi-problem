#include "u24-geometry.hpp"
#include <functional>
using namespace u24;
struct Word {int rank,off,d,e,q;string w;Mask front,back;int end,inv;};
array<int,N> qm,bm;
array<int,117649> ids{};
uint16_t inverseClass[N][C];
vector<int> out[6][N],in[6][N];
int compose(int s,int t){State x;for(int i=0;i<7;++i)x[i]=states[s][states[t][i]];return ids[code(x)];}
int inverse(int s){State t;for(int i=0;i<7;++i)t[states[s][i]]=i;return ids[code(t)];}
pair<Mask,int> literal(const Word&w,int p){Mask m{};add(m,cls[p]);auto put=[&](){require(!contains(m,cls[p]),"repeat");add(m,cls[p]);};for(char c:w.w){if(c=='A'){p=A[Right][p];put();}else if(c=='B'){p=bm[p];put();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];put();}}}require(sizeOf(m)==30+11*w.d-6*w.e+5*w.q,"block size");return {m,p};}
Mask transform(const Mask&m,int s,bool inv){Mask x{};for(int i=0;i<12;++i){auto w=m[i];while(w){int c=64*i+countr_zero(w);require(c<C,"class");add(x,inv?normalize[s][c]:inverseClass[s][c]);w&=w-1;}}return x;}
bool bridgeOk(int s,int t,int j){auto a=states[s],b=states[t];for(int i=0;i<6-j;++i)if(b[i]!=a[j+i])return false;int stream[12];for(int i=0;i<6;++i)stream[i]=a[i];for(int i=0;i<j;++i)stream[6+i]=b[6-j+i];for(int k=1;k<j;++k){unsigned bits=0;for(int i=k;i<k+6;++i)bits|=1u<<stream[i];if(popcount(bits)==6)return false;}return true;}
int main(int argc,char**argv){
 require(argc==3,"words tuples");geometry();
 for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];for(int c=0;c<C;++c)inverseClass[i][normalize[i][c]]=c;}
 for(int j=3;j<=5;++j){
#ifdef LITERAL_ORACLE
  for(int s=0;s<N;++s)for(int t=0;t<N;++t)if(bridgeOk(s,t,j))out[j][s].push_back(t);
#else
  vector<int> rel;for(int t=0;t<N;++t)if(bridgeOk(0,t,j))rel.push_back(t);
  for(int s=0;s<N;++s){for(int t:rel)out[j][s].push_back(compose(s,t));sort(out[j][s].begin(),out[j][s].end());}
#endif
  for(int s=0;s<N;++s){require(out[j][s].size()==size_t(j==3?8:j==4?44:296),"bridge census");for(int t:out[j][s])in[j][t].push_back(s);}
  for(int t=0;t<N;++t)require(in[j][t].size()==size_t(j==3?8:j==4?44:296),"inverse bridge census");
 }
 map<int,vector<Word>> words;{ifstream f(argv[1]);string h;getline(f,h);Word w;while(f>>w.rank>>w.off>>w.d>>w.e>>w.q>>w.w){auto [m,e]=literal(w,0);w.front=m;w.end=e;w.inv=inverse(e);
#ifdef LITERAL_ORACLE
  auto back=literal(w,w.inv);require(back.second==0,"back identity");w.back=back.first;
#else
  w.back=transform(m,e,true);
#endif
  words[w.rank].push_back(w);}require(f.eof(),"words");}
 vector<pair<int,int>> pairs;{ifstream f(argv[2]);string h;getline(f,h);int a,b;while(f>>a>>b){require(a<=b,"pair order");pairs.emplace_back(a,b);}require(f.eof(),"pairs");}
 cout<<"r0\tr1\tdirection\tjoin\tmask_tests\tstatus"<<endl;
 const uint64_t cap=100000000ull;
 for(auto [a,b]:pairs)for(int direction=0;direction<(a==b?1:2);++direction)for(int j=3;j<=5;++j){
  int x=direction?b:a,y=direction?a:b;
  uint64_t tests=0;bool possible=false,capped=false;
  for(const auto&w:words.at(x)){
   for(int t:out[j][w.end]){
    if(contains(w.front,cls[t]))continue;
    Mask occupied=transform(w.front,t,true);
    for(const auto&v:words.at(y)){
      if(++tests>cap){capped=true;break;}
#ifdef LITERAL_ORACLE
      // A literal placement independently verifies every tested candidate mask.
      auto actual=literal(v,t).first;
      if(disjoint(w.front,actual)){possible=true;break;}
#else
      if(disjoint(occupied,v.front)){possible=true;break;}
#endif
    }
    if(possible||capped)break;
   }
   if(possible||capped)break;
  }
  cout<<a<<'\t'<<b<<'\t'<<direction<<'\t'<<j<<'\t'<<tests<<'\t'<<(possible?"possible":capped?"unknown":"excluded")<<endl;
 }
}
