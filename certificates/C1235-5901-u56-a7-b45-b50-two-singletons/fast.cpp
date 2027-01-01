#include "u24-geometry.hpp"
#include <sys/mman.h>
#include <fcntl.h>
#include <sys/stat.h>
#include <unistd.h>
using namespace u24;
struct Word{int rank,off,d,e,q;string w;};
array<int,N> qm,bm;
Mask literal(const Word&r,int s){int p=s;Mask m{};add(m,cls[p]);auto put=[&](){require(!contains(m,cls[p]),"repeat");add(m,cls[p]);};for(char c:r.w){if(c=='A'){p=A[Right][p];put();}else if(c=='B'){p=bm[p];put();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];put();}}}require(sizeOf(m)==30+11*r.d-6*r.e+5*r.q,"size");return m;}
struct Budget{};uint64_t nodes,pairs;int asize;const uint64_t LIMIT=2000000;
bool pack(const vector<Mask>& v,int left){
 if(++nodes>LIMIT)throw Budget{};
 if(left==0)return true;if(int(v.size())<left)return false;Mask u{};for(auto&x:v)u=mergeMasks(u,x);if(sizeOf(u)<asize*left)return false;
 if(left==1)return true;
 for(size_t i=0;i+left<=v.size();++i){vector<Mask> next;for(size_t j=i+1;j<v.size();++j)if(disjoint(v[i],v[j]))next.push_back(v[j]);if(pack(next,left-1))return true;}return false;
}
int main(int argc,char**argv){
 require(argc==5,"shapes cases A");int a=stoi(argv[3]);int m=stoi(argv[4]);require(m==1||m==2,"multiplicity");require(a==7||a==9,"A rank");int af=a==7?16123695:15293570;asize=a==7?52:74;geometry();
 array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;for(int i=0;i<N;++i){auto t=states[i];qm[i]=ids[code({t[1],t[2],t[3],t[4],t[5],t[6],t[0]})];bm[i]=ids[code({t[2],t[3],t[4],t[5],t[1],t[6],t[0]})];}
 map<int,Word> words;{ifstream f(argv[1]);string h;getline(f,h);Word r;while(f>>r.rank>>r.off>>r.d>>r.e>>r.q>>r.w){require(words.emplace(r.off,r).second,"duplicate word");}require(f.eof(),"words");}
 auto place=[&](const Word&r){vector<Mask> rel;auto m=literal(r,0);for(int s=0;s<N;++s){Mask v{};for(int c=0;c<C;++c)if(contains(m,c))add(v,normalize[s][c]);require(sizeOf(v)==sizeOf(m),"normalize");rel.push_back(v);}sort(rel.begin(),rel.end());rel.erase(unique(rel.begin(),rel.end()),rel.end());return rel;};
 require(sizeOf(literal(words.at(af),0))==asize,"A size");auto ar=place(words.at(af));
 ifstream f(argv[2]);string header;getline(f,header);map<array<int,3>,vector<pair<int,int>>> cases;int b,bo,c,co;while(f>>b>>bo>>c>>co){require(bo>=0&&bo<18150641&&co>=0&&co<18150641&&c>=b,"case");cases[{b,bo,c}].push_back({c,co});}require(f.eof(),"parse");
 cout<<"b_rank\tb_offset\tc_rank\tb_placements\tpair_checks\tdisjoint_pairs\tstatus\tpack_nodes\n";
 for(auto&[key,cs]:cases){auto[b,bo,cr]=key;auto br=place(words.at(bo));nodes=0;pairs=0;uint64_t disj=0;bool found=false,unknown=false;
  try{for(auto[c,co]:cs){const auto v=literal(words.at(co),0);for(auto&w:br){if(++pairs>500000000)throw Budget{};if(!disjoint(v,w))continue;++disj;auto used=mergeMasks(v,w);vector<Mask> av;for(auto&z:ar)if(disjoint(used,z))av.push_back(z);if(pack(av,m)){found=true;break;}}if(found)break;}}catch(Budget&){unknown=true;}
  cout<<b<<'\t'<<bo<<'\t'<<cr<<'\t'<<br.size()<<'\t'<<pairs<<'\t'<<disj<<'\t'<<(found?"possible":unknown?"unknown":"excluded")<<'\t'<<nodes<<endl;
 }

}
