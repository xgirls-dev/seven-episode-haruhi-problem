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
 for(int s=0;s<N;++s)out.push_back(literal(r,s));
#else
 auto m=literal(r,0);vector<int> classes;for(int c=0;c<C;++c)if(contains(m,c))classes.push_back(c);for(int s=0;s<N;++s){Mask v{};for(int c:classes)add(v,normalize[s][c]);out.push_back(v);}
#endif
 sort(out.begin(),out.end());out.erase(unique(out.begin(),out.end()),out.end());return out;
}

int main(int argc,char**argv){
 require(argc==3,"words six-rank tuples");geometry();array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];}
#ifdef LITERAL_ORACLE
 // Independently construct forward symbol actions directly from states.
 // All four block moves are position permutations, so they commute with
 // every symbol relabeling; verify their full state tables against the
 // relabeling of each identity move. Rotation-class actions are verified
 // against the separately constructed inverse normalization table.
 auto action=[&](int s,int t){State x;for(int i=0;i<7;++i)x[i]=states[s][states[t][i]];return ids[code(x)];};
 for(int s=0;s<N;++s){
  require(action(s,O[Right][0])==O[Right][s],"O equivariance");
  require(action(s,A[Right][0])==A[Right][s],"A equivariance");
  require(action(s,bm[0])==bm[s],"B equivariance");
  require(action(s,qm[0])==qm[s],"q equivariance");
  for(int c=0;c<C;++c){
   forwardClass[s][c]=cls[action(s,c)];
   require(normalize[s][forwardClass[s][c]]==c,"forward inverse table");
  }
 }
#endif
 map<int,vector<Word>> words;map<int,int> sz;
 {ifstream f(argv[1]);string h;getline(f,h);Word r;while(f>>r.rank>>r.off>>r.d>>r.e>>r.q>>r.w){words[r.rank].push_back(r);int z=sizeOf(literal(r,0));require(!sz.count(r.rank)||sz[r.rank]==z,"rank size");sz[r.rank]=z;}require(f.eof(),"words");}
 vector<array<int,6>> triples;{ifstream f(argv[2]);string h;getline(f,h);array<int,6> r;while(f>>r[0]>>r[1]>>r[2]>>r[3]>>r[4]>>r[5]){require(is_sorted(r.begin(),r.end()),"rank order");triples.push_back(r);}require(f.eof(),"triples");}
 cout<<"r0\tr1\tr2\tr3\tr4\tr5\tmask_tests\tnodes\tstatus"<<endl;
 const uint64_t limit=5000000000ull;
 struct Index {const vector<Mask>* universe=nullptr;vector<uint64_t> inverted;map<Mask,vector<uint32_t>> rootMemo;size_t memoBytes=0;};
 struct Slot {int rank; vector<const Mask*> masks; Mask uni{};shared_ptr<Index> index;};
 struct Group {vector<Mask> g;shared_ptr<Index> ix;Mask uni{};};
 struct Cached{shared_ptr<Group> value;uint64_t bytes,tick;};
 map<pair<int,int>,Cached> cache;
 uint64_t cachedBytes=0,tick=0;
 using PrefixAlive=array<uint64_t,(N+63)/64>;
 struct AnchorActionCache{vector<PrefixAlive> allowed;vector<uint8_t> ready;Mask anchor;uint64_t tick;};
 map<int,AnchorActionCache> anchorActions;
 map<int,vector<vector<uint16_t>>> identityPrefixMasks;
 auto filtered=[&](int z,const Word& anchor,const Mask& am){
   auto key=make_pair(z,anchor.off);auto it=cache.find(key);if(it!=cache.end()){it->second.tick=++tick;return it->second.value;}
   auto v=make_shared<Group>();size_t nextCompact=65536;
   auto emit=[&](const Mask&m){
    v->g.push_back(m);
    if(v->g.size()>=nextCompact){
     sort(v->g.begin(),v->g.end());v->g.erase(unique(v->g.begin(),v->g.end()),v->g.end());nextCompact=v->g.size()+max<size_t>(65536,v->g.size()/2);
    }
   };
   // Exact shared-prefix filtering of a large rank's identity masks.
   // The same action predicate is applied to every class in every word;
   // an empty action intersection excludes the entire identical prefix group.
   if(words.at(z).size()>32){
    using Alive=array<uint64_t,(N+63)/64>;
    auto[mi,fresh]=identityPrefixMasks.try_emplace(z);
    auto&masks=mi->second;
    if(fresh){array<uint32_t,C> freq{};
      for(auto&w:words.at(z)){auto m=literal(w,0);vector<uint16_t> cs;for(int c=0;c<C;++c)if(contains(m,c)){cs.push_back(c);++freq[c];}masks.push_back(move(cs));}
      for(auto&cs:masks)sort(cs.begin(),cs.end(),[&](int a,int b){return freq[a]!=freq[b]?freq[a]>freq[b]:a<b;});
      sort(masks.begin(),masks.end());masks.erase(unique(masks.begin(),masks.end()),masks.end());}
    auto ai=anchorActions.find(anchor.off);
    if(ai==anchorActions.end()){
      if(anchorActions.size()>=24){auto cold=min_element(anchorActions.begin(),anchorActions.end(),[](auto&a,auto&b){return a.second.tick<b.second.tick;});anchorActions.erase(cold);}
      ai=anchorActions.emplace(anchor.off,AnchorActionCache{vector<PrefixAlive>(C),vector<uint8_t>(C,0),am,++tick}).first;
    }else{require(ai->second.anchor==am,"cached anchor identity");ai->second.tick=++tick;}
    auto&allowed=ai->second.allowed;auto&ready=ai->second.ready;
    auto xclass=[&](int st,int c){
#ifdef LITERAL_ORACLE
      return int(forwardClass[st][c]);
#else
      return int(normalize[st][c]);
#endif
    };
    auto get=[&](int c)->const Alive&{if(!ready[c]){auto&v=allowed[c];v.fill(0);for(int st=0;st<N;++st)if(!contains(am,xclass(st,c)))v[st/64]|=uint64_t(1)<<(st%64);ready[c]=1;}return allowed[c];};
    function<void(size_t,size_t,size_t,const Alive&)> visit=[&](size_t lo,size_t hi,size_t depth,const Alive&alive){
      require(lo<hi,"nonempty prefix");
      if(depth==masks[lo].size()){
       require(hi==lo+1,"unique identity masks");
       for(size_t k=0;k<alive.size();++k){uint64_t bits=alive[k];while(bits){int st=int(k*64+countr_zero(bits));require(st<N,"valid action");Mask q{};for(int c:masks[lo])add(q,xclass(st,c));require(disjoint(am,q),"prefix anchor disjoint");emit(q);bits&=bits-1;}}
       return;
      }
      int count=0;for(uint64_t bits:alive)count+=popcount(bits);
      while(lo<hi){int c=masks[lo][depth];size_t end=lo+1;while(end<hi&&masks[end][depth]==c)++end;Alive next{};bool any=false;
       if(count<=64){for(size_t k=0;k<alive.size();++k){uint64_t bits=alive[k];while(bits){int st=int(k*64+countr_zero(bits));require(st<N,"valid action");if(!contains(am,xclass(st,c))){next[k]|=uint64_t(1)<<(st%64);any=true;}bits&=bits-1;}}}
       else{const auto&g=get(c);for(size_t k=0;k<alive.size();++k){next[k]=alive[k]&g[k];any|=next[k]!=0;}}
       if(any)visit(lo,end,depth+1,next);lo=end;
      }
    };
    Alive alive;alive.fill(~uint64_t(0));if(N%64)alive.back()=(uint64_t(1)<<(N%64))-1;
    visit(0,masks.size(),0,alive);
   }else{
   for(auto&w:words.at(z)){
    auto m=literal(w,0);vector<int> cs;for(int c=0;c<C;++c)if(contains(m,c))cs.push_back(c);
    for(int st=0;st<N;++st){Mask q{};bool alive=true;
      for(int c:cs){
#ifdef LITERAL_ORACLE
        int x=forwardClass[st][c];
#else
        int x=normalize[st][c];
#endif
        if(contains(am,x)){alive=false;break;}add(q,x);
      }
      if(alive)emit(q);
    }
   }
   }
   sort(v->g.begin(),v->g.end());v->g.erase(unique(v->g.begin(),v->g.end()),v->g.end());v->g.shrink_to_fit();for(const auto&m:v->g)v->uni=mergeMasks(v->uni,m);
   uint64_t bytes=v->g.capacity()*sizeof(Mask);
   if(bytes<=128ull*1024*1024){
    while(!cache.empty()&&cachedBytes+bytes>128ull*1024*1024){auto cold=min_element(cache.begin(),cache.end(),[](auto&a,auto&b){return a.second.tick<b.second.tick;});cachedBytes-=cold->second.bytes;cache.erase(cold);}
    cache.emplace(key,Cached{v,bytes,++tick});cachedBytes+=bytes;
   }
   return v;
 };
 auto indexFor=[&](Group&g){if(g.ix)return g.ix;auto ix=make_shared<Index>();ix->universe=&g.g;
   size_t blocks=(g.g.size()+63)/64;ix->inverted.assign(blocks*C,0);
   for(size_t k=0;k<g.g.size();++k){const auto&m=g.g[k];for(int i=0;i<12;++i){uint64_t w=m[i];while(w){int bit=countr_zero(w),c=64*i+bit;require(c<C,"class index");ix->inverted[(k/64)*C+c]|=uint64_t(1)<<(k%64);w&=w-1;}}}
   g.ix=ix;return ix;
 };
 map<int,vector<vector<uint16_t>>> identityLists;
 auto lists=[&](int rank)->const vector<vector<uint16_t>>&{
  auto[it,fresh]=identityLists.try_emplace(rank);
  if(fresh)for(const auto&w:words.at(rank)){Mask m=literal(w,0);vector<uint16_t> cs;for(int c=0;c<C;++c)if(contains(m,c))cs.push_back(c);it->second.push_back(move(cs));}
  if(fresh){auto&v=it->second;sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());
   // Every list is the same literal identity-mask class set as before.
   // Put common classes first to share longer exact prefix intersections.
   array<uint64_t,C> freq{};for(const auto&cs:v)for(int c:cs)++freq[c];
   for(auto&cs:v)sort(cs.begin(),cs.end(),[&](int a,int b){return freq[a]!=freq[b]?freq[a]>freq[b]:a<b;});
   sort(v.begin(),v.end());
  }
  return it->second;
 };
 constexpr int PWORDS=(N+63)/64;
 // For each normalized class c and actual class x, enumerate all seven
 // symbol relabelings sending c to x. The two constructions use the
 // independently checked inverse and forward actions respectively.
 vector<array<uint16_t,7>> actions(C*C);vector<uint8_t> actionCount(C*C,0);
 for(int c=0;c<C;++c)for(int st=0;st<N;++st){
#ifdef LITERAL_ORACLE
  int x=forwardClass[st][c];
#else
  int x=normalize[st][c];
#endif
  size_t k=size_t(c)*C+x;require(actionCount[k]<7,"action multiplicity");actions[k][actionCount[k]++]=st;
 }
 require(all_of(actionCount.begin(),actionCount.end(),[](uint8_t n){return n==7;}),"seven placements per class");
 for(auto t:triples){
  array<int,6> all=t;
  auto strength=[&](int z){return int(sz.at(z))-8*int(bit_width(words.at(z).size()-1));};
  auto at=min_element(all.begin(),all.end(),[&](int a,int b){if(strength(a)!=strength(b))return strength(a)>strength(b);return a<b;});iter_swap(all.begin(),at);
  auto dt=max_element(all.begin()+1,all.end());iter_swap(all.end()-1,dt);
  array<int,5> r{all[0],all[1],all[2],all[3],all[4]};int deferred=all[5];
  stable_sort(r.begin()+1,r.end(),[&](int a,int b){return words.at(a).size()!=words.at(b).size()?words.at(a).size()<words.at(b).size():sz.at(a)>sz.at(b);});
  uint64_t tests=0,nodes=0;bool cap=false;
  auto compatible=[&](const Mask&a,const Mask&b){if(++tests>limit){cap=true;return false;}return disjoint(a,b);};
  auto canPlace=[&](const Mask&used,const vector<const Mask*>* last){
   if(C-sizeOf(used)<sz.at(deferred))return false;
   vector<int> free;for(int c=0;c<C;++c)if(!contains(used,c))free.push_back(c);
   vector<array<uint64_t,PWORDS>> allowed(C);vector<uint8_t> ready(C,0);
   auto get=[&](int c)->const array<uint64_t,PWORDS>&{
    if(!ready[c]){auto&v=allowed[c];v.fill(0);for(int x:free)for(int st:actions[size_t(c)*C+x])v[st/64]|=uint64_t(1)<<(st%64);ready[c]=1;}
    return allowed[c];
   };
   const auto& rows=lists(deferred);require(!rows.empty(),"deferred identity masks");
   using Alive=array<uint64_t,PWORDS>;
   // Lexicographic prefix groups represent precisely the union of the individual
   // identity words. An empty action intersection excludes every descendant.
   function<bool(size_t,size_t,size_t,const Alive&)> visit=[&](size_t lo,size_t hi,size_t depth,const Alive& alive){
     require(lo<hi,"nonempty prefix group");
     if(depth==rows[lo].size()){
       require(hi==lo+1,"unique identity masks");if(!last)return true;
       const auto&cs=rows[lo];vector<Mask> survivors;
       for(int k=0;k<PWORDS;++k){uint64_t v=alive[k];while(v){int st=64*k+countr_zero(v);require(st<N,"alive action");Mask m{};
         for(int c:cs){
#ifdef LITERAL_ORACLE
           add(m,forwardClass[st][c]);
#else
           add(m,normalize[st][c]);
#endif
         }
         require(disjoint(m,used),"deferred relative mask");survivors.push_back(m);v&=v-1;
       }}
       sort(survivors.begin(),survivors.end());survivors.erase(unique(survivors.begin(),survivors.end()),survivors.end());
       for(auto&m:survivors)for(auto z:*last){if(compatible(m,*z))return true;if(cap)return false;}return false;
     }
     while(lo<hi){int c=rows[lo][depth];size_t end=lo+1;
       while(end<hi && rows[end][depth]==c)++end;
       if(++tests>limit){cap=true;return false;}
       Alive next{};bool any=false;int aliveCount=0;for(uint64_t bits:alive)aliveCount+=popcount(bits);
       // Sparse prefixes use the same exact action predicate directly instead
       // of constructing an entire class-relabeling bitset for a few actions.
       if(aliveCount<=64){for(int k=0;k<PWORDS;++k){uint64_t bits=alive[k];while(bits){int st=64*k+countr_zero(bits);require(st<N,"sparse action");
#ifdef LITERAL_ORACLE
         int x=forwardClass[st][c];
#else
         int x=normalize[st][c];
#endif
         if(!contains(used,x)){next[k]|=uint64_t(1)<<(st%64);any=true;}bits&=bits-1;
       }}}
       else{const auto&v=get(c);for(int k=0;k<PWORDS;++k){next[k]=alive[k]&v[k];any|=next[k]!=0;}}
       if(any&&visit(lo,end,depth+1,next))return true;if(cap)return false;lo=end;
     }return false;
   };
   Alive alive;alive.fill(~uint64_t(0));if(N%64)alive.back()=(uint64_t(1)<<(N%64))-1;
   if(visit(0,rows.size(),0,alive))return true;
   return false;
  };
  function<bool(vector<Slot>&,const Mask&)> search=[&](vector<Slot>& slots,const Mask&used){
   if(++nodes>20000000||cap){cap=true;return false;}if(slots.empty())return canPlace(used,nullptr);
   int n=slots.size();vector<Mask> unions(n);
   for(int i=0;i<n;++i){if(slots[i].masks.empty())return false;unions[i]=slots[i].uni;}
   for(int bits=1;bits<(1<<n);++bits){Mask u{};int need=0;for(int i=0;i<n;++i)if(bits>>i&1){u=mergeMasks(u,unions[i]);need+=sz.at(slots[i].rank);}if(sizeOf(u)<need)return false;}

   if(n==1){
     // With a small final explicit domain, test each exact complement directly.
     // This preserves every possible pair, but the tighter free-class set can
     // eliminate the deferred identity words after fewer prefix intersections.
     if(slots[0].masks.size()<=256){for(auto m:slots[0].masks){if(canPlace(mergeMasks(used,*m),nullptr))return true;if(cap)return false;}return false;}
     return canPlace(used,&slots[0].masks);
   }
   int choose=min_element(slots.begin(),slots.end(),[](auto&a,auto&b){return a.masks.size()<b.masks.size();})-slots.begin();
   vector<int> order;for(int j=0;j<n;++j)if(j!=choose)order.push_back(j);
   stable_sort(order.begin(),order.end(),[&](int a,int b){return slots[a].masks.size()<slots[b].masks.size();});
   for(auto m:slots[choose].masks){vector<Slot> next;bool fail=false;
    for(int j:order){Slot v{slots[j].rank,{}};v.index=slots[j].index;
     // Smaller domains first: reject before scanning a large domain if a smaller one has no compatible placement.
     auto &domain=slots[j].masks;bool same=slots[j].rank==slots[choose].rank;
     // At the root all domains are the full anchor-filtered rank mask sets.
     // Cache the rank's complete disjoint index list for a chosen source mask.
     // Cache keys store the mask value, not a pointer to a possibly evicted group.
     if(n==4 && v.index && domain.size()==v.index->universe->size()){
       auto& ix=*v.index;const auto&universe=*ix.universe;size_t blocks=(universe.size()+63)/64;
       if(same){auto it=upper_bound(domain.begin(),domain.end(),m,[](const Mask*x,const Mask*y){return *x<*y;});tests+=domain.end()-it;}
       else tests+=domain.size();
       if(tests>limit){cap=true;fail=true;break;}
       auto hit=ix.rootMemo.find(*m);
       if(hit==ix.rootMemo.end()){
        vector<uint32_t> good;vector<int> cs;for(int i=0;i<12;++i){uint64_t w=(*m)[i];while(w){int c=i*64+countr_zero(w);require(c<C,"chosen class");cs.push_back(c);w&=w-1;}}
        for(size_t k=0;k<blocks;++k){uint64_t keep=~uint64_t(0);if(k+1==blocks&&universe.size()%64)keep=(uint64_t(1)<<(universe.size()%64))-1;
          const uint64_t* forbidden=ix.inverted.data()+k*C;for(int c:cs){keep&=~forbidden[c];if(!keep)break;}
          while(keep){size_t z=64*k+countr_zero(keep);require(z<universe.size(),"retained index");good.push_back(z);keep&=keep-1;}
        }
        good.shrink_to_fit();size_t bytes=good.capacity()*sizeof(uint32_t)+sizeof(Mask)+128;
        if(ix.memoBytes+bytes>2ull*1024*1024){ix.rootMemo.clear();ix.memoBytes=0;}
        hit=ix.rootMemo.emplace(*m,move(good)).first;ix.memoBytes+=bytes;
       }
       for(uint32_t z:hit->second){const Mask*ptr=&universe[z];if(same&&!(*m<*ptr))continue;v.masks.push_back(ptr);v.uni=mergeMasks(v.uni,*ptr);}
     }else      if(v.index && domain.size()>=256 && domain.size()*8 >= v.index->universe->size()){
       const auto&universe=*v.index->universe;size_t blocks=(universe.size()+63)/64;
       vector<uint64_t> alive(blocks,0);uint64_t count=0;
       for(auto z:domain){if(same&&!(*m<*z))continue;size_t k=z-universe.data();require(k<universe.size(),"mask index");alive[k/64]|=uint64_t(1)<<(k%64);++count;}
       tests+=count;if(tests>limit){cap=true;fail=true;break;}
       vector<int> cs;for(int i=0;i<12;++i){uint64_t w=(*m)[i];while(w){int c=i*64+countr_zero(w);require(c<C,"chosen class");cs.push_back(c);w&=w-1;}}
       for(size_t k=0;k<blocks;++k){uint64_t keep=alive[k];if(!keep)continue;const uint64_t* forbidden=v.index->inverted.data()+k*C;
         for(int c:cs){keep&=~forbidden[c];if(!keep)break;}
         while(keep){size_t z=64*k+countr_zero(keep);require(z<universe.size(),"retained mask");const Mask* ptr=&universe[z];v.masks.push_back(ptr);v.uni=mergeMasks(v.uni,*ptr);keep&=keep-1;}
       }
     }else for(auto z:domain){if(same&&!(*m<*z))continue;if(compatible(*m,*z)){v.masks.push_back(z);v.uni=mergeMasks(v.uni,*z);}if(cap)break;}
     if(v.masks.empty()||cap){fail=true;break;}
     // Every subset of already-built domains must have enough union classes.
     int nprev=next.size();
     for(int bits=0;bits<(1<<nprev);++bits){Mask u=v.uni;int need=sz.at(v.rank);for(int k=0;k<nprev;++k)if(bits>>k&1){u=mergeMasks(u,next[k].uni);need+=sz.at(next[k].rank);}if(sizeOf(u)<need){fail=true;break;}}
     if(fail)break;next.push_back(move(v));
    }
    if(cap)return false;if(!fail&&search(next,mergeMasks(used,*m)))return true;if(cap)return false;
   }return false;
  };
  bool possible=false;
  for(const auto& anchor:words.at(r[0])){Mask am=literal(anchor,0);vector<shared_ptr<Group>> groups;bool fail=false;
    // Cache the exact union of each full anchor-filtered domain. Check
    // required domains and their unions before constructing incidence indices
    // or pointer vectors. Reordering allocation cannot change search scope.
    for(int i=1;i<5;++i){auto g=filtered(r[i],anchor,am);if(g->g.empty()){fail=true;break;}
      int nprev=groups.size();for(int bits=0;bits<(1<<nprev);++bits){Mask u=g->uni;int need=sz.at(r[i]);for(int k=0;k<nprev;++k)if(bits>>k&1){u=mergeMasks(u,groups[k]->uni);need+=sz.at(r[k+1]);}if(sizeOf(u)<need){fail=true;break;}}
      if(fail)break;groups.push_back(g);
    }
    if(!fail){vector<Slot> slots;for(int i=0;i<4;++i){auto g=groups[i];Slot v{r[i+1],{}};v.uni=g->uni;if(g->g.size()>=256)v.index=indexFor(*g);v.masks.reserve(g->g.size());for(const auto&m:g->g)v.masks.push_back(&m);slots.push_back(move(v));}
      if(search(slots,am)){possible=true;break;}}
    if(cap)break;
  }
  for(int x:t)cout<<x<<'\t';cout<<tests<<'\t'<<nodes<<'\t'<<(possible?"possible":cap?"unknown":"excluded")<<endl;
 }
}
