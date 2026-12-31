#include "u24-geometry.hpp"
using namespace u24;
struct Word {int rank,off,d,e,q; string w;};
Mask literal(const Word& b,const array<int,N>& qm,const array<int,N>& bm){
 int p=0;Mask m{};add(m,cls[p]);auto place=[&](){require(!contains(m,cls[p]),"literal repeat");add(m,cls[p]);};
 for(char c:b.w){if(c=='A'){p=A[Right][p];place();}else if(c=='B'){p=bm[p];place();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='9',"word alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];place();}}}
 require(sizeOf(m)==30+11*b.d-6*b.e+5*b.q,"literal mask cardinality");return m;
}

struct Budget{};
uint64_t nodes=0,limit=2000000;
bool pack(const array<vector<Mask>,2>& opts,Mask used, array<int,2> left,array<int,2> start){
 if(++nodes>limit)throw Budget{};
 if(left[0]+left[1]==0)return true;
 array<vector<int>,2> avail;
 for(int t=0;t<2;++t)if(left[t]){
  for(int i=start[t];i<int(opts[t].size());++i)if(disjoint(used,opts[t][i]))avail[t].push_back(i);
  if(int(avail[t].size())<left[t])return false;
 }
 int t=left[0]&&(!left[1]||avail[0].size()*left[1]<=avail[1].size()*left[0])?0:1;
 --left[t];
 for(int i:avail[t]){
  auto st=start;st[t]=i+1;
  if(pack(opts,mergeMasks(used,opts[t][i]),left,st))return true;
 }
 return false;
}
int main(int argc,char**argv){
 require(argc==3,"six-two packing BANK CASES");
 struct Case{int x,y,c,d;};map<int,vector<Case>> cases;set<int> cset;{ifstream f(argv[2]);string h;getline(f,h);int b,x,y,c,d;while(f>>b>>x>>y>>c>>d){require(b>=9&&c>=b&&x>=0&&y>=0&&((x+y==4&&d==0)||(x+y==3&&d>=c)),"case bounds");cases[b].push_back({x,y,c,d});cset.insert(c);if(d)cset.insert(d);}require(f.eof()&&!cases.empty(),"case rows");}
 map<array<int,3>,int> profile;int d,e,q,r,c,n=0;string w;{ifstream f(argv[1]);while(f>>d>>e>>q>>r>>c>>w){require(r==0,"repeat");profile[{d,e,q}]++;++n;}require(f.eof()&&n==6016133,"bank count");}
 vector<pair<int,array<int,3>>> ranked;for(auto [k,v]:profile)ranked.push_back({v,k});sort(ranked.begin(),ranked.end());require(ranked.size()==863,"profile count");map<array<int,3>,int> rank;for(int i=0;i<863;++i)rank[ranked[i].second]=i+1;
 vector<Word> aa,bb,cc;{ifstream f(argv[1]);int off=0;while(f>>d>>e>>q>>r>>c>>w){int z=rank.at({d,e,q});if(z==7||z==8)aa.push_back({z,off,d,e,q,w});if(cases.contains(z))bb.push_back({z,off,d,e,q,w});if(cset.contains(z))cc.push_back({z,off,d,e,q,w});++off;}require(f.eof()&&off==n,"second read count");}
 require(aa.size()==2&&!bb.empty()&&!cc.empty(),"word sets");sort(aa.begin(),aa.end(),[](auto&a,auto&b){return a.rank<b.rank;});
 geometry();array<int,N> qm,bm;array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;for(int i=0;i<N;++i){auto x=states[i];qm[i]=ids[code({x[1],x[2],x[3],x[4],x[5],x[6],x[0]})];bm[i]=ids[code({x[2],x[3],x[4],x[5],x[1],x[6],x[0]})];}
 auto placements=[&](const Word& a){vector<Mask> rel;auto m=literal(a,qm,bm);for(int s=0;s<N;++s){Mask v{};for(int x=0;x<C;++x)if(contains(m,x))add(v,normalize[s][x]);require(sizeOf(v)==sizeOf(m),"normalization");rel.push_back(v);}sort(rel.begin(),rel.end());rel.erase(unique(rel.begin(),rel.end()),rel.end());return rel;};
 array<vector<Mask>,2> ar{placements(aa[0]),placements(aa[1])};map<int,vector<Mask>> cr;for(auto&c:cc)cr[c.rank].push_back(literal(c,qm,bm));
 static uint16_t inv[N][C];for(int s=0;s<N;++s){array<bool,C> seen{};for(int x=0;x<C;++x){int y=normalize[s][x];require(y<C&&!seen[y],"normalize bijective");seen[y]=true;inv[s][y]=x;}}
 cout<<"b_rank\tb_offset\tshape_pair_checks\tdisjoint_shape_pairs\tstatus\tpack_nodes\n";sort(bb.begin(),bb.end(),[](const auto&a,const auto&b){return tie(a.rank,a.off)<tie(b.rank,b.off);});
 for(auto&b:bb){auto bm0=literal(b,qm,bm);map<int,vector<Mask>> good;array<vector<Mask>,2> av;for(int t=0;t<2;++t)for(auto&v:ar[t])if(disjoint(bm0,v))av[t].push_back(v);
  vector<Mask> br(N);for(int s=0;s<N;++s){for(int x=0;x<C;++x)if(contains(bm0,x))add(br[s],normalize[s][x]);require(sizeOf(br[s])==sizeOf(bm0),"B normalization");}
  auto cs=cases.at(b.rank);for(auto c:cs){for(int r:{c.c,c.d})if(r&&!good.contains(r)){auto& out=good[r];for(auto& x:cr.at(r))for(int s=0;s<N;++s)if(disjoint(br[s],x)){Mask v{};for(int k=0;k<C;++k)if(contains(x,k))add(v,inv[s][k]);require(sizeOf(v)==sizeOf(x)&&disjoint(v,bm0),"inverse relative relabel");out.push_back(v);}sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());}}

  bool found=false,unknown=false;nodes=0;uint64_t checks=0,disj=0;
  auto extend=[&](Mask used,Case c){array<vector<Mask>,2> opts;for(int t=0;t<2;++t)if(t==0?c.x:c.y)for(auto&v:av[t])if(disjoint(used,v))opts[t].push_back(v);return int(opts[0].size())>=c.x&&int(opts[1].size())>=c.y&&pack(opts,used,{c.x,c.y},{0,0});};
  try{for(auto c:cs){auto &cv=good[c.c];if(!c.d){for(auto&v:cv){if(++checks>200000000)throw Budget{};++disj;if(extend(mergeMasks(bm0,v),c)){found=true;break;}}}else{auto&dv=good[c.d];for(size_t i=0;i<cv.size();++i){for(size_t j=c.c==c.d?i+1:0;j<dv.size();++j){if(++checks>200000000)throw Budget{};if(!disjoint(cv[i],dv[j]))continue;++disj;auto used=mergeMasks(mergeMasks(bm0,cv[i]),dv[j]);if(extend(used,c)){found=true;break;}}if(found)break;}}if(found)break;}}catch(Budget&){unknown=true;}
  cout<<b.rank<<'\t'<<b.off<<'\t'<<checks<<'\t'<<disj<<'\t'<<(found?"possible":unknown?"unknown":"excluded")<<'\t'<<nodes<<endl;
 }
}
