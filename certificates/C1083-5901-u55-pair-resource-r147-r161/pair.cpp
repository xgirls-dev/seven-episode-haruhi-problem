#include "u24-geometry.hpp"
using namespace u24;
struct Word {int rank,off,d,e,q; string w;};
Mask literal(const Word& b,const array<int,N>& qm,const array<int,N>& bm){
 int p=0;Mask m{};add(m,cls[p]);auto place=[&](){require(!contains(m,cls[p]),"literal repeat");add(m,cls[p]);};
 for(char c:b.w){if(c=='A'){p=A[Right][p];place();}else if(c=='B'){p=bm[p];place();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='9',"word alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];place();}}}
 require(sizeOf(m)==30+11*b.d-6*b.e+5*b.q,"literal mask cardinality");return m;
}
int main(int argc,char**argv){
 require(argc==5,"pair BANK A_LO A_HI B_RANKS");
 int al=stoi(argv[2]),ah=stoi(argv[3]);set<int> bs;{ifstream f(argv[4]);int r;while(f>>r)bs.insert(r);require(f.eof()&&!bs.empty(),"B ranks");}
 map<array<int,3>,int> profile;int d,e,q,r,c,n=0;string w;{ifstream f(argv[1]);while(f>>d>>e>>q>>r>>c>>w){require(r==0,"repeat");profile[{d,e,q}]++;++n;}require(f.eof()&&n==6016133,"bank count");}
 vector<pair<int,array<int,3>>> ranked;for(auto [k,v]:profile)ranked.push_back({v,k});sort(ranked.begin(),ranked.end());require(ranked.size()==863,"profile count");map<array<int,3>,int> rank;for(int i=0;i<863;++i)rank[ranked[i].second]=i+1;
 vector<Word> aa,bb;{ifstream f(argv[1]);int off=0;while(f>>d>>e>>q>>r>>c>>w){int z=rank.at({d,e,q});if(al<=z&&z<=ah)aa.push_back({z,off,d,e,q,w});if(bs.contains(z))bb.push_back({z,off,d,e,q,w});++off;}require(f.eof()&&off==n,"second read count");}
 require(!aa.empty()&&!bb.empty(),"word sets");
 geometry();array<int,N> qm,bm;array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
 vector<Mask> bmask;for(auto& b:bb)bmask.push_back(literal(b,qm,bm));
 cout<<"a_rank\ta_offset\tb_rank\tb_offset\tdisjoint_relabels\n";
 for(auto&a:aa){auto m=literal(a,qm,bm);vector<Mask> rel(N);for(int s=0;s<N;++s){for(int x=0;x<C;++x)if(contains(m,x))add(rel[s],normalize[s][x]);require(sizeOf(rel[s])==sizeOf(m),"normalization cardinality");}
 for(size_t j=0;j<bb.size();++j){int count=0;for(int s=0;s<N;++s)count+=disjoint(rel[s],bmask[j]);cout<<a.rank<<'\t'<<a.off<<'\t'<<bb[j].rank<<'\t'<<bb[j].off<<'\t'<<count<<'\n';}}
}
