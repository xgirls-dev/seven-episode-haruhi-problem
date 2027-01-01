#include "u24-geometry.hpp"
#include <functional>
using namespace u24;
struct Word{int rank,off,d,e,q;string w;};
array<int,N> qm,bm;
#ifdef LITERAL_ORACLE
uint16_t forwardClass[N][C];
#endif
Mask literal(const Word&r,int s){int p=s;Mask m{};add(m,cls[p]);auto put=[&](){require(!contains(m,cls[p]),"repeat");add(m,cls[p]);};for(char c:r.w){if(c=='A'){p=A[Right][p];put();}else if(c=='B'){p=bm[p];put();}else if(c=='q'){p=qm[p];require(contains(m,cls[p]),"q merge");}else{require(c>='0'&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];put();}}}require(sizeOf(m)==30+11*r.d-6*r.e+5*r.q,"size");return m;}
vector<Mask> place(const Word&r){
 vector<Mask> out;out.reserve(N);
#ifdef LITERAL_ORACLE
 auto m=literal(r,0);vector<int> classes;for(int c=0;c<C;++c)if(contains(m,c))classes.push_back(c);for(int s=0;s<N;++s){Mask v{};for(int c:classes)add(v,forwardClass[s][c]);out.push_back(v);}
#else
 auto m=literal(r,0);vector<int> classes;for(int c=0;c<C;++c)if(contains(m,c))classes.push_back(c);for(int s=0;s<N;++s){Mask v{};for(int c:classes)add(v,normalize[s][c]);out.push_back(v);}
#endif
 sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());return out;
}

int main(int argc,char**argv){
 require(argc==3,"words five-rank tuples");geometry();array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
#ifdef LITERAL_ORACLE
 auto action=[&](int s,int t){State x;for(int i=0;i<7;++i)x[i]=states[s][states[t][i]];return ids[code(x)];};
 for(int s=0;s<N;++s){
  require(action(s,O[Right][0])==O[Right][s],"O equivariance");
  require(action(s,A[Right][0])==A[Right][s],"A equivariance");
  require(action(s,bm[0])==bm[s],"B equivariance");
  require(action(s,qm[0])==qm[s],"q equivariance");
  for(int c=0;c<C;++c){forwardClass[s][c]=cls[action(s,c)];require(normalize[s][forwardClass[s][c]]==c,"forward inverse table");}
 }
#endif
 map<int,vector<Word>> words;map<int,int> sz;
 {ifstream f(argv[1]);string h;getline(f,h);Word r;while(f>>r.rank>>r.off>>r.d>>r.e>>r.q>>r.w){words[r.rank].push_back(r);int z=sizeOf(literal(r,0));require(!sz.count(r.rank)||sz[r.rank]==z,"rank size");sz[r.rank]=z;}require(f.eof(),"words");}
 vector<array<int,5>> triples;{ifstream f(argv[2]);string h;getline(f,h);array<int,5> r;while(f>>r[0]>>r[1]>>r[2]>>r[3]>>r[4]){require(is_sorted(r.begin(),r.end()),"rank order");triples.push_back(r);}require(f.eof(),"triples");}
 cout<<"r0\tr1\tr2\tr3\tr4\tmask_tests\tnodes\tstatus"<<endl;
 struct Cached {shared_ptr<vector<Mask>> value;uint64_t tick;};
 map<int,Cached> cache;uint64_t tick=0,bytes=0;const uint64_t cache_limit=128ull*1024*1024;
 auto rankMasks=[&](int z){
  auto it=cache.find(z);if(it!=cache.end()){it->second.tick=++tick;return it->second.value;}
  auto v=make_shared<vector<Mask>>();for(auto&w:words.at(z)){auto p=place(w);v->insert(v->end(),p.begin(),p.end());}sort(v->begin(),v->end());v->erase(unique(v->begin(),v->end()),v->end());v->shrink_to_fit();uint64_t sz=uint64_t(v->capacity())*sizeof(Mask);
  while(!cache.empty() && bytes+sz>cache_limit){auto cold=min_element(cache.begin(),cache.end(),[](auto&a,auto&b){return a.second.tick<b.second.tick;});bytes-=uint64_t(cold->second.value->capacity())*sizeof(Mask);cache.erase(cold);}
  if(sz<=cache_limit){cache.emplace(z,Cached{v,++tick});bytes+=sz;}
  return v;
 };

 const uint64_t limit=100000000;
 struct Slot{int rank;vector<const Mask*> masks;Mask uni{};};
 map<pair<int,int>,shared_ptr<vector<uint32_t>>> initialCache;uint64_t initialBytes=0;const uint64_t initialLimit=64ull*1024*1024;
 for(auto t:triples){
  array<int,5> r=t;stable_sort(r.begin(),r.end(),[&](int a,int b){auto x=words.at(a).size(),y=words.at(b).size();return x!=y?x<y:sz.at(a)>sz.at(b);});stable_sort(r.begin()+1,r.end(),[&](int a,int b){return sz.at(a)>sz.at(b);});
  vector<shared_ptr<vector<Mask>>> groups;for(int i=1;i<5;++i)groups.push_back(rankMasks(r[i]));
  uint64_t tests=0,nodes=0;bool cap=false;
  auto compatible=[&](const Mask&a,const Mask&b){if(++tests>limit){cap=true;return false;}return disjoint(a,b);};
  function<bool(vector<Slot>&)> search=[&](vector<Slot>& slots){
   if(++nodes>500000||cap){cap=true;return false;}if(slots.empty())return true;
   int n=slots.size();vector<Mask> unions(n);
   for(int i=0;i<n;++i){if(slots[i].masks.empty())return false;unions[i]=slots[i].uni;}
   for(int bits=1;bits<(1<<n);++bits){Mask u{};int need=0;for(int i=0;i<n;++i)if(bits>>i&1){u=mergeMasks(u,unions[i]);need+=sz.at(slots[i].rank);}if(sizeOf(u)<need)return false;}
   if(n==1)return true;
   int choose=min_element(slots.begin(),slots.end(),[](auto&a,auto&b){return a.masks.size()<b.masks.size();})-slots.begin();
   for(auto m:slots[choose].masks){vector<Slot> next;bool fail=false;
    for(int j=0;j<n;++j)if(j!=choose){Slot v{slots[j].rank,{}};for(auto z:slots[j].masks){if(slots[j].rank==slots[choose].rank && !(*m<*z))continue;if(compatible(*m,*z)){v.masks.push_back(z);v.uni=mergeMasks(v.uni,*z);}if(cap)break;}if(v.masks.empty()||cap){fail=true;break;}next.push_back(move(v));}
    if(cap)return false;if(!fail&&search(next))return true;if(cap)return false;
   }return false;
  };
  bool possible=false;for(auto&w:words.at(r[0])){Mask am=literal(w,0);vector<Slot> slots;bool fail=false;for(int i=0;i<4;++i){Slot v{r[i+1],{}};auto key=make_pair(w.off,r[i+1]);auto it=initialCache.find(key);shared_ptr<vector<uint32_t>> ix;
    if(it!=initialCache.end())ix=it->second;
    else{ix=make_shared<vector<uint32_t>>();for(uint32_t k=0;k<groups[i]->size();++k){if(compatible(am,(*groups[i])[k]))ix->push_back(k);if(cap)break;}if(cap){fail=true;break;}ix->shrink_to_fit();uint64_t bytes=ix->capacity()*sizeof(uint32_t);if(bytes<=initialLimit){if(initialBytes+bytes>initialLimit){initialCache.clear();initialBytes=0;}initialCache.emplace(key,ix);initialBytes+=bytes;}}
    for(uint32_t k:*ix){const Mask& m=(*groups[i])[k];v.masks.push_back(&m);v.uni=mergeMasks(v.uni,m);}
    if(v.masks.empty()||cap){fail=true;break;}slots.push_back(move(v));}if(cap)break;if(!fail&&search(slots)){possible=true;break;}if(cap)break;}
  for(int x:t)cout<<x<<'\t';cout<<tests<<'\t'<<nodes<<'\t'<<(possible?"possible":cap?"unknown":"excluded")<<endl;
 }
}
