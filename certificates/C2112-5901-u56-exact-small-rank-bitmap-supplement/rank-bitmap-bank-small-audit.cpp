#include "u24-geometry.hpp"
#include <sstream>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
using namespace u24;
struct Shape{Mask mask;uint16_t end;};struct Index{uint32_t line,offset;};
static_assert(sizeof(Shape)==104&&sizeof(Index)==8&&std::endian::native==std::endian::little);
template<class T>const T* mapped(const char*f,size_t n){int fd=open(f,O_RDONLY);require(fd>=0,"map open");struct stat st;require(fstat(fd,&st)==0&&size_t(st.st_size)==n*sizeof(T),"map size");void*p=mmap(nullptr,n*sizeof(T),PROT_READ,MAP_PRIVATE,fd,0);close(fd);require(p!=MAP_FAILED,"map");return reinterpret_cast<const T*>(p);}
struct Profile{int d,e,q,lo,n;};
struct Row{int n=0,chunks=0;uint64_t offset=0;Mask common{},observed{},selected{};array<int,C> id;vector<int> classes;vector<uint64_t> expected;};
int main(int argc,char**argv){
 require(argc==6,"shapes metadata index bitmap.bin bitmap.tsv");constexpr int M=18150641;
 auto* sh=mapped<Shape>(argv[1],M);auto* ix=mapped<Index>(argv[3],M);
 vector<Profile> prof;ifstream mf(argv[2]);Profile p;while(mf>>p.d>>p.e>>p.q>>p.lo>>p.n)prof.push_back(p);sort(prof.begin(),prof.end(),[](auto a,auto b){return tie(a.n,a.d,a.e,a.q)<tie(b.n,b.d,b.e,b.q);});require(prof.size()==994,"profile count");
 vector<uint16_t> rank(M);vector<uint32_t> position(M);
 for(size_t r=0;r<prof.size();++r){auto p=prof[r];int prev=-1;for(int i=0;i<p.n;++i){uint32_t k=ix[p.lo+i].line;require(k<M&&!rank[k]&&int(k)>prev,"rank index unique/increasing");rank[k]=r+1;position[k]=i;prev=k;}}
 require(find(rank.begin(),rank.end(),0)==rank.end(),"rank coverage");
 vector<Row> rows(prof.size());ifstream f(argv[5]);string line;getline(f,line);uint64_t words=0;int previous=0,rowsRead=0;
 while(getline(f,line)){
  istringstream in(line);int r,n,chunks,m;uint64_t offset;require(bool(in>>r>>n>>chunks>>offset>>m),"metadata row");require(r>previous&&r<=int(prof.size())&&prof[r-1].n==n&&n>=64&&n<4096&&chunks==(n+63)/64&&offset==words&&0<=m&&m<=256,"metadata bounds");Row& row=rows[r-1];row.n=n;row.chunks=chunks;row.offset=offset;row.id.fill(-1);row.expected.assign(m,0);row.observed.fill(~uint64_t(0));for(auto& x:row.common)require(bool(in>>x),"common mask");
  for(int i=0;i<m;++i){int c;require(bool(in>>c)&&0<=c&&c<C&&row.id[c]<0&&!contains(row.common,c),"selected class");row.id[c]=i;row.classes.push_back(c);add(row.selected,c);}
  string extra;require(!(in>>extra),"metadata width");previous=r;words+=uint64_t(chunks)*m;++rowsRead;
 }
 require(f.eof()&&words>0,"metadata extent");int expectedRows=0;for(size_t r=0;r<prof.size();++r)if(prof[r].n>=64&&prof[r].n<4096){require(rows[r].n==prof[r].n,"complete large rank domain");++expectedRows;}require(expectedRows==rowsRead,"all ranks");
 const auto* bits=mapped<uint64_t>(argv[4],words);uint64_t members=0,nWords=0;
 // For each literal membership in a selected class, insist on its exact bit.
 // The final independent popcount equality then excludes any extraneous bits,
 // including padding. Mandatory masks are independently intersected.
 for(int k=0;k<M;++k){auto& row=rows[rank[k]-1];if(!row.n)continue;++nWords;const Mask& m=sh[k].mask;uint32_t i=position[k];uint64_t mask=uint64_t(1)<<(i%64);
  for(int w=0;w<12;++w){row.observed[w]&=m[w];uint64_t x=m[w]&row.selected[w];while(x){int c=64*w+countr_zero(x),j=row.id[c];require(j>=0&&(bits[row.offset+uint64_t(j)*row.chunks+i/64]&mask),"missing literal bit");++row.expected[j];++members;x&=x-1;}}
 }
 for(const auto& row:rows)if(row.n){require(row.observed==row.common,"mandatory intersection");for(size_t j=0;j<row.classes.size();++j){uint64_t count=0;for(int k=0;k<row.chunks;++k)count+=popcount(bits[row.offset+j*row.chunks+k]);require(count==row.expected[j],"extraneous bit");}}
 cout<<rowsRead<<" ranks, "<<nWords<<" words, "<<members<<" exact selected memberships, no missing or extraneous bits; "<<words*8<<" bytes\n";
}
