#include "u24-geometry.hpp"
using namespace u24;
struct Word {int rank,off,d,e,q; string w;};
Mask literal(const Word& b,const array<int,N>& qm,const array<int,N>& bm){
 int p=0;Mask m{};add(m,cls[p]);auto place=[&](){require(!contains(m,cls[p]),"literal repeat");add(m,cls[p]);};
 for(char c:b.w){if(c=='A'){p=A[Right][p];place();}else if(c=='B'){p=bm[p];place();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='9',"word alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];place();}}}
 require(sizeOf(m)==30+11*b.d-6*b.e+5*b.q,"literal mask cardinality");return m;
}
struct Budget{};uint64_t nodes=0,checks=0;
struct Type{int rank,left,start;};
bool pack(const map<int,vector<Mask>>& good,Mask used,vector<Type> types){
 if(++nodes>2000000)throw Budget{};
 int pick=-1;vector<int> best;
 for(int t=0;t<int(types.size());++t){auto v=types[t];if(!v.left)continue;auto& opts=good.at(v.rank);vector<int> avail;
  for(int i=v.start;i<int(opts.size());++i){if(++checks>200000000)throw Budget{};if(disjoint(used,opts[i]))avail.push_back(i);}
  if(int(avail.size())<v.left)return false;
  if(pick<0||avail.size()*types[pick].left<best.size()*v.left){pick=t;best.swap(avail);}
 }
 if(pick<0)return true;
 auto& opts=good.at(types[pick].rank);--types[pick].left;
 for(int i:best){auto next=types;next[pick].start=i+1;if(pack(good,mergeMasks(used,opts[i]),next))return true;}
 return false;
}
int main(int argc,char**argv){
 require(argc==3,"multi packing BANK CASES");
 map<int,vector<vector<Type>>> cases;set<int> cset;{ifstream f(argv[2]);string h;getline(f,h);int b,x,y,r1,r2,r3;while(f>>b>>x>>y>>r1>>r2>>r3){map<int,int> m;if(x)m[7]=x;if(y)m[8]=y;for(int r:{r1,r2,r3})if(r)m[r]++;vector<Type> v;int n=0;for(auto[r,c]:m){require(r==7||r==8||r>=b,"rank");v.push_back({r,c,0});cset.insert(r);n+=c;}require(n==5,"remaining count");cases[b].push_back(v);}require(f.eof()&&!cases.empty(),"case rows");}
 map<array<int,3>,int> profile;int d,e,q,r,c,n=0;string w;{ifstream f(argv[1]);while(f>>d>>e>>q>>r>>c>>w){require(r==0,"repeat");profile[{d,e,q}]++;++n;}require(f.eof()&&n==6016133,"bank count");}
 vector<pair<int,array<int,3>>> ranked;for(auto [k,v]:profile)ranked.push_back({v,k});sort(ranked.begin(),ranked.end());require(ranked.size()==863,"profile count");map<array<int,3>,int> rank;for(int i=0;i<863;++i)rank[ranked[i].second]=i+1;
 vector<Word> bb,cc;{ifstream f(argv[1]);int off=0;while(f>>d>>e>>q>>r>>c>>w){int z=rank.at({d,e,q});if(cases.contains(z))bb.push_back({z,off,d,e,q,w});if(cset.contains(z))cc.push_back({z,off,d,e,q,w});++off;}require(f.eof()&&off==n,"second read count");}
 geometry();array<int,N> qm,bm;array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;for(int i=0;i<N;++i){auto x=states[i];qm[i]=ids[code({x[1],x[2],x[3],x[4],x[5],x[6],x[0]})];bm[i]=ids[code({x[2],x[3],x[4],x[5],x[1],x[6],x[0]})];}
 map<int,vector<Mask>> cr;for(auto&c:cc)cr[c.rank].push_back(literal(c,qm,bm));static uint16_t inv[N][C];for(int s=0;s<N;++s){array<bool,C> seen{};for(int x=0;x<C;++x){int y=normalize[s][x];require(y<C&&!seen[y],"normalize bijective");seen[y]=true;inv[s][y]=x;}}
 cout<<"b_rank\tb_offset\tcompatible_placements\tstatus\tnodes\tchecks\n";
 sort(bb.begin(),bb.end(),[](auto&a,auto&b){return tie(a.rank,a.off)<tie(b.rank,b.off);});
 for(auto&b:bb){auto m=literal(b,qm,bm);vector<Mask> br(N);for(int s=0;s<N;++s)for(int x=0;x<C;++x)if(contains(m,x))add(br[s],normalize[s][x]);
  map<int,vector<Mask>> good;uint64_t total=0;for(auto& cs:cases.at(b.rank))for(auto x:cs)if(!good.contains(x.rank)){auto& out=good[x.rank];for(auto& v:cr.at(x.rank))for(int s=0;s<N;++s)if(disjoint(br[s],v)){Mask r{};for(int k=0;k<C;++k)if(contains(v,k))add(r,inv[s][k]);require(sizeOf(r)==sizeOf(v)&&disjoint(r,m),"inverse relabel");out.push_back(r);}sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());total+=out.size();}
  nodes=checks=0;bool found=false,unknown=false;try{for(auto cs:cases.at(b.rank)){if(pack(good,m,cs)){found=true;break;}}}catch(Budget&){unknown=true;}
  cout<<b.rank<<'\t'<<b.off<<'\t'<<total<<'\t'<<(found?"possible":unknown?"unknown":"excluded")<<'\t'<<nodes<<'\t'<<checks<<endl;
 }
}
