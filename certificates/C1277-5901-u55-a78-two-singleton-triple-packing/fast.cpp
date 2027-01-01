#include "u24-geometry.hpp"
#include <sys/mman.h>
#include <fcntl.h>
#include <sys/stat.h>
#include <unistd.h>
using namespace u24;
struct Word{int rank,off,d,e,q;string w;};
array<int,N> qm,bm;
Mask literal(const Word&r,int s){int p=s;Mask m{};add(m,cls[p]);auto put=[&](){require(!contains(m,cls[p]),"repeat");add(m,cls[p]);};for(char c:r.w){if(c=='A'){p=A[Right][p];put();}else if(c=='B'){p=bm[p];put();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];put();}}}require(sizeOf(m)==30+11*r.d-6*r.e+5*r.q,"size");return m;}
struct Budget{};uint64_t nodes,pairs;int asize;const uint64_t LIMIT=2000000;
bool pack(const vector<Mask>& v,int left){
 if(++nodes>LIMIT)throw Budget{};
 if(left==0)return true;if(int(v.size())<left)return false;Mask u{};for(auto&x:v)u=mergeMasks(u,x);if(sizeOf(u)<asize*left)return false;
 if(left==1)return true;
 for(size_t i=0;i+left<=v.size();++i){vector<Mask> next;for(size_t j=i+1;j<v.size();++j)if(disjoint(v[i],v[j]))next.push_back(v[j]);if(pack(next,left-1))return true;}return false;
}

bool mixed(const vector<Mask>& x,const vector<Mask>& y,int a,int b){
 if(++nodes>LIMIT)throw Budget{};
 if(a==0&&b==0)return true;
 if(int(x.size())<a||int(y.size())<b)return false;
 Mask ux{},uy{};if(a)for(auto&z:x)ux=mergeMasks(ux,z);if(b)for(auto&z:y)uy=mergeMasks(uy,z);
 if(sizeOf(ux)<52*a||sizeOf(uy)<74*b||sizeOf(mergeMasks(ux,uy))<52*a+74*b)return false;
 if(a+b==1)return true;
 bool use7=a>0 && b==0;
 if(use7){for(size_t i=0;i+a<=x.size();++i){vector<Mask> xx,yy;for(size_t j=i+1;j<x.size();++j)if(disjoint(x[i],x[j]))xx.push_back(x[j]);for(auto&z:y)if(disjoint(x[i],z))yy.push_back(z);if(mixed(xx,yy,a-1,b))return true;}}
 else{for(size_t i=0;i+b<=y.size();++i){vector<Mask> xx,yy;for(size_t j=i+1;j<y.size();++j)if(disjoint(y[i],y[j]))yy.push_back(y[j]);for(auto&z:x)if(disjoint(y[i],z))xx.push_back(z);if(mixed(xx,yy,a,b-1))return true;}}
 return false;
}
int main(int argc,char**argv){
 require(argc==3,"words cases");geometry();
 array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;for(int i=0;i<N;++i){auto t=states[i];qm[i]=ids[code({t[1],t[2],t[3],t[4],t[5],t[6],t[0]})];bm[i]=ids[code({t[2],t[3],t[4],t[5],t[1],t[6],t[0]})];}
 map<int,Word> words;{ifstream f(argv[1]);string h;getline(f,h);Word r;while(f>>r.rank>>r.off>>r.d>>r.e>>r.q>>r.w){require(words.emplace(r.off,r).second,"duplicate word");}require(f.eof(),"words");}
 auto place=[&](const Word&r){vector<Mask> rel;auto m=literal(r,0);for(int s=0;s<N;++s){Mask v{};for(int c=0;c<C;++c)if(contains(m,c))add(v,normalize[s][c]);require(sizeOf(v)==sizeOf(m),"normalize");rel.push_back(v);}sort(rel.begin(),rel.end());rel.erase(unique(rel.begin(),rel.end()),rel.end());return rel;};

 auto a7=place(words.at(5354288)),a8=place(words.at(5073823));require(sizeOf(a7[0])==52&&sizeOf(a8[0])==74,"A sizes");

 map<int,vector<Mask>> cache;
 auto placements=[&](int off)->const vector<Mask>&{auto it=cache.find(off);if(it==cache.end()){if(cache.size()>=64)cache.clear();it=cache.emplace(off,place(words.at(off))).first;}return it->second;};
 map<int,vector<int>> byrank;for(auto&[off,w]:words)byrank[w.rank].push_back(off);
 ifstream f(argv[2]);string h;getline(f,h);map<array<int,4>,vector<pair<int,int>>> cases;int b,bo,m,n,c,d;
 while(f>>b>>bo>>m>>n>>c>>d){require(m+n>=1&&m+n<=2&&b<=c&&c<=d,"case");cases[{m,n,c,d}].push_back({b,bo});}require(f.eof(),"parse");
 cout<<"b_rank\tb_offset\tm7\tm8\tc_rank\td_rank\tcd_checks\tcd_disjoint\tcd_unions\tb_checks\tb_disjoint\tstatus\n";
 auto fits=[&](const Mask& used,int m,int n){vector<Mask>x,y;if(m)for(auto&z:a7)if(disjoint(used,z))x.push_back(z);if(n)for(auto&z:a8)if(disjoint(used,z))y.push_back(z);return mixed(x,y,m,n);};
 for(auto&[k,bs]:cases){auto[m,n,c,d]=k;vector<Mask> uu;uint64_t checks=0,ds=0;bool capped=false;nodes=0;
  try{for(int ci:byrank.at(c)){auto cm=literal(words.at(ci),0);for(int di:byrank.at(d))for(auto&dm:placements(di)){if(++checks>500000000)throw Budget{};if(!disjoint(cm,dm))continue;++ds;auto u=mergeMasks(cm,dm);if(fits(u,m,n))uu.push_back(u);if(uu.size()>1000000)throw Budget{};}}}catch(Budget&){capped=true;}
  sort(uu.begin(),uu.end());uu.erase(unique(uu.begin(),uu.end()),uu.end());
  cerr<<"CD "<<m<<" "<<n<<" "<<c<<" "<<d<<" unions "<<uu.size()<<" cap "<<capped<<endl;
  for(auto[b,bo]:bs){uint64_t bc=0,bd=0;bool found=false,unknown=capped;nodes=0;
   if(!capped)try{const auto& br=placements(bo);for(auto&u:uu){for(auto&w:br){if(++bc>500000000)throw Budget{};if(!disjoint(u,w))continue;++bd;if(fits(mergeMasks(u,w),m,n)){found=true;break;}}if(found)break;}}catch(Budget&){unknown=true;}
   cout<<b<<'\t'<<bo<<'\t'<<m<<'\t'<<n<<'\t'<<c<<'\t'<<d<<'\t'<<checks<<'\t'<<ds<<'\t'<<uu.size()<<'\t'<<bc<<'\t'<<bd<<'\t'<<(found?"possible":unknown?"unknown":"excluded")<<endl;
  }
 }
}
