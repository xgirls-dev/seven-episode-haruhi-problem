#include "u24-geometry.hpp"
using namespace u24;
struct Word{int rank,off,d,e,q;string w;};
array<int,N> qm,bm;int asize;uint64_t nodes;const uint64_t LIMIT=2000000;
struct Budget{};
Mask literal(const Word&r,int s){int p=s;Mask m{};add(m,cls[p]);auto put=[&](){require(!contains(m,cls[p]),"repeat");add(m,cls[p]);};for(char c:r.w){if(c=='A'){p=A[Right][p];put();}else if(c=='B'){p=bm[p];put();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];put();}}}require(sizeOf(m)==30+11*r.d-6*r.e+5*r.q,"size");return m;}
vector<Mask> place(const Word&r){vector<Mask> rel;auto m=literal(r,0);for(int s=0;s<N;++s){Mask v{};for(int c=0;c<C;++c)if(contains(m,c))add(v,normalize[s][c]);require(sizeOf(v)==sizeOf(m),"normalize");rel.push_back(v);}sort(rel.begin(),rel.end());rel.erase(unique(rel.begin(),rel.end()),rel.end());return rel;}
bool pack(const vector<Mask>& v,int left){if(++nodes>LIMIT)throw Budget{};if(left==0)return true;if(int(v.size())<left)return false;Mask u{};for(auto&x:v)u=mergeMasks(u,x);if(sizeOf(u)<asize*left)return false;if(left==1)return true;for(size_t i=0;i+left<=v.size();++i){vector<Mask> next;for(size_t j=i+1;j<v.size();++j)if(disjoint(v[i],v[j]))next.push_back(v[j]);if(pack(next,left-1))return true;}return false;}
int main(int argc,char**argv){
 require(argc==4,"words survivors A");int a=stoi(argv[3]);require(a==7||a==9,"A rank");int af=a==7?16123695:15293570;asize=a==7?52:74;geometry();
 array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
 map<int,Word> words;map<int,vector<int>> byrank;{ifstream f(argv[1]);string h;getline(f,h);Word r;while(f>>r.rank>>r.off>>r.d>>r.e>>r.q>>r.w){require(words.emplace(r.off,r).second,"word");byrank[r.rank].push_back(r.off);}}
 vector<Mask> ar=place(words.at(af));map<array<int,4>,vector<pair<int,int>>> groups;{ifstream f(argv[2]);string h;getline(f,h);int b,bo,c,d,e,g;while(f>>b>>bo>>c>>d>>e>>g)groups[{c,d,e,g}].push_back({b,bo});require(f.eof(),"parse");}
 map<int,vector<Mask>> cached;
 auto placements=[&](int i)->const vector<Mask>&{auto it=cached.find(i);if(it==cached.end())it=cached.emplace(i,place(words.at(i))).first;return it->second;};
 auto hasA=[&](const Mask& m){return any_of(ar.begin(),ar.end(),[&](const Mask& z){return disjoint(m,z);});};
 cout<<"b_rank\tb_offset\tc_rank\td_rank\te_rank\tf_rank\tcd_checks\tcd_disjoint\tcd_unions\tcde_checks\tcde_disjoint\tcde_unions\tcdef_checks\tcdef_disjoint\tcdef_unions\tquint_checks\tquint_disjoint\tstatus\n";
 for(auto&[cde,bs]:groups){
  auto[c,d,e,g]=cde;uint64_t checks=0,disj=0,tchecks=0,tdisj=0,qchecks=0,qdisj=0;vector<Mask> uu,vv,ww;bool cap=false;
  try{
   for(int ci:byrank.at(c)){auto cm=literal(words.at(ci),0);for(int di:byrank.at(d))for(auto&dm:placements(di)){
    if(++checks>500000000)throw Budget{};if(!disjoint(cm,dm))continue;++disj;auto m=mergeMasks(cm,dm);if(hasA(m))uu.push_back(m);if(uu.size()>1000000)throw Budget{};
   }}
   sort(uu.begin(),uu.end());uu.erase(unique(uu.begin(),uu.end()),uu.end());
   for(auto&u:uu)for(int ei:byrank.at(e))for(auto&em:placements(ei)){
    if(++tchecks>500000000)throw Budget{};if(!disjoint(u,em))continue;++tdisj;auto m=mergeMasks(u,em);if(hasA(m))vv.push_back(m);if(vv.size()>1000000)throw Budget{};
   }
   sort(vv.begin(),vv.end());vv.erase(unique(vv.begin(),vv.end()),vv.end());
   for(auto&v:vv)for(int gi:byrank.at(g))for(auto&gm:placements(gi)){
    if(++qchecks>500000000)throw Budget{};if(!disjoint(v,gm))continue;++qdisj;auto m=mergeMasks(v,gm);if(hasA(m))ww.push_back(m);if(ww.size()>1000000)throw Budget{};
   }
   sort(ww.begin(),ww.end());ww.erase(unique(ww.begin(),ww.end()),ww.end());
  }catch(Budget&){cap=true;}
  cerr<<"CDEF "<<c<<" "<<d<<" "<<e<<" "<<g<<" unions "<<uu.size()<<" "<<vv.size()<<" "<<ww.size()<<" cap "<<cap<<endl;
  for(auto[b,bo]:bs){
   bool found=false,unknown=cap;uint64_t t=0,td=0;
   if(!cap){try{auto&br=placements(bo);for(auto&v:ww){for(auto&bm:br){
    if(++t>500000000)throw Budget{};if(!disjoint(v,bm))continue;++td;auto m=mergeMasks(v,bm);if(hasA(m)){found=true;break;}
   }if(found)break;}}catch(Budget&){unknown=true;}}
   cout<<b<<'\t'<<bo<<'\t'<<c<<'\t'<<d<<'\t'<<e<<'\t'<<g<<'\t'<<checks<<'\t'<<disj<<'\t'<<uu.size()<<'\t'<<tchecks<<'\t'<<tdisj<<'\t'<<vv.size()<<'\t'<<qchecks<<'\t'<<qdisj<<'\t'<<ww.size()<<'\t'<<t<<'\t'<<td<<'\t'<<(found?"possible":unknown?"unknown":"excluded")<<endl;
  }
  cached.clear();
 }
}
