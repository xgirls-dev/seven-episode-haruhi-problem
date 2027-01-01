#include "u24-geometry.hpp"
using namespace u24;
struct Word{int rank,off,d,e,q;string w;};
array<int,N> qm,bm;
Mask literal(const Word&r,int s){int p=s;Mask m{};add(m,cls[p]);auto put=[&](){require(!contains(m,cls[p]),"repeat");add(m,cls[p]);};for(char c:r.w){if(c=='A'){p=A[Right][p];put();}else if(c=='B'){p=bm[p];put();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];put();}}}require(sizeOf(m)==30+11*r.d-6*r.e+5*r.q,"size");return m;}
vector<Mask> place(const Word&r){
 vector<Mask> out;out.reserve(N);
#ifdef LITERAL_ORACLE
 for(int s=0;s<N;++s)out.push_back(literal(r,s));
#else
 auto m=literal(r,0);for(int s=0;s<N;++s){Mask v{};for(int c=0;c<C;++c)if(contains(m,c))add(v,normalize[s][c]);out.push_back(v);}
#endif
 sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());return out;
}
vector<int> ints(const string&s){vector<int> v;stringstream f(s);string t;while(getline(f,t,','))v.push_back(stoi(t));return v;}
struct Case{int b,c,d;string rs,rest;vector<int> rem;uint64_t tested=0;bool possible=false;};
int main(int argc,char**argv){
 require(argc==3,"words cases");geometry();array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
 map<int,vector<Word>> words;map<int,int> sz;
 {ifstream f(argv[1]);string h;getline(f,h);Word r;while(f>>r.rank>>r.off>>r.d>>r.e>>r.q>>r.w){words[r.rank].push_back(r);sz[r.rank]=sizeOf(literal(r,0));}require(f.eof(),"words");}
 vector<pair<int,int>> pairs;{ifstream f(argv[2]);string h;getline(f,h);int c,d;while(f>>c>>d){require(c<=d,"rank order");pairs.emplace_back(c,d);}require(f.eof(),"cases");}
 cout<<"c_rank\td_rank\tc_words\td_masks\tpair_checks\tdisjoint_pairs\tstatus\n";
 map<int,vector<Mask>> masks;
 for(auto[c,d]:pairs){
  auto it=masks.find(d);if(it==masks.end()){if(masks.size()>=8)masks.clear();vector<Mask> v;for(const auto&w:words.at(d)){auto pp=place(w);v.insert(v.end(),pp.begin(),pp.end());}sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());it=masks.emplace(d,move(v)).first;}
  uint64_t checks=0,disj=0;for(const auto&w:words.at(c)){auto cm=literal(w,0);for(const auto&dm:it->second){++checks;if(disjoint(cm,dm)){++disj;break;}}if(disj)break;}
  cout<<c<<'\t'<<d<<'\t'<<words.at(c).size()<<'\t'<<it->second.size()<<'\t'<<checks<<'\t'<<disj<<'\t'<<(disj?"possible":"excluded")<<'\n';
 }
}
