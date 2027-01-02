#include "u24-geometry.hpp"
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
using namespace u24;
struct Shape{Mask mask;uint16_t end;};struct Index{uint32_t line,offset;};
template<class T>const T* mapped(const char*f,size_t n){int fd=open(f,O_RDONLY);require(fd>=0,"map open");struct stat st;require(fstat(fd,&st)==0&&size_t(st.st_size)==n*sizeof(T),"map size");void*p=mmap(nullptr,n*sizeof(T),PROT_READ,MAP_PRIVATE,fd,0);close(fd);require(p!=MAP_FAILED,"map");return reinterpret_cast<const T*>(p);}
struct Profile{int d,e,q,lo,n;};
int main(int argc,char**argv){
 require(argc==7,"shapes meta index list prefix target");geometry();constexpr int M=18150641;
 auto sh=mapped<Shape>(argv[1],M);auto ix=mapped<Index>(argv[3],M);
 vector<Profile> prof;ifstream mf(argv[2]);Profile p;while(mf>>p.d>>p.e>>p.q>>p.lo>>p.n)prof.push_back(p);
 sort(prof.begin(),prof.end(),[](auto a,auto b){return tie(a.n,a.d,a.e,a.q)<tie(b.n,b.d,b.e,b.q);});require(prof.size()==994,"rank census");
 vector<uint16_t> rank(M);for(int r=0;r<int(prof.size());++r){auto p=prof[r];for(int i=p.lo;i<p.lo+p.n;++i){require(ix[i].line<M&&!rank[ix[i].line],"index");rank[ix[i].line]=r+1;}}
 map<pair<int,int>,vector<int>> next;ifstream pf(argv[5]);int a,b,c,d,j,k,h,z;
 while(pf>>a>>b>>c>>d>>j>>k>>h>>z)if(a==9&&z==2&&j==3){require(!d&&!h,"depth2 form");next[{b,k}].push_back(c);}
 for(auto& [key,v]:next){sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());}
 array<array<int,6>,840> rings{};array<bool,N> seen{};int rn=0;for(int s=0;s<N;++s)if(!seen[s]){int t=s;for(int j=0;j<6;++j){seen[t]=true;rings[rn][j]=cls[t];t=O[Right][t];}require(t==s,"ring");++rn;}require(rn==840,"rings");
 array<array<int,6>,64> tab{};for(int p=0;p<64;++p)for(int st=0;st<6;++st)for(int L=1;L<=6;++L){unsigned b=0;for(int j=0;j<L;++j)b|=1u<<((st+j)%6);if((b&p)==b)for(int j=0;j<L;++j)tab[p][(st+j)%6]=max(tab[p][(st+j)%6],L);}
 auto compute=[&](const Mask& occ,int rem){array<int,C> best{},w{};for(auto&r:rings){int b=0;for(int j=0;j<6;++j)if(!contains(occ,r[j]))b|=1<<j;for(int j=0;j<6;++j)best[r[j]]=max(best[r[j]],tab[b][j]);}int base=0;for(int v=0;v<C;++v)if(!contains(occ,v)){require(best[v]>0,"free");w[v]=60/best[v]-10;base+=w[v];}if(base>10*rem)return pair{base,base};
 vector<int> slack;array<array<int,7>,C> touch{};array<int,C> deg{};
 auto addseg=[&](const array<int,6>& r,int start,int L){int v=slack.size(),s=10*(6-L);for(int k=0;k<L;++k){int c=r[(start+k)%6];s-=w[c];require(deg[c]<7,"incidence");touch[c][deg[c]++]=v;}require(s>=0,"dual feasible");slack.push_back(s);};
 for(auto&r:rings){int b=0;for(int j=0;j<6;++j)if(!contains(occ,r[j]))b|=1<<j;if(b==63){addseg(r,0,6);continue;}for(int st=0;st<6;++st)if((b>>st&1)&&!(b>>((st+5)%6)&1)){int L=1;while(L<6&&(b>>((st+L)%6)&1))++L;addseg(r,st,L);}}
 int ext=base;for(int L=1;L<=6;++L)for(int c=0;c<C;++c)if(best[c]==L){require(deg[c]==7,"seven rings");int inc=60;for(int j:touch[c])inc=min(inc,slack[j]);ext+=inc;for(int j:touch[c])slack[j]-=inc;}
 return pair{base,ext};};
 int root=15293570,targ=stoi(argv[6]);Mask anchor{};for(int c=0;c<C;++c)if(contains(sh[root].mask,c))add(anchor,normalize[targ][c]);ifstream f(argv[4],ios::binary);uint32_t first;int usedFirst=0,tests=0,baseReject=0,greedyReject=0;long long sumGap=0;
 while(f.read(reinterpret_cast<char*>(&first),4)&&tests<2000&&usedFirst<64){
  int rp=rank[first];if(!disjoint(anchor,sh[first].mask))continue;Mask occ=mergeMasks(anchor,sh[first].mask);++usedFirst;auto s=states[sh[first].end];int perFirst=0;
  for(int seam:{3,4}){
   auto it=next.find({rp,seam});if(it==next.end())continue;
   for(int t=0;t<N&&perFirst<50&&tests<2000;++t){auto y=states[t];bool ok=true;for(int i=0;i<6-seam;++i)if(y[i]!=s[i+seam])ok=false;if(!ok||contains(occ,cls[t]))continue;int stream[12]{};copy_n(s.begin(),6,stream);copy_n(y.begin()+6-seam,seam,stream+6);for(int i=1;i<seam;++i)if(good(stream+i))ok=false;if(!ok)continue;Mask norm{};for(int c=0;c<C;++c)if(contains(occ,c))add(norm,normalize[t][c]);
    for(int rr:it->second){auto p=prof[rr-1];int rem=56-prof[rank[root]-1].d-prof[rp-1].d-p.d;require(rem>=0,"resources");for(int i=p.lo;i<p.lo+p.n&&perFirst<50&&tests<2000;++i){uint32_t k=ix[i].line;if(!disjoint(norm,sh[k].mask))continue;auto [base,greedy]=compute(mergeMasks(norm,sh[k].mask),rem);++tests;++perFirst;baseReject+=base>10*rem;greedyReject+=greedy>10*rem;sumGap+=greedy-10*rem;}}
   }
  }
 }
 cout<<"Sample "<<tests<<" second extensions across "<<usedFirst<<" first words: base rejects "<<baseReject<<", greedy rejects "<<greedyReject<<", greedy mean scaled excess "<<(tests?double(sumGap)/tests:0)<<"\n";
}
