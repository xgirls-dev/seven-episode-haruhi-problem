#include "u24-geometry.hpp"
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
using namespace u24;
struct Shape{Mask mask;uint16_t end;};struct Index{uint32_t line,offset;};
static_assert(sizeof(Shape)==104&&sizeof(Index)==8);
template<class T> const T* mapped(const char*f,size_t n){int fd=open(f,O_RDONLY);require(fd>=0,"map open");struct stat st;require(fstat(fd,&st)==0&&size_t(st.st_size)==n*sizeof(T),"map size");void*p=mmap(nullptr,n*sizeof(T),PROT_READ,MAP_PRIVATE,fd,0);close(fd);require(p!=MAP_FAILED,"map");return reinterpret_cast<const T*>(p);}
int main(int argc,char**argv){
 require(argc==9,"shapes metadata index list root target lo hi");geometry();constexpr int M=18150641;
 auto sh=mapped<Shape>(argv[1],M);auto ix=mapped<Index>(argv[3],M);
 vector<uint8_t> deficit(M,255);ifstream mf(argv[2]);int d,e,q,lo,n;
 while(mf>>d>>e>>q>>lo>>n){for(int i=lo;i<lo+n;++i){require(ix[i].line<M&&deficit[ix[i].line]==255,"unique index");deficit[ix[i].line]=d;}}
 require(find(deficit.begin(),deficit.end(),255)==deficit.end(),"index complete");
 array<array<int,6>,840> rings{};array<bool,N> seen{};int rn=0;for(int s=0;s<N;++s)if(!seen[s]){int t=s;for(int j=0;j<6;++j){seen[t]=true;rings[rn][j]=cls[t];t=O[Right][t];}require(t==s,"ring");++rn;}require(rn==840,"rings");
 array<array<int,6>,64> tab{};
 for(int p=0;p<64;++p)for(int st=0;st<6;++st)for(int L=1;L<=6;++L){unsigned b=0;for(int j=0;j<L;++j)b|=1u<<((st+j)%6);if((b&p)==b)for(int j=0;j<L;++j)tab[p][(st+j)%6]=max(tab[p][(st+j)%6],L);}
 int root=stoi(argv[5]),target=stoi(argv[6]),lower=stoi(argv[7]),upper=stoi(argv[8]);Mask anchor{};
 for(int c=0;c<C;++c)if(contains(sh[root].mask,c))add(anchor,normalize[target][c]);
 ifstream f(argv[4],ios::binary);uint64_t cnt=0,fail=0;int maxgap=-10000;long long total=0;uint32_t id;
 while(f.read(reinterpret_cast<char*>(&id),sizeof(id))){
  if(int(id)<lower||int(id)>=upper)continue;require(id<M&&disjoint(anchor,sh[id].mask),"first list literal");Mask occ=mergeMasks(anchor,sh[id].mask);array<int,C> best{};
  for(auto&r:rings){int b=0;for(int j=0;j<6;++j)if(!contains(occ,r[j]))b|=1<<j;for(int j=0;j<6;++j)best[r[j]]=max(best[r[j]],tab[b][j]);}
  int w=0;array<int,C> weights{};for(int c=0;c<C;++c)if(!contains(occ,c)){require(best[c]>0,"free class");weights[c]=60/best[c]-10;w+=weights[c];}
  // Maximal unused contiguous segments suffice: every shorter segment
  // lies in one, and its capacity is at least as large.
  struct Seg{int slack;};vector<Seg> seg;array<array<int,7>,C> touch{};array<int,C> deg{};
  auto addseg=[&](const array<int,6>& r,int start,int L){int slack=10*(6-L),j=seg.size();for(int k=0;k<L;++k){int v=r[(start+k)%6];slack-=weights[v];require(deg[v]<7,"segment incidence");touch[v][deg[v]++]=j;}require(slack>=0,"dual feasible");seg.push_back({slack});};
  for(auto&r:rings){int b=0;for(int i=0;i<6;++i)if(!contains(occ,r[i]))b|=1<<i;if(b==63){addseg(r,0,6);continue;}for(int st=0;st<6;++st)if((b>>st&1)&&!(b>>((st+5)%6)&1)){int L=1;while(L<6&&(b>>((st+L)%6)&1))++L;addseg(r,st,L);}}
  for(int v=0;v<C;++v)if(best[v])require(deg[v]==7,"each class in seven maximal segments");
  for(int k=1;k<=6;++k)for(int v=0;v<C;++v)if(best[v]==k){int inc=60;for(int j:touch[v])inc=min(inc,seg[j].slack);require(inc>=0,"slack");w+=inc;for(int j:touch[v])seg[j].slack-=inc;}
  int rem=56-deficit[root]-deficit[id];require(rem>=0,"deficit");int gap=w-10*rem;maxgap=max(maxgap,gap);total+=gap;++cnt;fail+=gap>0;
 }
 require(f.eof()&&cnt,"list read");cout<<cnt<<" first words, "<<fail<<" excluded by strand deficit, maximum excess "<<maxgap<<", mean excess "<<double(total)/cnt<<"\n";
}
