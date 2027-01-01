#include "u24-geometry.hpp"
using namespace u24;
struct Word{int rank,off,d,e,q;string w;};
array<int,N> qm,bm;
Mask literal(const Word&r,int s){int p=s;Mask m{};add(m,cls[p]);auto put=[&](){require(!contains(m,cls[p]),"repeat");add(m,cls[p]);};for(char c:r.w){if(c=='A'){p=A[Right][p];put();}else if(c=='B'){p=bm[p];put();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];put();}}}require(sizeOf(m)==30+11*r.d-6*r.e+5*r.q,"size");return m;}
int main(int argc,char**argv){
 require(argc==3,"words witness");geometry();array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
 map<pair<int,int>,Word> words;
 {ifstream f(argv[1]);string h;getline(f,h);Word w;while(f>>w.rank>>w.off>>w.d>>w.e>>w.q>>w.w)require(words.emplace(make_pair(w.rank,w.off),w).second,"unique word");require(f.eof(),"word input");}
 auto anchor=literal(words.at({56,3317203}),0);require(sizeOf(anchor)==40,"anchor size");
 vector<int> ar;for(auto &[k,w]:words)if(k.first==56)ar.push_back(k.second);require(ar==vector<int>{3317203,4799158,8979859},"anchor census");
 const uint64_t den=1000000000ull;
 map<int,uint64_t> masses;array<uint64_t,C> load{};set<pair<int,Mask>> seen;
 ifstream f(argv[2]);string h;getline(f,h);int rank,k,off,st;uint64_t mass,n=0;
 while(f>>rank>>k>>mass>>off>>st){
  require(mass>0&&mass<=den&&0<=st&&st<N,"term");
  auto m=literal(words.at({rank,off}),st);require(disjoint(m,anchor),"anchor disjoint");require(seen.emplace(rank,m).second,"distinct mask per rank");
  masses[rank]+=mass;for(int c=0;c<C;++c)if(contains(m,c)){load[c]+=mass;require(load[c]<=den,"capacity");}
  ++n;
 }
 require(f.eof()&&n==352,"term census");
 map<int,uint64_t> expected{{56,den},{62,den},{64,den},{103,den},{531,den}};
 require(masses==expected,"exact rank multiplicities");
 auto peak=*max_element(load.begin(),load.end());require(peak==991803764ull,"peak exact");
 cout<<n<<" exact fractional terms, max class load "<<peak<<"/"<<den<<"; no integral packing or original closure claimed."<<endl;
}
