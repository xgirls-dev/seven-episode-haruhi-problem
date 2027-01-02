#include "u24-geometry.hpp"
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
using namespace u24;
struct Shape{Mask mask;uint16_t end;};struct Index{uint32_t line,offset;};
static_assert(sizeof(Shape)==104&&sizeof(Index)==8&&std::endian::native==std::endian::little);
template<class T>const T* mapped(const char*f,size_t n){int fd=open(f,O_RDONLY);require(fd>=0,"map open");struct stat st;require(fstat(fd,&st)==0&&size_t(st.st_size)==n*sizeof(T),"map size");void*p=mmap(nullptr,n*sizeof(T),PROT_READ,MAP_PRIVATE,fd,0);close(fd);require(p!=MAP_FAILED,"map");return reinterpret_cast<const T*>(p);}
struct Profile{int d,e,q,lo,n;};
struct RData{array<int,C> freq{},id;Mask common{},selection{};vector<int> classes;uint64_t offset=0;int chunks=0;};
int main(int argc,char**argv){
 require(argc==6,"shapes metadata index bitmap.bin bitmap.tsv");constexpr int M=18150641;
 const auto* shapes=mapped<Shape>(argv[1],M);const auto* ix=mapped<Index>(argv[3],M);
 vector<Profile> prof;ifstream mf(argv[2]);Profile p;while(mf>>p.d>>p.e>>p.q>>p.lo>>p.n)prof.push_back(p);sort(prof.begin(),prof.end(),[](auto a,auto b){return tie(a.n,a.d,a.e,a.q)<tie(b.n,b.d,b.e,b.q);});require(prof.size()==994,"rank count");
 vector<uint16_t> rank(M);vector<uint32_t> pos(M);vector<RData> rd(prof.size());uint64_t total=0;
 for(size_t r=0;r<prof.size();++r){auto p=prof[r];require(p.n>0,"rank words");int prev=-1;for(int i=0;i<p.n;++i){uint32_t w=ix[p.lo+i].line;require(w<M&&!rank[w]&&int(w)>prev,"rank index");rank[w]=r+1;pos[w]=i;prev=w;}rd[r].common=shapes[ix[p.lo].line].mask;if(p.n>=64&&p.n<4096)total+=p.n;}
 require(find(rank.begin(),rank.end(),0)==rank.end(),"all words");
 // Count literal class frequencies in ascending bank order, instead of
 // rereading the shape array for each rank. Shape is externally pinned.
 madvise(const_cast<Shape*>(shapes),uint64_t(M)*sizeof(Shape),MADV_SEQUENTIAL);
 for(int k=0;k<M;++k){int r=rank[k]-1;if((prof[r].n<64||prof[r].n>=4096))continue;auto& row=rd[r];const auto& m=shapes[k].mask;for(int w=0;w<12;++w){row.common[w]&=m[w];uint64_t x=m[w];while(x){int c=64*w+countr_zero(x);require(c<C,"mask");++row.freq[c];x&=x-1;}}}
 cout<<"frequency pass "<<total<<" words"<<endl;
 ofstream meta(argv[5]);require(bool(meta),"metadata open");meta<<"rank\twords\tchunks\toffset_words\tselected\tmandatory_12_words\tclass_ids\n";uint64_t size=0;
 for(size_t r=0;r<prof.size();++r){auto p=prof[r];if((p.n<64||p.n>=4096))continue;auto& row=rd[r];for(int c=0;c<C;++c)if(row.freq[c]>0&&row.freq[c]<p.n)row.classes.push_back(c);sort(row.classes.begin(),row.classes.end(),[&](int a,int b){return row.freq[a]!=row.freq[b]?row.freq[a]>row.freq[b]:a<b;});if(row.classes.size()>256)row.classes.resize(256);row.id.fill(-1);row.chunks=(p.n+63)/64;row.offset=size;
  for(size_t j=0;j<row.classes.size();++j){int c=row.classes[j];row.id[c]=j;add(row.selection,c);}
  meta<<r+1<<'\t'<<p.n<<'\t'<<row.chunks<<'\t'<<row.offset<<'\t'<<row.classes.size();for(auto w:row.common)meta<<'\t'<<w;for(int c:row.classes)meta<<'\t'<<c;meta<<'\n';size+=uint64_t(row.chunks)*row.classes.size();
 }
 meta.close();require(bool(meta),"metadata close");
 int fd=open(argv[4],O_RDWR|O_CREAT|O_TRUNC,0600);require(fd>=0&&ftruncate(fd,size*8)==0,"bitmap output size");
 auto* bits=static_cast<uint64_t*>(mmap(nullptr,size*8,PROT_READ|PROT_WRITE,MAP_SHARED,fd,0));require(bits!=MAP_FAILED,"bitmap mmap");
 // New file pages are zero. Every set bit comes from a literal shape class.
 for(int k=0;k<M;++k){int r=rank[k]-1;if((prof[r].n<64||prof[r].n>=4096))continue;const auto& row=rd[r];const auto& m=shapes[k].mask;uint32_t i=pos[k];uint64_t bit=uint64_t(1)<<(i%64);
  for(int w=0;w<12;++w){uint64_t x=m[w]&row.selection[w];while(x){int c=64*w+countr_zero(x);require(row.id[c]>=0,"selected class");bits[row.offset+uint64_t(row.id[c])*row.chunks+i/64]|=bit;x&=x-1;}}
 }
 cout<<"literal bit population complete"<<endl;
 for(size_t r=0;r<prof.size();++r){auto p=prof[r];if((p.n<64||p.n>=4096))continue;auto& row=rd[r];for(size_t j=0;j<row.classes.size();++j){uint64_t count=0;for(int k=0;k<row.chunks;++k)count+=popcount(bits[row.offset+j*row.chunks+k]);require(count==uint64_t(row.freq[row.classes[j]]),"exact bitmap membership count");}}
 require(msync(bits,size*8,MS_SYNC)==0,"bitmap sync");munmap(bits,size*8);close(fd);cout<<total<<" indexed words, "<<size*8<<" bitmap bytes\n";
}
