#include "u24-geometry.hpp"
#include <random>
#include <sstream>
using namespace u24;
array<array<int,6>,840> rings;
array<vector<int>,C> phases;
array<array<int,6>,64> table{};
void init(){
 geometry();array<bool,N> seen{};int n=0;
 for(int s=0;s<N;++s){phases[cls[s]].push_back(s);if(seen[s])continue;int t=s;for(int i=0;i<6;++i){require(!seen[t],"distinct O states");seen[t]=true;rings[n][i]=cls[t];t=O[Right][t];}require(t==s,"cycle");++n;}
 require(n==840,"ring count");for(auto& p:phases)require(p.size()==7,"phase count");
 // Exhaustively enumerate all contiguous segments, rather than growing
 // forward/backward from each free position.
 for(int b=0;b<64;++b)for(int j=0;j<6;++j)for(int l=1;l<=6;++l){
  unsigned s=0;for(int k=0;k<l;++k)s|=1u<<((j+k)%6);
  if((s&b)==s)for(int k=0;k<l;++k)table[b][(j+k)%6]=max(table[b][(j+k)%6],l);
 }
 for(int b=0;b<64;++b)for(int j=0;j<6;++j)for(int l=1;l<=6;++l){
  unsigned s=0;for(int k=0;k<l;++k)s|=1u<<((j+k)%6);
  if((s&b)!=s)continue;int w=0;for(int k=0;k<l;++k){int m=table[b][(j+k)%6];require(m>=l,"max segment");w+=60/m-10;}require(w<=10*(6-l),"dual strand inequality");
 }
}
array<int,C> viaRings(const Mask& mask){array<int,C> m{};for(auto&r:rings){int b=0;for(int i=0;i<6;++i)if(!contains(mask,r[i]))b|=1<<i;for(int i=0;i<6;++i)m[r[i]]=max(m[r[i]],table[b][i]);}return m;}
array<int,C> viaPhases(const Mask& mask){array<int,C> m{};for(int c=0;c<C;++c)if(!contains(mask,c))for(int start:phases[c]){int l=1,t=start;while(l<6){t=O[Right][t];if(contains(mask,cls[t]))break;++l;}t=start;while(l<6){t=O[Left][t];if(contains(mask,cls[t]))break;++l;}m[c]=max(m[c],l);}return m;}
int main(int argc,char**argv){
 require(argc==2,"bank path");init();mt19937 rng(20270102);
 for(int j=0;j<672;++j){Mask m{};for(int c=0;c<C;++c)if((rng()%720)<unsigned(j))add(m,c);require(viaRings(m)==viaPhases(m),"independent segment vectors");}
 // Every bank word's literal digit deficit and q endpoint accounting.
 ifstream f(argv[1]);int d,e,q,r,closure;string word;uint64_t n=0;
 while(f>>d>>e>>q>>r>>closure>>word){
  int missing=0,strands=0,merges=0,slots=0;
  for(char c:word){if('0'<=c&&c<='5'){int L=1+c-'0';missing+=6-L;slots+=L;++strands;}else{require(c=='A'||c=='B'||c=='q',"connector");merges+=c=='q';}}
  require(r==0&&missing==d&&merges==q&&strands==5+2*d-e+q&&slots-q==30+11*d-6*e+5*q,"word resources");++n;
 }
 require(f.eof()&&n==18150641,"bank rows");cout<<"840 ordered rings; all 64 patterns; 672 independent mask comparisons; "<<n<<" literal bank deficits audited.\n";
}
