#include <numeric>
#include "u24-geometry.hpp"
#include <sstream>
#include <filesystem>
using namespace u24;
struct Shape{Mask mask;uint16_t end;};
struct Index{uint32_t line,offset;};
static_assert(sizeof(Shape)==104&&sizeof(Index)==8&&std::endian::native==std::endian::little);
struct Row{int root,pat,z,j,t,rep;Mask normalized{};bool dead=false;uint64_t eligible=0,count=0;};
int main(int argc,char**argv){
 require(argc==11,"census, targets, profile index TSV, profile index binary, shape binary, prefix TSV, root, pattern");
 const int root=stoi(argv[7]),pat=stoi(argv[8]),pos=stoi(argv[9]);constexpr int M=18150641;
 geometry();ifstream cf(argv[1]);string l,word;int rid,off,d,e,q,rank=0;while(getline(cf,l)){istringstream s(l);string h;if(s>>h>>rid>>off>>d>>e>>q>>rank>>word&&h=="root"&&rid==root)break;}require(rid==root,"root");
 int state=0;Mask anchor{};add(anchor,cls[state]);
 auto place=[&](){require(!contains(anchor,cls[state]),"literal repeat");add(anchor,cls[state]);};
 for(char c:word){if(c=='A'){state=A[Right][state];place();}else{require(c>='0'&&c<='5',"word token");for(int i=0;i<c-'0';++i){state=O[Right][state];place();}}}
 if(pos){
  array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
  auto rev=[&](int i){auto t=states[i];reverse(t.begin(),t.begin()+6);return ids[code(t)];};Mask m{};for(int c=0;c<C;++c)if(contains(anchor,c))add(m,cls[rev(c)]);anchor=m;state=rev(0);
 }
 vector<Row> rows;vector<Row> raw;Row r;
 if(!pos){ifstream tf(argv[2]);getline(tf,l);while(tf>>r.root>>r.pat>>r.z>>r.j>>r.t>>r.rep)if(r.root==root&&r.pat==pat)raw.push_back(r);}
 else for(int j:{3,pat?4:5})for(int t=0;t<N;++t){
  auto a=states[state],b=states[t];bool overlap=true;for(int i=0;i<6-j;++i)if(a[j+i]!=b[i])overlap=false;if(!overlap)continue;
  int stream[12]{};copy_n(a.begin(),6,stream);copy_n(b.begin()+6-j,j,stream+6);bool legal=true;for(int i=1;i<j;++i)if(good(stream+i))legal=false;
  if(legal)raw.push_back({root,pat,int(raw.size()),j,t,-1});
 }
 for(auto r:raw){
  if(r.root!=root||r.pat!=pat)continue;
  r.dead=contains(anchor,cls[r.t]);r.normalized={};r.eligible=r.count=0;
  auto a=states[state],b=states[r.t];for(int i=0;i<6-r.j;++i)require(a[r.j+i]==b[i],"target overlap");int stream[12]{};copy_n(a.begin(),6,stream);copy_n(b.begin()+6-r.j,r.j,stream+6);for(int i=1;i<r.j;++i)require(!good(stream+i),"intervening good");
  for(int c=0;c<C;++c)if(contains(anchor,c))add(r.normalized,normalize[r.t][c]);
  rows.push_back(r);
 }
 require(rows.size()==(pat?52:304),"target rows");
 set<int> by[7];ifstream pf(argv[6]);int x[8];while(pf>>x[0]>>x[1]>>x[2]>>x[3]>>x[4]>>x[5]>>x[6]>>x[7])if(x[7]==1){
  require(x[0]==rank&&x[2]==0&&x[3]==0&&x[5]==0&&x[6]==0,"depth-one row");by[x[4]].insert(x[1]);}
 require(pf.eof(),"prefix format");
 vector<array<int,5>> meta;ifstream mf(argv[3]);array<int,5> k;while(mf>>k[0]>>k[1]>>k[2]>>k[3]>>k[4])meta.push_back(k);
 sort(meta.begin(),meta.end(),[](auto a,auto b){return tie(a[4],a[0],a[1],a[2])<tie(b[4],b[0],b[1],b[2]);});require(meta.size()==994,"profile count");
 vector<uint16_t> lineRank(M);ifstream ix(argv[4],ios::binary);vector<Index> buffer;
 for(int i=0;i<int(meta.size());++i){auto a=meta[i];ix.seekg(uint64_t(a[3])*sizeof(Index));buffer.resize(a[4]);ix.read(reinterpret_cast<char*>(buffer.data()),buffer.size()*sizeof(Index));require(bool(ix),"index read");for(auto v:buffer){require(v.line<M&&!lineRank[v.line],"index uniqueness");lineRank[v.line]=i+1;}}
 require(find(lineRank.begin(),lineRank.end(),0)==lineRank.end(),"index coverage");
 // Independently transpose normalized anchor masks into a query exclusion table.
 // An eight-bit chunk selects exactly the occupied classes present in the word.
 // No sampling or approximation: each OR is a union of literal query conflicts.
 constexpr int W=5,B=(C+7)/8;using QueryMask=array<uint64_t,W>;
 vector<array<QueryMask,256>> reject(B);vector<QueryMask> eligible(meta.size()+1);
 for(int i=0;i<int(rows.size());++i)if(!rows[i].dead){
  for(int rr:by[rows[i].j]){eligible[rr][i/64]|=uint64_t(1)<<(i%64);rows[i].eligible+=meta[rr-1][4];}
  for(int c=0;c<C;++c)if(contains(rows[i].normalized,c))reject[c/8][1<<(c%8)][i/64]|=uint64_t(1)<<(i%64);
 }
 for(int b=0;b<B;++b)for(unsigned v=1;v<256;++v){
  unsigned bit=v&(-v);if(bit==v)continue;
  for(int w=0;w<W;++w)reject[b][v][w]=reject[b][v-bit][w]|reject[b][bit][w];
 }
 // Process the most discriminating chunks first, just an order heuristic.
 vector<int> order(B);iota(order.begin(),order.end(),0);
 sort(order.begin(),order.end(),[&](int a,int b){int x=0,y=0;for(int w=0;w<W;++w){x+=popcount(reject[a][255][w]);y+=popcount(reject[b][255][w]);}return x>y;});
 ifstream sf(argv[5],ios::binary);require(filesystem::file_size(argv[5])==uint64_t(M)*sizeof(Shape),"shape size");
 const int batch=32768;vector<Shape> shapes(batch);
 set<int> selected;if(const char* keep=getenv("LIST_TARGETS")){ifstream f(keep);int z;while(f>>z)require(selected.insert(z).second,"duplicate list target");require(f.eof()&&!selected.empty(),"target file");}
 vector<ofstream> output(rows.size());for(size_t q=0;q<rows.size();++q){auto&r=rows[q];if(!selected.empty()&&!selected.contains(r.z))continue;output[q].open(filesystem::path(argv[10])/("r"+to_string(root)+"p"+to_string(pat)+"j"+to_string(pos)+"-z"+to_string(r.z)+".bin"),ios::binary);require(bool(output[q]),"list open");}
 for(int lo=0;lo<M;lo+=batch){int n=min(batch,M-lo);sf.read(reinterpret_cast<char*>(shapes.data()),n*sizeof(Shape));require(bool(sf),"shape read");
  for(int i=0;i<n;++i){
   QueryMask live=eligible[lineRank[lo+i]];
   for(int b:order){
    unsigned v=(shapes[i].mask[b/8]>>(8*(b%8)))&255;
    if(!v)continue;
    uint64_t any=0;for(int w=0;w<W;++w){live[w]&=~reject[b][v][w];any|=live[w];}if(!any)break;
   }
   for(int w=0;w<W;++w){uint64_t x=live[w];while(x){unsigned q=64*w+countr_zero(x);require(q<rows.size(),"query mask range");++rows[q].count;uint32_t index=lo+i;if(output[q].is_open())output[q].write(reinterpret_cast<const char*>(&index),sizeof(index));x&=x-1;}}
  }
 }
 for(auto& f:output)if(f.is_open()){f.close();require(bool(f),"list closed");}
 cout<<"root\tpattern\tshard\tseam\ttarget\teligible_words\tdisjoint_words\n";
 for(const auto& t:rows)cout<<t.root<<'\t'<<t.pat<<'\t'<<t.z<<'\t'<<t.j<<'\t'<<t.t<<'\t'<<t.eligible<<'\t'<<t.count<<'\n';
}
