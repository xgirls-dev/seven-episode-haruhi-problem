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
 require(argc==3,"six packing BANK CASES");
 struct Case{int x,y,c;};map<int,vector<Case>> cases;set<int> cset;{ifstream f(argv[2]);string h;getline(f,h);int b,x,y,c;while(f>>b>>x>>y>>c){require(b>=9&&c>=b&&x>=0&&y>=0&&x+y==4,"case bounds");cases[b].push_back({x,y,c});cset.insert(c);}require(f.eof()&&!cases.empty(),"case rows");}
 map<array<int,3>,int> profile;int d,e,q,r,c,n=0;string w;{ifstream f(argv[1]);while(f>>d>>e>>q>>r>>c>>w){require(r==0,"repeat");profile[{d,e,q}]++;++n;}require(f.eof()&&n==6016133,"bank count");}
 vector<pair<int,array<int,3>>> ranked;for(auto [k,v]:profile)ranked.push_back({v,k});sort(ranked.begin(),ranked.end());require(ranked.size()==863,"profile count");map<array<int,3>,int> rank;for(int i=0;i<863;++i)rank[ranked[i].second]=i+1;
 vector<Word> aa,bb,cc;{ifstream f(argv[1]);int off=0;while(f>>d>>e>>q>>r>>c>>w){int z=rank.at({d,e,q});if(z==7||z==8)aa.push_back({z,off,d,e,q,w});if(cases.contains(z))bb.push_back({z,off,d,e,q,w});if(cset.contains(z))cc.push_back({z,off,d,e,q,w});++off;}require(f.eof()&&off==n,"second read count");}
 require(aa.size()==2&&!bb.empty()&&!cc.empty(),"word sets");sort(aa.begin(),aa.end(),[](auto&a,auto&b){return a.rank<b.rank;});
 geometry();array<int,N> qm,bm;array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
 auto placements=[&](const Word& a){vector<Mask> rel;auto m=literal(a,qm,bm);for(int s=0;s<N;++s){Mask v{};for(int x=0;x<C;++x)if(contains(m,x))add(v,normalize[s][x]);require(sizeOf(v)==sizeOf(m),"normalization");rel.push_back(v);}sort(rel.begin(),rel.end());rel.erase(unique(rel.begin(),rel.end()),rel.end());return rel;};
 array<vector<Mask>,2> ar{placements(aa[0]),placements(aa[1])};map<int,vector<Mask>> cm;for(auto& c:cc)cm[c.rank].push_back(literal(c,qm,bm));
 cout<<"b_rank\tb_offset\tb_placements\tpair_checks\tdisjoint_pairs\tstatus\tpack_nodes\n";
 sort(bb.begin(),bb.end(),[](const auto&a,const auto&b){return tie(a.rank,a.off)<tie(b.rank,b.off);});
 for(auto&b:bb){auto br=placements(b);bool found=false,unknown=false;nodes=0;uint64_t pairs=0,disj=0;auto cs=cases.at(b.rank);
  try{for(auto c:cs){for(auto& v:cm.at(c.c)){for(auto& w:br){if(++pairs>500000000)throw Budget{};if(!disjoint(v,w))continue;++disj;auto used=mergeMasks(v,w);array<vector<Mask>,2> opts;
     for(int t=0;t<2;++t)if(t==0?c.x:c.y)for(auto& z:ar[t])if(disjoint(used,z))opts[t].push_back(z);
     if(int(opts[0].size())>=c.x&&int(opts[1].size())>=c.y&&pack(opts,used,{c.x,c.y},{0,0})){found=true;break;}
    }if(found)break;}if(found)break;}}catch(Budget&){unknown=true;}
  cout<<b.rank<<'\t'<<b.off<<'\t'<<br.size()<<'\t'<<pairs<<'\t'<<disj<<'\t'<<(found?"possible":unknown?"unknown":"excluded")<<'\t'<<nodes<<endl;
 }
}
