#include "u24-geometry.hpp"
#include <filesystem>
using namespace u24;
struct Shape{Mask mask;uint16_t end;};struct Index{uint32_t line,offset;};
static_assert(sizeof(Shape)==104&&sizeof(Index)==8&&std::endian::native==std::endian::little);
struct Row{int root,pat,z,j,t,dead;Mask mask;vector<int> ranks;uint64_t eligible=0,count=0;};
int main(int argc,char**argv){
 require(argc==7,"query spec, index metadata, index binary, shapes");constexpr int M=18150641,B=32768,W=B/64;
 vector<Row> rows;ifstream q(argv[1]);Row r;int k;while(q>>r.root>>r.pat>>r.z>>r.j>>r.t>>r.dead){for(auto& w:r.mask)require(bool(q>>w),"mask");require(bool(q>>k)&&k>=0&&k<=994,"rank count");r.ranks.resize(k);for(auto& v:r.ranks)require(bool(q>>v)&&v>0&&v<=994,"rank");r.eligible=r.count=0;rows.push_back(r);}
 require(q.eof()&&!rows.empty(),"query spec format");sort(rows.begin(),rows.end(),[](auto&a,auto&b){return a.z<b.z;});
 vector<array<int,5>> meta;ifstream mf(argv[2]);array<int,5> t;while(mf>>t[0]>>t[1]>>t[2]>>t[3]>>t[4])meta.push_back(t);sort(meta.begin(),meta.end(),[](auto a,auto b){return tie(a[4],a[0],a[1],a[2])<tie(b[4],b[0],b[1],b[2]);});require(meta.size()==994,"profile count");
 vector<uint16_t> rank(M);ifstream ix(argv[3],ios::binary);vector<Index> temp;
 for(int i=0;i<int(meta.size());++i){auto a=meta[i];ix.seekg(uint64_t(a[3])*sizeof(Index));temp.resize(a[4]);ix.read(reinterpret_cast<char*>(temp.data()),temp.size()*sizeof(Index));require(bool(ix),"index read");for(auto v:temp){require(v.line<M&&!rank[v.line],"index unique");rank[v.line]=i+1;}}require(find(rank.begin(),rank.end(),0)==rank.end(),"rank coverage");
 set<int> selected;if(const char* keep=getenv("LIST_TARGETS")){ifstream f(keep);int z;while(f>>z)require(selected.insert(z).second,"duplicate list target");require(f.eof()&&!selected.empty(),"target file");}
 vector<ofstream> output(rows.size());for(size_t q=0;q<rows.size();++q){auto&r=rows[q];if(!selected.empty()&&!selected.contains(r.z))continue;output[q].open(filesystem::path(argv[5])/("r"+to_string(r.root)+"p"+to_string(r.pat)+"j"+argv[6]+"-z"+to_string(r.z)+".bin"),ios::binary);require(bool(output[q]),"list open");}
 vector<vector<int>> classes(rows.size());bool needed[C]{};uint8_t seamRank[7][995]{};
 for(size_t i=0;i<rows.size();++i)if(!rows[i].dead){for(int t:rows[i].ranks){seamRank[rows[i].j][t]=1;rows[i].eligible+=meta[t-1][4];}for(int c=0;c<C;++c)if(contains(rows[i].mask,c)){classes[i].push_back(c);needed[c]=true;}}
 // Independent exact inversion: each class indexes the words containing it,
 // then each query intersects complements of those literal class memberships.
 ifstream sf(argv[4],ios::binary);require(filesystem::file_size(argv[4])==uint64_t(M)*sizeof(Shape),"shape size");vector<Shape> sh(B);
 vector<array<uint64_t,W>> bitmap(C);array<array<uint64_t,W>,7> seam{};
 for(int lo=0;lo<M;lo+=B){int n=min(B,M-lo);sf.read(reinterpret_cast<char*>(sh.data()),n*sizeof(Shape));require(bool(sf),"shape read");
  for(int c=0;c<C;++c)if(needed[c])bitmap[c].fill(0);for(auto& a:seam)a.fill(0);
  for(int i=0;i<n;++i){int rr=rank[lo+i];bool take=false;uint64_t bit=uint64_t(1)<<(i%64);for(int j=3;j<=5;++j)if(seamRank[j][rr]){seam[j][i/64]|=bit;take=true;}if(!take)continue;
   for(int w=0;w<12;++w){uint64_t x=sh[i].mask[w];while(x){int c=64*w+countr_zero(x);if(c<C&&needed[c])bitmap[c][i/64]|=bit;x&=x-1;}}
  }
  int words=(n+63)/64;
  for(size_t q=0;q<rows.size();++q)if(!rows[q].dead){for(int w=0;w<words;++w){uint64_t live=seam[rows[q].j][w];for(int c:classes[q]){live&=~bitmap[c][w];if(!live)break;}rows[q].count+=popcount(live);while(live){uint32_t index=lo+64*w+countr_zero(live);require(index<uint32_t(M),"word index");if(output[q].is_open())output[q].write(reinterpret_cast<const char*>(&index),sizeof(index));live&=live-1;}}}
 }
 for(auto& f:output)if(f.is_open()){f.close();require(bool(f),"list closed");}
 cout<<"root\tpattern\tshard\tseam\ttarget\teligible_words\tdisjoint_words\n";for(auto& r:rows)cout<<r.root<<'\t'<<r.pat<<'\t'<<r.z<<'\t'<<r.j<<'\t'<<r.t<<'\t'<<r.eligible<<'\t'<<r.count<<'\n';
}
