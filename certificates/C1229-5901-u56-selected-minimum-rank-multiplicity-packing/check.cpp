#include "u24-geometry.hpp"
using namespace u24;
struct Row{int rank,offset,d,e,q;string w;};
array<int,N> qm,bm;
Mask literal(const Row& r,int s){
 int p=s; Mask m{};add(m,cls[p]);auto put=[&](){require(!contains(m,cls[p]),"literal repeat");add(m,cls[p]);};
 for(char c:r.w){if(c=='A'){p=A[Right][p];put();}else if(c=='B'){p=bm[p];put();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q revisit");}else{require(c>='0'&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];put();}}}
 require(sizeOf(m)==30+11*r.d-6*r.e+5*r.q,"literal cardinality");return m;
}
struct Budget{};
uint64_t nodes;int aSize;
const uint64_t limit=200000;
bool pack(const vector<Mask>& v,int left){
 if(++nodes>limit)throw Budget{};
 if(left==0)return true;
 if(int(v.size())<left)return false;
 Mask u{};for(auto& x:v)u=mergeMasks(u,x);
 if(sizeOf(u)<aSize*left)return false;
 if(left==1)return !v.empty();
 for(size_t i=0;i+left<=v.size();++i){
  vector<Mask> next;next.reserve(v.size()-i-1);
  for(size_t j=i+1;j<v.size();++j)if(disjoint(v[i],v[j]))next.push_back(v[j]);
  if(pack(next,left-1))return true;
 }
 return false;
}
int main(int argc,char**argv){
 require(argc==3,"selected.tsv A-rank");geometry();array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
 vector<Row> aa;{ifstream f(argv[2]);Row a;while(f>>a.rank>>a.offset>>a.d>>a.e>>a.q>>a.w)aa.push_back(a);require(!aa.empty(),"A words");}int ar=aa.front().rank;aSize=30+11*aa.front().d-6*aa.front().e+5*aa.front().q;vector<Mask> rel;
 for(auto&a:aa){require(a.rank==ar&&30+11*a.d-6*a.e+5*a.q==aSize,"A profile");auto m=literal(a,0);for(int s=0;s<N;++s){Mask v{};for(int c=0;c<C;++c)if(contains(m,c))add(v,normalize[s][c]);require(sizeOf(v)==aSize,"relabeled cardinality");rel.push_back(v);}}
 sort(rel.begin(),rel.end());rel.erase(unique(rel.begin(),rel.end()),rel.end());
 cerr<<"A placements "<<rel.size()<<endl;
 ifstream f(argv[1]);string h;getline(f,h);Row r;size_t n=0;
 cout<<"rank\tkept_offset\tplacements\tunion_size\tstatus\tnodes\n";
 int minA;while(f>>r.rank>>r.offset>>r.d>>r.e>>r.q>>r.w>>minA){
  require(r.rank>ar&&minA>=1&&minA<=5,"B resource");auto b=literal(r,0);
  vector<Mask> available;Mask u{};for(auto&v:rel)if(disjoint(b,v)){available.push_back(v);u=mergeMasks(u,v);}
  nodes=0;string status;
  try{status=pack(available,minA)?"possible":"excluded";}catch(Budget&){status="unknown";}
  cout<<r.rank<<'\t'<<r.offset<<'\t'<<available.size()<<'\t'<<sizeOf(u)<<'\t'<<status<<'\t'<<nodes<<'\n';
  if(++n%5000==0)cerr<<"checked "<<n<<endl;
 }
 require(f.eof(),"input");
}
