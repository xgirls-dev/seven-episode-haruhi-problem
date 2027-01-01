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

int main(int argc,char**argv){
 require(argc==3,"words triples");geometry();array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
 map<int,vector<Word>> words;map<int,int> sz;
 {ifstream f(argv[1]);string h;getline(f,h);Word r;while(f>>r.rank>>r.off>>r.d>>r.e>>r.q>>r.w){words[r.rank].push_back(r);int z=sizeOf(literal(r,0));require(!sz.count(r.rank)||sz[r.rank]==z,"rank size");sz[r.rank]=z;}require(f.eof(),"words");}
 vector<array<int,3>> triples;{ifstream f(argv[2]);string h;getline(f,h);array<int,3> r;while(f>>r[0]>>r[1]>>r[2]){require(is_sorted(r.begin(),r.end()),"rank order");triples.push_back(r);}require(f.eof(),"triples");}
 cout<<"a_rank\tb_rank\tc_rank\ta_words\tb_words\tc_words\tpair_checks\tdisjoint_pairs\tthird_checks\tstatus"<<endl;
 for(auto t:triples){
  auto [a,b,c]=t;array<int,3> r=t;
  // Fix the rank with fewest words at identity; prefer a larger mask as the second.
  stable_sort(r.begin(),r.end(),[&](int i,int j){return words.at(i).size()<words.at(j).size();});
  if(sz.at(r[1])<sz.at(r[2]))swap(r[1],r[2]);
  auto rankMasks=[&](int z){vector<Mask> v;for(auto&w:words.at(z)){auto p=place(w);v.insert(v.end(),p.begin(),p.end());}sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());return v;};
  auto bs=rankMasks(r[1]),cs=rankMasks(r[2]);uint64_t pair=0,disj=0,third=0;bool possible=false,cap=false;
  const uint64_t limit=100000000;
  for(auto&w:words.at(r[0])){
   Mask am=literal(w,0);
   for(auto&bm:bs){++pair;if(!disjoint(am,bm))continue;++disj;Mask u=mergeMasks(am,bm);
    for(auto&cm:cs){if(++third>limit){cap=true;break;}if(disjoint(u,cm)){possible=true;break;}}
    if(possible||cap)break;
   }if(possible||cap)break;
  }
  cout<<a<<'\t'<<b<<'\t'<<c<<'\t'<<words.at(a).size()<<'\t'<<words.at(b).size()<<'\t'<<words.at(c).size()<<'\t'<<pair<<'\t'<<disj<<'\t'<<third<<'\t'<<(possible?"possible":cap?"unknown":"excluded")<<endl;
 }
}
