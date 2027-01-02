#include <unordered_map>
#include <sstream>
#include <ctime>
#include <unordered_set>
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <charconv>
#include <string_view>
#include <type_traits>
#include <cstring>
#include <cstring>
#include "u24-geometry.hpp"
#include <chrono>
#include <unistd.h>
#include <sys/wait.h>
#include <cerrno>
#include <deque>
#include <cstdio>
using namespace u24;

namespace {
constexpr int MaxU=60,MaxE=16,MaxQ=16,MaxBn=6;
int U,E,Bn,Q;
bool orient=true,census=false,anchorMode=false,specialAnchorMode=false;
bool directSpecialAnchor=false;
int specialLo=1,specialHi=1,secondLo=0,secondHi=0,specialNeed=0;
array<vector<array<int,4>>,MaxBn+1> specialSums;
int specialTag(int r){
    if(!specialAnchorMode)return 0;
    if(specialLo<=r&&r<=specialHi)return 1;
    if(secondLo&&secondLo<=r&&r<=secondHi)return 2;
    return 0;
}
int specialThreshold(){return max(specialHi,secondHi);}
uint16_t bestMin[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1]{};
int revState[N],revClass[C],anchorRight=0;
State anchorFrame{0,1,2,3,4,5,6};
vector<int> roots,rankOf;
int maxRank[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1]{};
int low=0,high=-1,pattern=-1,rootSeconds=0,minRank=0;
int firstJ=0,firstT=-1,blockLo=-1,blockHi=-1;
vector<int> firstBlockIndices;bool firstBlockListActive=false;
uint64_t ticks=0;
clock_t deadline;
struct RootBudget{};
vector<pair<int,int>> trace;
struct Block {int d,e,q; string_view word;};
struct Shape {Mask mask; uint16_t end;};
struct Variant {Mask mask; int end;};
vector<Block> bank,kept;
struct ShapeStore {
 vector<Shape> local;const Shape* mapped=nullptr;size_t count=0;
 void reserve(size_t n){local.reserve(n);}void push_back(const Shape& s){local.push_back(s);}
 const Shape& operator[](size_t i)const{return mapped?mapped[i]:local[i];}
 void load(const char* path,size_t n){static_assert(is_trivially_copyable_v<Shape>);int fd=open(path,O_RDONLY|O_CLOEXEC);require(fd>=0,"shape file open");struct stat st{};require(fstat(fd,&st)==0&&size_t(st.st_size)==n*sizeof(Shape),"shape file size");void* p=mmap(nullptr,n*sizeof(Shape),PROT_READ,MAP_SHARED,fd,0);close(fd);require(p!=MAP_FAILED,"shape map");mapped=static_cast<const Shape*>(p);count=n;}
 ~ShapeStore(){if(mapped)munmap(const_cast<Shape*>(mapped),count*sizeof(Shape));}
} shapes;
uint16_t invClass[N][C];
vector<Mask> common[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1];
vector<Mask> coarse[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1];
struct PrefixNode {Mask mask;int lo,hi,after;};
map<array<int,4>,vector<PrefixNode>> prefixTrees;

bool ready[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1]{};
vector<int> bridge[7][N];
int ids[117649];
vector<int> options[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1];
bool optionsReady[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1]{};
map<array<int,3>,vector<int>> profileGroups;
bool reachable[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1]{};
uint64_t visits[MaxBn]{};
int qmove[N],bmove[N];
int code(State p){int a=0;for(int j=0;j<6;++j)a=a*7+p[j];return a;}

void init(){
    geometry();
    require(states[0]==State{0,1,2,3,4,5,6},"identity phase");
    for(int i=0;i<N;++i)ids[code(states[i])]=i;
    for(int i=0;i<N;++i){
        const auto s=states[i];
        qmove[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];
        bmove[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];
        require(cls[qmove[i]]==cls[i],"q map");
    }
    auto rev=[](int i){auto s=states[i];reverse(s.begin(),s.begin()+6);return ids[code(s)];};
    for(int s=0;s<N;++s)revState[s]=rev(s);
    for(int c=0;c<C;++c)revClass[c]=cls[rev(c)];
    for(int c=0;c<C;++c)require(revClass[revClass[c]]==c,"reverse class involution");
    for(int s=0;s<N;++s){
        require(revState[revState[s]]==s,"reverse state involution");
        require(cls[rev(s)]==cls[rev(cls[s])],"reverse classes");
        require(O[Right][rev(O[Right][s])]==rev(s),"reverse O");
        require(A[Right][rev(A[Right][s])]==rev(s),"reverse A");
        require(bmove[rev(bmove[s])]==rev(s),"reverse B");
        require(qmove[rev(qmove[s])]==rev(s),"reverse q");
    }
    for(int j=3;j<=6;++j){
        vector<State> relative;
        for(auto t:states){
            bool ok=true;
            for(int i=0;i<6-j;++i)if(t[i]!=j+i){ok=false;break;}
            if(!ok)continue;
            int stream[12]{0,1,2,3,4,5};
            for(int i=0;i<j;++i)stream[6+i]=t[6-j+i];
            for(int cut=1;cut<j;++cut){
                unsigned letters=0;
                for(int i=cut;i<cut+6;++i)letters|=1u<<stream[i];
                if(popcount(letters)==6){ok=false;break;}
            }
            if(ok)relative.push_back(t);
        }
        require(relative.size()==size_t(j==3?8:j==4?44:j==5?296:2312),"join cardinality");
        cout<<"joins "<<j<<" "<<relative.size()<<endl;
        for(int s=0;s<N;++s){
            for(auto t:relative){
                for(auto& x:t)x=states[s][x];
                int v=ids[code(t)];
                require(states[v]==t,"join mapping");
                bridge[j][s].push_back(v);
            }
        }
        for(int s=0;s<N;++s)sort(bridge[j][s].begin(),bridge[j][s].end());
        for(int s=0;s<N;++s)for(int t:bridge[j][s]){
            const auto& other=bridge[j][rev(t)];
            require(binary_search(other.begin(),other.end(),rev(s)),"reverse bridge");
        }
    }
}

bool specialCan(int n,int d,int e,int q,int needSpecial,int threshold){
    for(int z=0;z<=n;++z)
        for(auto [sd,se,sq,mask]:specialSums[z])
            if((mask&needSpecial)==needSpecial&&sd<=d&&se<=e&&sq<=q&&bestMin[n-z][d-sd][e-se][q-sq]>=threshold)return true;
    return false;
}
// Immutable text mapping. Each token and the two ordered passes are validated.
struct BankMap {
 const char* data=nullptr; size_t sz=0;
 void openFile(const char* path){int fd=open(path,O_RDONLY|O_CLOEXEC);require(fd>=0,"bank open");struct stat st{};require(fstat(fd,&st)==0&&st.st_size>0,"bank size");sz=st.st_size;void* p=mmap(nullptr,sz,PROT_READ,MAP_SHARED,fd,0);close(fd);require(p!=MAP_FAILED,"bank map");data=static_cast<const char*>(p);}
 ~BankMap(){if(data)munmap(const_cast<char*>(data),sz);}
} bankMap;
void load(const char* filename){
 bankMap.openFile(filename);const char* begin=bankMap.data; const char* end=begin+bankMap.sz;const char* p=begin;
 auto skip=[&](){while(p<end&&*p<=' ')++p;};
 auto number=[&](){skip();int x=0;auto [z,ec]=from_chars(p,end,x);require(ec==errc()&&z>p&&z<end&&*z<=' ',"bank number");p=z;return x;};
 auto word=[&](){skip();auto a=p;while(p<end&&*p>' ')++p;require(p>a,"bank word");return string_view(a,p-a);};
 int d,e,q,r,c;uint64_t total=0;set<array<int,3>> profiles;
 while(skip(),p<end){d=number();e=number();q=number();r=number();c=number();auto w=word();++total;if(!r&&d<=U&&e<=E&&q<=Q)profiles.insert({d,e,q});}
 require(total==18150641,"bank census");
 for(q=0;q<=Q;++q)reachable[0][0][0][q]=true;
 for(int n=1;n<=Bn;++n)for(d=0;d<=U;++d)for(e=0;e<=E;++e)for(q=0;q<=Q;++q)
  for(auto [a,b,c]:profiles)if(a<=d&&b<=e&&c<=q&&reachable[n-1][d-a][e-b][q-c]){reachable[n][d][e][q]=true;break;}
 p=begin;kept.reserve(total);auto& groups=profileGroups;uint64_t secondTotal=0;
 while(skip(),p<end){d=number();e=number();q=number();r=number();c=number();auto w=word();++secondTotal;if(!r&&d<=U&&e<=E&&q<=Q&&reachable[Bn-1][U-d][E-e][Q-q]){groups[{d,e,q}].push_back(kept.size());kept.push_back({d,e,q,w});}}
 require(secondTotal==total,"second bank pass differs");cout<<"bank "<<kept.size()<<endl;
    vector<pair<int,array<int,3>>> ranked;
    for(const auto& [p,ks]:groups)ranked.push_back({int(ks.size()),p});
    sort(ranked.begin(),ranked.end());
    if(specialAnchorMode){
        require(specialLo>=1&&specialLo<=specialHi&&specialHi<=int(ranked.size()),"special rank interval");
        require(!secondLo||(specialHi<secondLo&&secondLo<=secondHi&&secondHi<=int(ranked.size())),"second special rank interval");
        specialNeed=directSpecialAnchor?2:(secondLo?3:1);
        specialSums[0].push_back({0,0,0,0});
        for(int z=1;z<=Bn;++z){
            set<array<int,4>> sums;
            for(auto [d,e,q,mask]:specialSums[z-1])
                for(int r=specialLo;r<=specialThreshold();++r){
                    int tag=specialTag(r);if(!tag)continue;
                    auto [a,b,c]=ranked[r-1].second;
                    if(d+a<=U&&e+b<=E&&q+c<=Q)sums.insert({d+a,e+b,q+c,mask|tag});
                }
            specialSums[z].assign(sums.begin(),sums.end());
        }
        if(!directSpecialAnchor)for(auto [d,e,q,mask]:specialSums[Bn])
            require(d!=U||e!=E||(mask&specialNeed)!=specialNeed,"all-special paths require a separate case");
        if(specialLo==1&&specialHi==1&&!secondLo)require(ranked.front().first==1&&ranked.front().second==array<int,3>{0,0,0},"unique rank-one zero block");
    }
    rankOf.resize(kept.size());
    for(int k=0;k<int(ranked.size());++k)
        for(int i:groups.at(ranked[k].second))rankOf[i]=k+1;
    for(int n=1;n<=Bn;++n)for(d=0;d<=U;++d)for(e=0;e<=E;++e)for(q=0;q<=Q;++q)
        for(const auto& [p,ks]:groups){
            auto [a,b,c]=p;
            if(a>d||b>e||c>q||!reachable[n-1][d-a][e-b][q-c])continue;
            maxRank[n][d][e][q]=max(maxRank[n][d][e][q],n==1?rankOf[ks.front()]:maxRank[n-1][d-a][e-b][q-c]);
        }
    if(anchorMode){
        uint64_t bits[MaxBn+1][MaxE+1][MaxQ+1]{};bits[0][0][0]=1;
        bestMin[0][0][0][0]=65535;
        const uint64_t mask=(uint64_t(1)<<(U+1))-1;
        for(int rank=int(ranked.size());rank>=1;--rank){
            auto [a,b,c]=ranked[rank-1].second;
            for(int n=1;n<=Bn;++n)for(int e=b;e<=E;++e)for(int q=c;q<=Q;++q){
                uint64_t newbits=(bits[n-1][e-b][q-c]<<a)&mask;
                uint64_t addbits=newbits&~bits[n][e][q];
                bits[n][e][q]|=newbits;
                while(addbits){int d=countr_zero(addbits);bestMin[n][d][e][q]=rank;addbits&=addbits-1;}
            }
        }
        for(int n=0;n<=Bn;++n)for(int d=0;d<=U;++d)for(int e=0;e<=E;++e)for(int q=1;q<=Q;++q)
            bestMin[n][d][e][q]=max(bestMin[n][d][e][q],bestMin[n][d][e][q-1]);
        for(int n=0;n<=Bn;++n)for(int d=0;d<=U;++d)for(int e=0;e<=E;++e)for(int q=0;q<=Q;++q)
            require(bool(bestMin[n][d][e][q])==reachable[n][d][e][q],"rank reachability mismatch");
    }
    for(int k=0;k<int(kept.size());++k){
        const auto& b=kept[k];int d=U-b.d,e=E-b.e,q=Q-b.q;
        if(directSpecialAnchor){
            if(specialTag(rankOf[k])==1&&specialCan(Bn-1,d,e,q,specialNeed,specialThreshold()+1))roots.push_back(k);
        }else if(specialAnchorMode){
            if(rankOf[k]>specialThreshold()&&specialCan(Bn-1,d,e,q,specialNeed,rankOf[k]))roots.push_back(k);
        }else if(anchorMode?rankOf[k]<=bestMin[Bn-1][d][e][q]:!orient||rankOf[k]<=maxRank[Bn-1][d][e][q])roots.push_back(k);
    }
    cout<<"root census "<<kept.size()<<" "<<roots.size()<<endl;
    if(census){
        for(int k=0;k<int(roots.size());++k){
            int i=roots[k];const auto& b=kept[i];
            cout<<"root "<<k<<" "<<i<<" "<<b.d<<" "<<b.e<<" "<<b.q<<" "<<rankOf[i]<<" "<<b.word<<endl;
        }
        return;
    }
}
const vector<int>& getOptions(int n,int d,int e,int q){
    auto& opts=options[n][d][e][q];
    if(!optionsReady[n][d][e][q]){
        optionsReady[n][d][e][q]=true;
        if(reachable[n][d][e][q]){
            for(const auto& [p,ks]:profileGroups){
                auto [a,b,c]=p;
                if(a<=d&&b<=e&&c<=q&&reachable[n-1][d-a][e-b][q-c])
                    opts.insert(opts.end(),ks.begin(),ks.end());
            }
            sort(opts.begin(),opts.end());
        }
    }
    return opts;
}

Variant literal(int s,const Block& b){
    int p=s;Mask m{};add(m,cls[p]);
    auto place=[&](){require(!contains(m,cls[p]),"literal repeat");add(m,cls[p]);};
    for(char c:b.word){
        if(c=='A'){p=A[Right][p];place();}
        else if(c=='B'){p=bmove[p];place();}
        else if(c=='q'){p=qmove[p];require(contains(m,cls[p]),"q merge");}
        else for(int i=0;i<c-'0';++i){p=O[Right][p];place();}
    }
    require(sizeOf(m)==30+11*b.d-6*b.e+5*b.q,"mask size");
    return {m,p};
}
void writeShapes(const char* file){ofstream out(file,ios::binary|ios::trunc);require(bool(out),"shape write open");for(const auto& b:kept){auto v=literal(0,b);Shape sh{};sh.mask=v.mask;sh.end=v.end;out.write(reinterpret_cast<const char*>(&sh),sizeof(sh));}out.flush();require(bool(out),"shape write complete");cout<<"shape table "<<kept.size()<<" records "<<sizeof(Shape)<<" bytes each"<<endl;}
void masks(){
    require(states[0]==State{0,1,2,3,4,5,6},"base identity");
    if(const char* file=getenv("SHARED_SHAPES")){
      shapes.load(file,kept.size());if(!getenv("REUSE_VERIFIED_SHAPES"))for(size_t k=0;k<kept.size();++k){auto v=literal(0,kept[k]);const auto& sh=shapes[k];require(v.mask==sh.mask&&v.end==sh.end,"shared shape literal mismatch");}cout<<(getenv("REUSE_VERIFIED_SHAPES")?"shared-shapes externally pinned ":"shared-shapes checked ")<<kept.size()<<endl;
    }else{shapes.reserve(kept.size());for(const auto& b:kept){auto v=literal(0,b);require(0<=v.end&&v.end<N,"shape end");shapes.push_back({v.mask,uint16_t(v.end)});}}
    for(int s=0;s<N;++s){
        array<bool,C> seen{};
        for(int c=0;c<C;++c){
            int j=normalize[s][c];require(j<C&&!seen[j],"not bijective");
            seen[j]=true; invClass[s][j]=c;
        }
        if(!getenv("REUSE_VERIFIED_SHAPES")&&s%433==0)for(int k=0;k<int(kept.size());k+=41){
            auto v=literal(s,kept[k]);auto& sh=shapes[k];Mask m{};
            for(int w=0;w<12;++w)for(uint64_t x=sh.mask[w];x;x&=x-1)
                add(m,invClass[s][w*64+countr_zero(x)]);
            auto end=states[sh.end];for(int& c:end)c=states[s][c];
            require(v.mask==m&&v.end==ids[code(end)],"relabel mismatch");
        }
    }
}

int buildPrefix(vector<PrefixNode>& nodes,const vector<int>& opts,int lo,int hi,size_t prefix){
    int id=nodes.size();nodes.push_back({{},lo,hi,0});
    Mask m=shapes[opts[lo]].mask;
    bool divided=false;
    if(hi-lo>16){
        // The bank is traversed in prefix order. Splitting by consecutive
        // runs is safe even without that property: every index belongs
        // to exactly one child, and each intersection is computed literally.
        const auto& first=kept[opts[lo]].word;const auto& last=kept[opts[hi-1]].word;
        while(prefix<first.size()&&prefix<last.size()&&first[prefix]==last[prefix])++prefix;
        auto symbol=[&](int i){const auto& w=kept[opts[i]].word;return prefix<w.size()?w[prefix]:'\0';};
        int end=lo+1;while(end<hi&&symbol(end)==symbol(lo))++end;
        if(end<hi){
            divided=true;m.fill(~uint64_t(0));
            for(int start=lo;start<hi;start=end){
                end=start+1;while(end<hi&&symbol(end)==symbol(start))++end;
                int child=buildPrefix(nodes,opts,start,end,prefix+1);
                for(int w=0;w<12;++w)m[w]&=nodes[child].mask[w];
            }
        }
    }
    if(!divided)for(int i=lo+1;i<hi;++i)
        for(int w=0;w<12;++w)m[w]&=shapes[opts[i]].mask[w];
    nodes[id].mask=m;nodes[id].after=nodes.size();return id;
}
// Exact fixed-interval mask-intersection tree; only prune if all descendants overlap.
int buildCoarse(vector<PrefixNode>& nodes,const vector<int>& opts,int lo,int hi){
 require(lo<hi,"nonempty coarse node");int id=nodes.size();nodes.push_back({{},lo,hi,0});Mask m{};
 if(hi-lo<=16){m=shapes[opts[lo]].mask;for(int i=lo+1;i<hi;++i)for(int w=0;w<12;++w)m[w]&=shapes[opts[i]].mask[w];}
 else{int stride=hi-lo>256?256:16;m.fill(~uint64_t(0));for(int i=lo;i<hi;i+=stride){int c=buildCoarse(nodes,opts,i,min(hi,i+stride));for(int w=0;w<12;++w)m[w]&=nodes[c].mask[w];}}
 nodes[id].mask=m;nodes[id].after=nodes.size();return id;
}
Mask normalizeSparse(int t,const Mask& mask){
    Mask result{};
    const bool invert=sizeOf(mask)>C/2;
    for(int w=0;w<12;++w){
        const uint64_t full=w<11?~uint64_t(0):(uint64_t(1)<<(C-64*11))-1;
        uint64_t x=invert?(full^mask[w]):mask[w];
        while(x){
            add(result,normalize[t][64*w+countr_zero(x)]);
            x&=x-1;
        }
    }
    if(invert)for(int w=0;w<12;++w){
        const uint64_t full=w<11?~uint64_t(0):(uint64_t(1)<<(C-64*11))-1;
        result[w]^=full;
    }
    return result;
}
void dfs(int state,const Mask& mask,int n,int d,int e,int q,array<int,7> left){
    if(rootSeconds&&((++ticks&4095)==0)&&std::clock()>=deadline)throw RootBudget{};
    ++visits[Bn-1-n];
    if(!n){
        require(d==0&&e==0&&sizeOf(mask)==30*Bn+11*U-6*E+5*(Q-q),"terminal resources");
        cerr<<"complete path";
        for(auto [t,k]:trace)cerr<<" "<<t<<":"<<kept[k].word;
        cerr<<endl;
        require(false,"complete path found");
        return;
    }
    if(orient&&maxRank[n][d][e][q]<minRank)return;
    const auto& opts=getOptions(n,d,e,q);
    if(opts.empty())return;
    for(int j=3;j<=6;++j)if(left[j]&&(!firstJ||n!=Bn-1||j==firstJ)){
        --left[j];
        map<Mask,array<uint64_t,MaxBn>> firstMemo;
        const bool reuse=n==Bn-1&&!firstJ;
        for(int t:bridge[j][state]){
            if(firstJ&&n==Bn-1&&t!=firstT)continue;
            if(contains(mask,cls[t]))continue;
            Mask key{};array<uint64_t,MaxBn> before{};
            if(reuse){
                key=normalizeSparse(t,mask);
                auto it=firstMemo.find(key);
                if(it!=firstMemo.end()){
                    for(int z=0;z<MaxBn;++z)visits[z]+=it->second[z];
                    continue;
                }
                copy(begin(visits),end(visits),before.begin());
            }
            auto extend=[&](int k){
                if(blockLo>=0&&n==Bn-1&&(k<blockLo||k>=blockHi))return;
                if(orient&&n==1&&rankOf[k]<minRank)return;
                const auto& sh=shapes[k];Mask next=mask;
                for(int w=0;w<12;++w)for(uint64_t x=sh.mask[w];x;x&=x-1)
                    add(next,invClass[t][w*64+countr_zero(x)]);
                auto end=states[sh.end];for(int& c:end)c=states[t][c];
                const auto& b=kept[k];
                trace.push_back({t,k});
                dfs(ids[code(end)],next,n-1,d-b.d,e-b.e,q-b.q,left);
                trace.pop_back();
            };
            if(blockLo>=0&&n==Bn-1){
                // Root block interval restricts the ordered kept-bank offsets.
                // The original per-candidate mask and extend checks are unchanged.
                auto lo=lower_bound(opts.begin(),opts.end(),blockLo);
                auto hi=lower_bound(lo,opts.end(),blockHi);
                Mask normalized=normalizeSparse(t,mask);
                for(auto it=lo;it!=hi;++it)
                    if(disjoint(normalized,shapes[*it].mask))extend(*it);
            }else if(opts.size()<=48){
                for(int k:opts){
                    bool hit=false;
                    for(int w=0;w<12&&!hit;++w)for(uint64_t x=shapes[k].mask[w];x;x&=x-1)
                        if(contains(mask,invClass[t][w*64+countr_zero(x)])){hit=true;break;}
                    if(!hit)extend(k);
                }
            }else{
                Mask normalized=reuse?key:normalizeSparse(t,mask);
                if(opts.size()>=512){
                    auto [it,inserted]=prefixTrees.try_emplace({n,d,e,q});
                    auto& nodes=it->second;
                    if(inserted){if(getenv("COARSE_ANCHOR_TREE")&&opts.size()>=4096)buildCoarse(nodes,opts,0,opts.size());else buildPrefix(nodes,opts,0,opts.size(),0);}
                    for(int z=0;z<int(nodes.size());){
                        const auto& node=nodes[z];
                        if(!disjoint(normalized,node.mask)){z=node.after;continue;}
                        if(node.after==z+1)
                            for(int i=node.lo;i<node.hi;++i)
                                if(disjoint(normalized,shapes[opts[i]].mask))extend(opts[i]);
                        ++z;
                    }
                }else{
                auto& groups=common[n][d][e][q];
                auto& large=coarse[n][d][e][q];
                if(!ready[n][d][e][q]){
                    ready[n][d][e][q]=true;
                    for(int i=0;i<int(opts.size());i+=16){
                        Mask m=shapes[opts[i]].mask;
                        for(int k=i+1;k<min(int(opts.size()),i+16);++k)
                            for(int w=0;w<12;++w)m[w]&=shapes[opts[k]].mask[w];
                        groups.push_back(m);
                    }
                    for(int i=0;i<int(groups.size());i+=16){
                        Mask m=groups[i];
                        for(int j=i+1;j<min(int(groups.size()),i+16);++j)
                            for(int w=0;w<12;++w)m[w]&=groups[j][w];
                        large.push_back(m);
                    }
                }
                for(int base=0;base<int(opts.size());base+=256){
                    if(!disjoint(normalized,large[base/256]))continue;
                    for(int i=base;i<min(int(opts.size()),base+256);i+=16){
                        if(!disjoint(normalized,groups[i/16]))continue;
                        for(int k=i;k<min(int(opts.size()),i+16);++k)
                            if(disjoint(normalized,shapes[opts[k]].mask))extend(opts[k]);
                    }
                }
                }
            }
            if(reuse){
                array<uint64_t,MaxBn> delta{};
                for(int z=0;z<MaxBn;++z)delta[z]=visits[z]-before[z];
                require(firstMemo.emplace(key,delta).second,"first memo unique");
            }
        }
        ++left[j];
    }
}

Mask reversedMask(const Mask& mask){
    Mask out{};
    for(int w=0;w<12;++w)for(uint64_t x=mask[w];x;x&=x-1)add(out,revClass[w*64+countr_zero(x)]);
    require(sizeOf(out)==sizeOf(mask),"reverse mask size");
    return out;
}
// Exact rank-threshold resource filtering before the geometric scan.
// Exact allowed complete resource multisets. The caller must independently
// verify the complement against pinned resource-incompatibility certificates.
using RankSignature=array<int,6>;
map<RankSignature,vector<int>> allowedNext;
set<RankSignature> allowedFull;
bool useAllowed=false;
RankSignature rankSignature(){
    RankSignature key{};size_t j=0;
    for(auto [phase,k]:trace){require(j<key.size(),"trace depth");key[j++]=rankOf[k];}
    sort(key.begin(),key.begin()+j);return key;
}
void loadAllowed(const char* file){
    useAllowed=true;ifstream f(file);require(bool(f),"allowed resources");
    RankSignature t{};int family=0;
    while(f>>t[0]>>t[1]>>t[2]>>t[3]>>t[4]>>t[5]){
        require(t[0]>0&&is_sorted(t.begin(),t.end()),"ordered resource tuple");
        if(!family)family=t[0];require(t[0]==family,"one rank family");
        require(allowedFull.insert(t).second,"duplicate resource tuple");
        for(int used=1;used<63;++used){
            if(!(used&1))continue;RankSignature k{};int j=0;
            for(int i=0;i<6;++i)if(used>>i&1)k[j++]=t[i];
            auto &a=allowedNext[k];for(int i=0;i<6;++i)if(!(used>>i&1))a.push_back(t[i]);
        }
    }
    require(f.eof()&&!allowedFull.empty(),"resource list");
    for(auto& [k,a]:allowedNext){sort(a.begin(),a.end());a.erase(unique(a.begin(),a.end()),a.end());}
    cerr<<"allowed resources "<<allowedFull.size()<<" partial "<<allowedNext.size()<<endl;
}
using AnchorKey=array<int,11>;
AnchorKey makeAnchorKey(int n,int d,int e,int q,int tag){
    AnchorKey k{n,d,e,q,tag};
    if(useAllowed){auto p=rankSignature();copy(p.begin(),p.end(),k.begin()+5);}
    return k;
}
using OrderedPrefix=array<int,8>;
struct OrderedPrefixHash{size_t operator()(const OrderedPrefix&x)const{uint64_t h=1469598103934665603ULL;for(int v:x){h^=v;h*=1099511628211ULL;}return h;}};
// Same exact prefix set, indexed by previous ranks and the next seam.
unordered_map<OrderedPrefix,vector<int>,OrderedPrefixHash> prefixNext;
int prefixDepth=0;
vector<int> seamTrace;
void loadOrdered(const char* f){
 ifstream in(f);require(bool(in),"ordered prefix file");OrderedPrefix t{};size_t n=0;
 while(in>>t[0]>>t[1]>>t[2]>>t[3]>>t[4]>>t[5]>>t[6]>>t[7]){
  const int depth=t[7];require(depth>=1&&depth<=3,"ordered prefix depth");prefixDepth=max(prefixDepth,depth);
  const int rank=t[depth];t[depth]=0;prefixNext[t].push_back(rank);++n;
 }
 require(in.eof()&&!prefixNext.empty(),"ordered prefix format");
 for(auto& [k,v]:prefixNext){sort(v.begin(),v.end());require(adjacent_find(v.begin(),v.end())==v.end(),"ordered prefix duplicate");}
 cerr<<"indexed ordered prefixes "<<n<<" groups "<<prefixNext.size()<<" depth "<<prefixDepth<<endl;
}
const vector<int>* nextPrefixRanks(int j){
 const int depth=trace.size();if(!prefixDepth||depth>prefixDepth)return nullptr;
 require(seamTrace.size()+1==trace.size(),"seam trace size");
 OrderedPrefix key{};for(int i=0;i<depth;++i)key[i]=rankOf[trace[i].second];
 for(int i=0;i<depth-1;++i)key[4+i]=seamTrace[i];key[4+depth-1]=j;key[7]=depth;
 const auto it=prefixNext.find(key);static const vector<int> empty;
 return it==prefixNext.end()?&empty:&it->second;
}
bool prefixAllowed(int r,int j){const auto* v=nextPrefixRanks(j);return !v||binary_search(v->begin(),v->end(),r);}
map<array<int,5>,bool> rankTriple;
void loadTriple(const char* f){
 ifstream in(f);require(bool(in),"triple file");string h;getline(in,h);int a,b,c,j,k,v;
 while(in>>a>>b>>c>>j>>k>>v){require(a>0&&b>0&&c>0&&3<=j&&j<=5&&3<=k&&k<=5&&0<=v&&v<=1,"triple row");require(rankTriple.emplace(array<int,5>{a,b,c,j,k},bool(v)).second,"triple duplicate");}
 require(in.eof(),"triple format");cerr<<"triple chains "<<rankTriple.size()<<endl;
}
bool tripleAllowed(int a,int b,int c,int j,int k){if(a<0||j<3)return true;auto it=rankTriple.find({a,b,c,j,k});return it==rankTriple.end()||it->second;}
map<pair<int,int>,array<int,3>> rankAdj;
void loadAdj(const char* f){
    ifstream in(f); require(bool(in),"adjacency file"); string h;getline(in,h);
    int a,b,x,y,z; while(in>>a>>b>>x>>y>>z){require(a>0&&b>0&&0<=x&&x<=1&&0<=y&&y<=1&&0<=z&&z<=1,"adjacency row");require(rankAdj.emplace(make_pair(a,b),array<int,3>{x,y,z}).second,"adjacency duplicate");}
    require(in.eof(),"adjacency format");
    cerr<<"adjacency pairs "<<rankAdj.size()<<endl;
}
bool adjAllowed(int a,int b,int j){auto it=rankAdj.find({a,b});return j>5||it==rankAdj.end()||it->second[j-3];}
map<int,const vector<int>*> rankWords;

// Exact externally pinned bitmap bank, generated independently from the
// literal shape table and profile index. It contains only actual class
// membership bits and common masks for sorted candidate indices.
struct MappedBitmap {int words,chunks;Mask mandatory{};vector<int> classes;const uint64_t* data=nullptr;};
map<int,MappedBitmap> mappedBitmaps;
const uint64_t* mappedBitmapBase=nullptr;size_t mappedBitmapWords=0;
void loadMappedBitmaps(const char* file,const char* metadata){
 require(file&&metadata,"mapped bitmap paths");int fd=open(file,O_RDONLY|O_CLOEXEC);require(fd>=0,"bitmap open");struct stat st{};require(fstat(fd,&st)==0&&st.st_size>0&&st.st_size%8==0,"bitmap file size");void* p=mmap(nullptr,st.st_size,PROT_READ,MAP_SHARED,fd,0);close(fd);require(p!=MAP_FAILED,"bitmap map");mappedBitmapBase=static_cast<const uint64_t*>(p);mappedBitmapWords=st.st_size/8;
 ifstream f(metadata);require(bool(f),"bitmap metadata");string line;getline(f,line);uint64_t at=0;int previous=0;
 while(getline(f,line)){
  istringstream in(line);int rank,words,chunks,n;uint64_t offset;require(bool(in>>rank>>words>>chunks>>offset>>n),"bitmap metadata row");
  require(rank>previous&&words>=4096&&chunks==(words+63)/64&&offset==at&&0<=n&&n<=256&&at+uint64_t(chunks)*n<=mappedBitmapWords,"bitmap metadata bounds");MappedBitmap v;v.words=words;v.chunks=chunks;v.data=mappedBitmapBase+at;
  for(auto& w:v.mandatory)require(bool(in>>w),"mandatory mask");
  set<int> classes;for(int j=0;j<n;++j){int c;require(bool(in>>c)&&0<=c&&c<C&&classes.insert(c).second&&!contains(v.mandatory,c),"bitmap class");v.classes.push_back(c);}
  string extra;require(!(in>>extra),"bitmap metadata width");require(mappedBitmaps.emplace(rank,move(v)).second,"unique rank bitmap");at+=uint64_t(chunks)*n;previous=rank;
 }
 require(f.eof()&&at==mappedBitmapWords&&!mappedBitmaps.empty(),"bitmap full extent");
 size_t expected=0;
 for(const auto& [profile,ks]:profileGroups)if(ks.size()>=4096){int rank=rankOf[ks.front()];auto it=mappedBitmaps.find(rank);require(it!=mappedBitmaps.end()&&it->second.words==int(ks.size())&&is_sorted(ks.begin(),ks.end()),"mapped rank ordering/count");++expected;}
 require(expected==mappedBitmaps.size(),"mapped ranks exhaustive");
 // Explicitly compare every candidate index with the independently pinned
 // profile index used to build the bitmap. Count equality alone is not used
 // to infer order or identify a rank.
 const char* pm=getenv("RANK_BITMAP_PROFILE_META"),*pi=getenv("RANK_BITMAP_PROFILE_INDEX");require(pm&&pi,"bitmap profile index premises");
 struct PRow{int d,e,q,lo,n;};struct IRow{uint32_t line,offset;};
 vector<PRow> pro;ifstream pf(pm);PRow pr;while(pf>>pr.d>>pr.e>>pr.q>>pr.lo>>pr.n)pro.push_back(pr);
 require(pf.eof()&&pro.size()==profileGroups.size(),"profile index metadata");sort(pro.begin(),pro.end(),[](auto a,auto b){return tie(a.n,a.d,a.e,a.q)<tie(b.n,b.d,b.e,b.q);});
 int fd2=open(pi,O_RDONLY|O_CLOEXEC);require(fd2>=0,"profile index open");struct stat st2{};require(fstat(fd2,&st2)==0&&uint64_t(st2.st_size)==kept.size()*sizeof(IRow),"profile index extent");
 const auto* ix=static_cast<const IRow*>(mmap(nullptr,st2.st_size,PROT_READ,MAP_SHARED,fd2,0));close(fd2);require(ix!=MAP_FAILED,"profile index map");
 uint64_t seen=0;for(size_t r=0;r<pro.size();++r){auto x=pro[r];auto it=profileGroups.find(array<int,3>{x.d,x.e,x.q});require(it!=profileGroups.end()&&int(it->second.size())==x.n&&rankOf[it->second.front()]==int(r+1)&&x.lo>=0&&uint64_t(x.lo)+x.n<=kept.size(),"profile rank alignment");for(int j=0;j<x.n;++j)require(ix[x.lo+j].line==uint32_t(it->second[j]),"profile bank order");seen+=x.n;}
 require(seen==kept.size(),"profile order full coverage");munmap(const_cast<IRow*>(ix),st2.st_size);

 cout<<"mapped exact bitmap bank "<<expected<<" ranks "<<mappedBitmapWords*8<<" bytes"<<endl;
}

// Exact inverted bitmaps for selected discriminating rotation classes.
// Class choice is only a performance heuristic. Each bit is computed from
// the literal verified mask, and every surviving candidate is checked fully.
struct RankBitmap {Mask mandatory{};vector<int> classes;vector<vector<uint64_t>> bits;};
map<int,RankBitmap> rankBitmaps;
RankBitmap buildRankBitmap(const vector<int>& ks){
 const int n=ks.size(),sample=min(n,128),chunks=(n+63)/64;
 array<int,C> freq{};
 for(int i=0;i<sample;++i){const auto& m=shapes[ks[(int64_t(i)*n)/sample]].mask;
  for(int w=0;w<12;++w){uint64_t x=m[w];while(x){int c=64*w+countr_zero(x);if(c<C)++freq[c];x&=x-1;}}
 }
 vector<int> classes;for(int c=0;c<C;++c)if(freq[c]>=sample/10)classes.push_back(c);
 sort(classes.begin(),classes.end(),[&](int a,int b){return freq[a]!=freq[b]?freq[a]>freq[b]:a<b;});
 if(classes.size()>32)classes.resize(32);
 RankBitmap b;b.classes=move(classes);b.bits.resize(b.classes.size());for(auto& v:b.bits)v.assign(chunks,0);
 array<int,C> selected;selected.fill(-1);Mask wanted{};for(size_t j=0;j<b.classes.size();++j){int c=b.classes[j];selected[c]=j;add(wanted,c);}
 b.mandatory=shapes[ks.front()].mask;
 for(int i=0;i<n;++i){const auto& m=shapes[ks[i]].mask;uint64_t bit=uint64_t(1)<<(i%64);
  for(int w=0;w<12;++w){b.mandatory[w]&=m[w];uint64_t x=m[w]&wanted[w];while(x){int c=64*w+countr_zero(x);require(c<C&&selected[c]>=0,"bitmap class");b.bits[selected[c]][i/64]|=bit;x&=x-1;}}
 }
 return b;
}
map<int,vector<PrefixNode>> rankTrees;
const vector<int>& permittedRanks(){
    static const vector<int> empty;
    auto it=allowedNext.find(rankSignature());
    return it==allowedNext.end()?empty:it->second;
}
map<AnchorKey,vector<int>> anchorOptions;
map<AnchorKey,vector<PrefixNode>> anchorTrees;
int cacheRank=-1;
// Pure resource feasibility cache, invalidated whenever anchor rank changes.
uint8_t feasibleCache[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1][4]{};
int feasibleRank=-1;
bool anchorFeasible(int n,int d,int e,int q,int needSpecial){
    if(!specialAnchorMode)return bestMin[n][d][e][q]>=minRank;
    if(feasibleRank!=minRank){
        std::memset(feasibleCache,0,sizeof(feasibleCache));
        feasibleRank=minRank;
    }
    auto& hit=feasibleCache[n][d][e][q][int(needSpecial)];
    if(hit)return hit==2;
    const bool ans=specialCan(n,d,e,q,needSpecial,minRank);
    hit=ans?2:1;
    return ans;
}
int isSpecialBlock(int k){return specialTag(rankOf[k]);}
const vector<int>& getAnchorOptions(int n,int d,int e,int q,int needSpecial){
    auto key=makeAnchorKey(n,d,e,q,int(needSpecial));
    auto [it,inserted]=anchorOptions.try_emplace(key);
    if(inserted){
        auto& opts=it->second;
        const vector<int>* admissible=nullptr;
        if(useAllowed){auto it=allowedNext.find(rankSignature());if(it==allowedNext.end())return opts;admissible=&it->second;}
        for(const auto& [p,ks]:profileGroups){
            if(admissible&&!binary_search(admissible->begin(),admissible->end(),rankOf[ks.front()]))continue;
            auto [a,b,c]=p;
            const int zero=isSpecialBlock(ks.front());
            if(a<=d&&b<=e&&c<=q&&(zero||rankOf[ks.front()]>=minRank)&&anchorFeasible(n-1,d-a,e-b,q-c,needSpecial&~zero))
                opts.insert(opts.end(),ks.begin(),ks.end());
        }
        sort(opts.begin(),opts.end());
    }
    return it->second;
}
int normalizedState(int t,int s){
    State p=states[s],inv{};
    for(int i=0;i<7;++i)inv[states[t][i]]=i;
    for(int& x:p)x=inv[x];
    int j=ids[code(p)];require(states[j]==p,"normalized endpoint");return j;
}
// Check elapsed time while scanning, even when few disjoint candidates recurse.
// Do not throw during cache construction: a partially built option/tree cache
// must never survive as exact. All interrupted hypotheses remain uncredited.
inline void anchorBudgetProbe(){
    if(rootSeconds&&((++ticks&1023)==0)&&std::clock()>=deadline)throw RootBudget{};
}

// Every ordinary block is a sequence of O-strands. Each strand visits
// L=1+digit distinct classes in one directed six-cycle and costs 6-L
// deficit units. In the unoccupied set U, let M(v) be the maximum
// contiguous O-segment through v. Assign v weight 60/M(v)-10.
// For every remaining strand, sum of these nonnegative weights on its
// classes <= 60-10*L = 10(6-L). q merges only duplicate a class,
// so counting each unoccupied class once is <= total remaining deficit*10.
bool strandEnabled=false,strandDual=false;array<uint64_t,6> strandCalls{},strandRejects{};
array<array<int,6>,840> orderedRings{};
array<array<uint8_t,6>,64> runLength{};
void initStrand(){
 array<bool,N> seen{};int count=0;
 for(int s=0;s<N;++s)if(!seen[s]){
  require(count<840,"strand ring count");int t=s;
  for(int j=0;j<6;++j){require(!seen[t],"strand distinct state");seen[t]=true;orderedRings[count][j]=cls[t];t=O[Right][t];}
  require(t==s,"strand cycle");++count;
 }
 require(count==840,"strand all rings");
 for(int pattern=0;pattern<64;++pattern)for(int j=0;j<6;++j){
  if(!(pattern&(1<<j)))continue;
  if(pattern==63){runLength[pattern][j]=6;continue;}
  int len=1;
  for(int k=1;k<6&&((pattern>>((j+k)%6))&1);++k)++len;
  for(int k=1;k<6&&((pattern>>((j+6-k)%6))&1);++k)++len;
  require(len<=6,"strand length");runLength[pattern][j]=len;
 }
}
bool strandFeasible(const Mask& occupied,int deficit){
 array<uint8_t,C> best{};
 for(const auto& r:orderedRings){
  unsigned pattern=0;for(int j=0;j<6;++j)pattern|=unsigned(!contains(occupied,r[j]))<<j;
  if(!pattern)continue;
  for(int j=0;j<6;++j)best[r[j]]=max(best[r[j]],runLength[pattern][j]);
 }
 int weight=0;array<int,C> value{};for(int c=0;c<C;++c)if(!contains(occupied,c)){require(best[c]>=1&&best[c]<=6,"free length");value[c]=60/best[c]-10;weight+=value[c];if(weight>10*deficit)return false;}
 if(!strandDual)return true;
 // Any shorter allowed segment is contained in a maximal free run. Its
 // capacity is >= the maximal run's capacity, and weights are nonnegative.
 array<array<uint16_t,7>,C> touch{};array<uint8_t,C> degree{};array<int,2520> slack{};int ns=0;
 auto addSegment=[&](const array<int,6>& r,int start,int len){
   require(ns<int(slack.size()),"segment capacity");int residual=10*(6-len);
   for(int k=0;k<len;++k){int c=r[(start+k)%6];require(degree[c]<7,"segment degree");touch[c][degree[c]++]=ns;residual-=value[c];}
   require(residual>=0,"initial dual feasible");slack[ns++]=residual;
 };
 for(const auto& r:orderedRings){
  unsigned b=0;for(int j=0;j<6;++j)b|=unsigned(!contains(occupied,r[j]))<<j;
  if(b==63){addSegment(r,0,6);continue;}
  for(int st=0;st<6;++st)if((b>>st&1)&&!(b>>((st+5)%6)&1)){int len=1;while(len<6&&(b>>((st+len)%6)&1))++len;addSegment(r,st,len);}
 }
 for(int L=1;L<=6;++L)for(int c=0;c<C;++c)if(best[c]==L){
  require(degree[c]==7,"seven maximal runs");int inc=60;for(int v:touch[c])inc=min(inc,slack[v]);require(inc>=0,"dual slack");
  weight+=inc;if(weight>10*deficit)return false;
  for(int v:touch[c])slack[v]-=inc;
 }
 return true;
}

// Exact bounded cache of combinatorial readiness. Geometry is not part
// of the readiness predicate; all of its inputs are included in the key.
using ReadyKey=array<int,22>;
struct ReadyKeyHash{size_t operator()(const ReadyKey& k)const{uint64_t h=1469598103934665603ULL;for(int v:k){h^=uint32_t(v);h*=1099511628211ULL;}return h;}};
unordered_map<ReadyKey,vector<int>,ReadyKeyHash> readyCache;
uint64_t readyHits=0,readyMisses=0;
ReadyKey readyKey(int n,int d,int e,int q,int need,int prev,int prev2,int prevJ,int j){
    ReadyKey k{minRank,n,d,e,q,need,prev,prev2,prevJ,j,int(trace.size())};
    require(trace.size()<=6&&seamTrace.size()<=5,"ready key dimensions");
    for(size_t a=0;a<trace.size();++a)k[11+a]=rankOf[trace[a].second];
    for(size_t a=0;a<seamTrace.size();++a)k[17+a]=seamTrace[a];
    return k;
}
void anchorDfs(int state,const Mask& mask,int n,int d,int e,int q,array<int,7> left,int lt,bool turn,int needSpecial,int previousRank=-1,int twicePreviousRank=-1,int previousSeam=-1){
    if(previousRank<0)previousRank=minRank;
    if(turn&&lt==0){anchorDfs(anchorRight,reversedMask(mask),n,d,e,q,left,0,false,needSpecial,minRank);return;}
    anchorBudgetProbe();
    ++visits[Bn-1-n];
    if(!n){
        if(useAllowed)require(allowedFull.contains(rankSignature()),"terminal allowed tuple");
        require(!needSpecial,"special anchor terminal requirement");
        require(d==0&&e==0&&sizeOf(mask)==30*Bn+11*U-6*E+5*(Q-q),"terminal resources");
        cerr<<"complete path";
        for(auto [t,k]:trace)cerr<<" "<<t<<":"<<kept[k].word;
        cerr<<endl;
        require(false,"complete path found");
        return;
    }
    if(strandEnabled&&n<=3&&sizeOf(mask)>300){++strandCalls[n];if(!strandFeasible(mask,d)){++strandRejects[n];return;}}
    if(!anchorFeasible(n,d,e,q,needSpecial))return;
    static const vector<int> emptyOpts;
    const auto& opts=useAllowed?emptyOpts:getAnchorOptions(n,d,e,q,needSpecial);
    const auto& allowed=useAllowed?permittedRanks():emptyOpts;
    if(rootSeconds&&std::clock()>=deadline)throw RootBudget{};
    if(useAllowed?allowed.empty():opts.empty())return;
    for(int j=3;j<=6;++j)if(left[j]&&(!firstJ||n!=Bn-1||j==firstJ)){
        --left[j];
        // Eligibility depends on trace, resources and seam, never on target t.
        vector<int> localReady;
        const vector<int>* ready=&localReady;
        if(useAllowed){
            const bool memo=getenv("CACHE_READY_RANKS")&&!specialAnchorMode&&n<=4;
            ReadyKey k{};
            auto hit=readyCache.end();
            if(memo){k=readyKey(n,d,e,q,needSpecial,previousRank,twicePreviousRank,previousSeam,j);hit=readyCache.find(k);}
            if(memo&&hit!=readyCache.end()){ready=&hit->second;++readyHits;}
            else{
                if(memo)++readyMisses;
            const auto* indexed=nextPrefixRanks(j);
            for(int r:(indexed?*indexed:allowed)){
                if(indexed&&!binary_search(allowed.begin(),allowed.end(),r))continue;
                if(!adjAllowed(previousRank,r,j)||!tripleAllowed(twicePreviousRank,previousRank,r,previousSeam,j))continue;
                const auto& ks=*rankWords.at(r);const auto& b=kept[ks.front()];
                if(b.d>d||b.e>e||b.q>q||r<minRank||!anchorFeasible(n-1,d-b.d,e-b.e,q-b.q,needSpecial))continue;
                localReady.push_back(r);
            }

                if(memo&&readyCache.size()<100000){auto [it,ok]=readyCache.emplace(k,std::move(localReady));require(ok,"ready cache insertion");ready=&it->second;}
            }
            if(ready->empty()){++left[j];continue;}
        }
        const auto& readyRanks=*ready;
        map<pair<Mask,int>,array<uint64_t,MaxBn>> firstMemo;
        const bool reuse=n==Bn-1&&!firstJ;
        for(int t:bridge[j][state]){
            anchorBudgetProbe();
            if(firstJ&&n==Bn-1&&t!=firstT)continue;
            if(contains(mask,cls[t]))continue;
            pair<Mask,int> key{};array<uint64_t,MaxBn> before{};
            if(reuse){
                key={normalizeSparse(t,mask),turn?normalizedState(t,revState[anchorRight]):-1};
                auto it=firstMemo.find(key);
                if(it!=firstMemo.end()){
                    for(int z=0;z<MaxBn;++z)visits[z]+=it->second[z];
                    continue;
                }
                copy(begin(visits),end(visits),before.begin());
            }
            Mask normalized=reuse?key.first:normalizeSparse(t,mask);
            // The occupied classes are already expressed in target coordinates.
            // Relabel both the occupied mask and the reserved opposite endpoint.
            // Reversal is a position operation and commutes with label relabeling.
            const int nextRight=turn?revState[normalizedState(t,revState[anchorRight])]:anchorRight;
            auto extend=[&](int k){
                if(blockLo>=0&&n==Bn-1&&(k<blockLo||k>=blockHi))return;
                const auto& b=kept[k];
                const int zero=isSpecialBlock(k);
                if((!zero&&rankOf[k]<minRank)||!anchorFeasible(n-1,d-b.d,e-b.e,q-b.q,needSpecial&~zero))return;
                const auto& sh=shapes[k];Mask next=normalized;
                for(int w=0;w<12;++w)next[w]|=sh.mask[w];
                const int savedRight=anchorRight; anchorRight=nextRight;
                const State savedFrame=anchorFrame;
                for(int j=0;j<7;++j)anchorFrame[j]=savedFrame[states[t][j]];
                trace.push_back({ids[code(anchorFrame)],k});seamTrace.push_back(j);
                anchorDfs(sh.end,next,n-1,d-b.d,e-b.e,q-b.q,left,turn?lt-1:0,turn,needSpecial&~zero,rankOf[k],previousRank,j);
                trace.pop_back();seamTrace.pop_back(); anchorRight=savedRight; anchorFrame=savedFrame;
            };
            if(useAllowed&&firstBlockListActive&&n==Bn-1){
                require(firstJ&&t==firstT,"first list target");
                auto lo=firstBlockIndices.begin(),hi=firstBlockIndices.end();
                if(blockLo>=0){lo=lower_bound(lo,hi,blockLo);hi=lower_bound(lo,hi,blockHi);}
                for(auto it=lo;it!=hi;++it){
                    int k=*it;
                    if(rootSeconds&&((++ticks&4095)==0)&&std::clock()>=deadline)throw RootBudget{};
                    if(binary_search(readyRanks.begin(),readyRanks.end(),rankOf[k])&&disjoint(normalized,shapes[k].mask))extend(k);
                }
            }else if(useAllowed){
                for(int r:readyRanks){
                    const auto& ks=*rankWords.at(r);
                    if(blockLo>=0&&n==Bn-1){
                        auto lo=lower_bound(ks.begin(),ks.end(),blockLo),hi=lower_bound(lo,ks.end(),blockHi);
                        for(auto it=lo;it!=hi;++it){anchorBudgetProbe();if(disjoint(normalized,shapes[*it].mask))extend(*it);}
                    }else if(auto it=mappedBitmaps.find(r);it!=mappedBitmaps.end()){
                        const auto& bm=it->second;if(!disjoint(normalized,bm.mandatory))continue;
                        array<const uint64_t*,32> selected{};size_t count=0;
                        for(size_t c=0;c<bm.classes.size()&&count<selected.size();++c)if(contains(normalized,bm.classes[c]))selected[count++]=bm.data+uint64_t(c)*bm.chunks;
                        for(int w=0;w<bm.chunks;++w){
                         anchorBudgetProbe();uint64_t live=~uint64_t(0);
                         for(size_t j=0;j<count;++j){live&=~selected[j][w];if(!live)break;}
                         while(live){size_t i=64*size_t(w)+countr_zero(live);live&=live-1;if(i<ks.size()&&disjoint(normalized,shapes[ks[i]].mask))extend(ks[i]);}
                        }
                    }else if(ks.size()>=4096&&getenv("RANK_CLASS_BITMAP")){
                        auto [it,inserted]=rankBitmaps.try_emplace(r);
                        if(inserted)it->second=buildRankBitmap(ks);
                        const auto& bm=it->second;if(!disjoint(normalized,bm.mandatory))continue;vector<const vector<uint64_t>*> selected;
                        for(size_t c=0;c<bm.classes.size();++c){int cls0=bm.classes[c];if((normalized[cls0/64]>>(cls0%64))&1)selected.push_back(&bm.bits[c]);}
                        if(selected.empty()){for(int k:ks){anchorBudgetProbe();if(disjoint(normalized,shapes[k].mask))extend(k);}}
                        else {
                         const size_t chunks=(ks.size()+63)/64;
                         for(size_t w=0;w<chunks;++w){
                          anchorBudgetProbe();uint64_t live=~uint64_t(0);
                          for(const auto* v:selected){live&=~(*v)[w];if(!live)break;}
                          while(live){unsigned bit=countr_zero(live);size_t i=64*w+bit;live&=live-1;
                           if(i<ks.size()&&disjoint(normalized,shapes[ks[i]].mask))extend(ks[i]);
                          }
                         }
                        }
                    }else if(ks.size()>=256){
                        auto [it,inserted]=rankTrees.try_emplace(r);
                        auto& nodes=it->second;
                        if(inserted){if(ks.size()>=4096)buildCoarse(nodes,ks,0,ks.size());else buildPrefix(nodes,ks,0,ks.size(),0);}
                        if(rootSeconds&&std::clock()>=deadline)throw RootBudget{};
                        for(int z=0;z<int(nodes.size());){
                            anchorBudgetProbe();const auto& node=nodes[z];
                            if(!disjoint(normalized,node.mask)){z=node.after;continue;}
                            if(node.after==z+1)for(int i=node.lo;i<node.hi;++i){anchorBudgetProbe();if(disjoint(normalized,shapes[ks[i]].mask))extend(ks[i]);}
                            ++z;
                        }
                    }else for(int k:ks){anchorBudgetProbe();if(disjoint(normalized,shapes[k].mask))extend(k);}
                }
            } else if(blockLo>=0&&n==Bn-1){
                auto lo=lower_bound(opts.begin(),opts.end(),blockLo),hi=lower_bound(lo,opts.end(),blockHi);
                for(auto it=lo;it!=hi;++it){anchorBudgetProbe();if(disjoint(normalized,shapes[*it].mask))extend(*it);}
            }else if(opts.size()>=256){
                auto [it,inserted]=anchorTrees.try_emplace(makeAnchorKey(n,d,e,q,int(needSpecial)));
                auto& nodes=it->second;
                if(inserted){if(getenv("COARSE_ANCHOR_TREE")&&opts.size()>=4096)buildCoarse(nodes,opts,0,opts.size());else buildPrefix(nodes,opts,0,opts.size(),0);}
                if(rootSeconds&&std::clock()>=deadline)throw RootBudget{};
                for(int z=0;z<int(nodes.size());){
                    anchorBudgetProbe();
                    const auto& node=nodes[z];
                    if(!disjoint(normalized,node.mask)){z=node.after;continue;}
                    if(node.after==z+1)for(int i=node.lo;i<node.hi;++i){
                        anchorBudgetProbe();if(disjoint(normalized,shapes[opts[i]].mask))extend(opts[i]);}
                    ++z;
                }
            }else for(int k:opts){anchorBudgetProbe();if(disjoint(normalized,shapes[k].mask))extend(k);}
            if(reuse){
                array<uint64_t,MaxBn> delta{};
                for(int z=0;z<MaxBn;++z)delta[z]=visits[z]-before[z];
                require(firstMemo.emplace(key,delta).second,"first memo unique");
                if(useAllowed){size_t bytes=0;for(const auto& [r,z]:rankTrees)bytes+=z.capacity()*sizeof(PrefixNode);if(bytes>536870912)rankTrees.clear();}
                if(const char* lim=getenv("RECOVERY_CACHE_BYTES")){
                    auto keepKey=makeAnchorKey(n,d,e,q,int(needSpecial));size_t budget=stoull(lim),bytes=0;
                    for(const auto& [k,v]:anchorOptions)if(k!=keepKey)bytes+=v.capacity()*sizeof(int);
                    for(const auto& [k,v]:anchorTrees)if(k!=keepKey)bytes+=v.capacity()*sizeof(PrefixNode);
                    if(bytes>budget){for(auto it=anchorOptions.begin();it!=anchorOptions.end();)if(it->first==keepKey)++it;else it=anchorOptions.erase(it);for(auto it=anchorTrees.begin();it!=anchorTrees.end();)if(it->first==keepKey)++it;else it=anchorTrees.erase(it);}
                }

            }
        }
        ++left[j];
    }
}

void anchorRun(array<int,7> left,int pos){
    require(0<=pos&&pos<=2&&0<=low&&low<=high&&high<=int(roots.size()),"anchor range");
    vector<int> chosen;
    if(const char* f=getenv("ANCHOR_ROOT_LIST")){
        ifstream list(f);require(bool(list),"anchor list missing");int i,prev=low-1;
        while(list>>i){require(low<=i&&i<high&&prev<i,"anchor list order/range");chosen.push_back(i);prev=i;}
        require(list.eof()&&!chosen.empty(),"invalid anchor list");
    }else for(int i=low;i<high;++i)chosen.push_back(i);
    for(int i:chosen){
        int k=roots[i];const auto& b=kept[k];const auto& sh=shapes[k];minRank=directSpecialAnchor?specialThreshold()+1:rankOf[k];anchorRight=sh.end;anchorFrame=State{0,1,2,3,4,5,6};
        if(cacheRank!=minRank){anchorOptions.clear();anchorTrees.clear();cacheRank=minRank;}
        fill(begin(visits),end(visits),0);strandCalls.fill(0);strandRejects.fill(0);ticks=0;deadline=std::clock()+clock_t(rootSeconds)*CLOCKS_PER_SEC;trace={{0,k}};seamTrace.clear();
        cerr<<"anchor-start "<<pattern<<" "<<pos<<" "<<i<<" "<<k<<endl;
        try{
            if(pos)anchorDfs(revState[0],reversedMask(sh.mask),Bn-1,U-b.d,E-b.e,Q-b.q,left,pos,true,specialNeed);
            else anchorDfs(sh.end,sh.mask,Bn-1,U-b.d,E-b.e,Q-b.q,left,0,false,specialNeed);
        }catch(const RootBudget&){trace.clear();cerr<<"anchor-skip "<<pattern<<" "<<pos<<" "<<i<<" "<<k<<endl;continue;}
        cerr<<"anchor-done "<<pattern<<" "<<pos<<" "<<i<<" "<<k;for(auto v:visits)cerr<<" "<<v;cerr<<endl;
    }
}

void anchorPartitionRun(array<int,7> left,int pos,int mode,const char* filename){
    readyCache.clear();readyHits=readyMisses=0;
    require(0<=pos&&pos<=2&&(mode==1||mode==2)&&(pattern==0||pattern==1),"anchor partition mode");
    ifstream f(filename);require(bool(f),"anchor partition file");
    deque<array<int,4>> queue;array<int,4> prev{-1,-1,0,0};
    int i,z,a=0,b=0,count=pattern==0?304:52;
    while(f>>i>>z){
        if(mode==2)require(bool(f>>a>>b)&&0<=a&&a<b&&b<=int(kept.size()),"anchor block range");
        array<int,4> x{i,z,a,b};
        require(0<=i&&i<int(roots.size())&&0<=z&&z<count&&prev<x,"anchor partition order");
        if(mode==2&&prev[0]==i&&prev[1]==z)require(prev[3]<=a,"anchor block overlap");
        queue.push_back(x);prev=x;
    }
    require(f.eof()&&!queue.empty(),"anchor partition empty");
    // Reuse only the immediately preceding, immutable, fully validated list.
    const bool cacheList=getenv("CACHE_FIRST_BLOCK_LIST")!=nullptr;
    string cachedListPath;
    struct stat cachedListStat{};
    while(!queue.empty()){
        auto [i,z,a,b]=queue.front();queue.pop_front();
        int k=roots[i];const auto& block=kept[k];const auto& sh=shapes[k];
        minRank=directSpecialAnchor?specialThreshold()+1:rankOf[k];anchorRight=sh.end;anchorFrame=State{0,1,2,3,4,5,6};
        if(cacheRank!=minRank){anchorOptions.clear();anchorTrees.clear();cacheRank=minRank;}
        int state=pos?revState[0]:sh.end;
        vector<pair<int,int>> choices;
        for(int j=3;j<=6;++j)if(left[j])for(int t:bridge[j][state])choices.push_back({j,t});
        require(int(choices.size())==count,"anchor target census");
        tie(firstJ,firstT)=choices[z];blockLo=mode==2?a:-1;blockHi=mode==2?b:-1;
        firstBlockListActive=false;
        if(const char* dir=getenv("FIRST_BLOCK_LISTS_DIR")){
            require(useAllowed,"first block list requires ordered resource mode");
            string fn=string(dir)+"/r"+to_string(i)+"p"+to_string(pattern)+"j"+to_string(pos)+"-z"+to_string(z)+".bin";
            struct stat now{};
            if(cacheList)require(stat(fn.c_str(),&now)==0&&S_ISREG(now.st_mode),"first list stat");
            const bool same=cacheList&&fn==cachedListPath&&now.st_dev==cachedListStat.st_dev&&now.st_ino==cachedListStat.st_ino&&now.st_size==cachedListStat.st_size&&now.st_mtim.tv_sec==cachedListStat.st_mtim.tv_sec&&now.st_mtim.tv_nsec==cachedListStat.st_mtim.tv_nsec&&now.st_ctim.tv_sec==cachedListStat.st_ctim.tv_sec&&now.st_ctim.tv_nsec==cachedListStat.st_ctim.tv_nsec;
            if(!same){
                firstBlockIndices.clear();
                ifstream in(fn,ios::binary);require(bool(in),"first block index list");
                uint32_t index;while(in.read(reinterpret_cast<char*>(&index),sizeof(index))){
                    require(index<kept.size()&&(firstBlockIndices.empty()||firstBlockIndices.back()<int(index)),"first block index sorted");
                    firstBlockIndices.push_back(index);
                }
                require(in.eof()&&in.gcount()==0,"first block binary format");
                if(cacheList){cachedListPath=fn;cachedListStat=now;}
            }
            firstBlockListActive=true;
        }else{firstBlockIndices.clear();cachedListPath.clear();}
        fill(begin(visits),end(visits),0);strandCalls.fill(0);strandRejects.fill(0);ticks=0;deadline=std::clock()+clock_t(rootSeconds)*CLOCKS_PER_SEC;trace={{0,k}};seamTrace.clear();
        auto emit=[&](string label){
            cerr<<(mode==2?"anchor-block-":"anchor-shard-")<<label<<" "<<pattern<<" "<<pos<<" "<<i<<" "<<k<<" "<<z<<" "<<firstJ<<" "<<firstT;
            if(mode==2)cerr<<" "<<a<<" "<<b;
        };
        emit("start");cerr<<endl;
        try{
            if(pos)anchorDfs(state,reversedMask(sh.mask),Bn-1,U-block.d,E-block.e,Q-block.q,left,pos,true,specialNeed);
            else anchorDfs(state,sh.mask,Bn-1,U-block.d,E-block.e,Q-block.q,left,0,false,specialNeed);
        }catch(const RootBudget&){
            trace.clear();emit("skip");cerr<<endl;
            if(mode==2&&getenv("ADAPTIVE_BLOCK")&&b-a>1){int mid=a+(b-a)/2;queue.push_back({i,z,a,mid});queue.push_back({i,z,mid,b});}
            continue;
        }
        emit("done");for(auto v:visits)cerr<<" "<<v;cerr<<endl;
        if(strandEnabled){cerr<<"strand-calls";for(auto v:strandCalls)cerr<<" "<<v;cerr<<" rejects";for(auto v:strandRejects)cerr<<" "<<v;cerr<<endl;}
        require(visits[0]==1&&visits[Bn-1]==0,"anchor partition visits");
    }
    if(getenv("CACHE_READY_RANKS"))cerr<<"ready-cache hits "<<readyHits<<" misses "<<readyMisses<<" entries "<<readyCache.size()<<endl;
}

void splitRun(array<int,7> left){
    require(pattern>=0&&high==low+1&&0<=low&&low<int(roots.size()),"one root and pattern required");
    const int i=low,k=roots[i],state=shapes[k].end;
    const auto& b=kept[k];const auto& v=shapes[k];
    minRank=orient?rankOf[k]:0;
    vector<pair<int,int>> choices;
    for(int j=3;j<=6;++j)if(left[j])for(int t:bridge[j][state])choices.push_back({j,t});
    require(choices.size()==size_t(pattern==0?304:52),"first choice count");
    for(int z=0;z<int(choices.size());++z)cout<<"shard "<<z<<" "<<choices[z].first<<" "<<choices[z].second<<endl;
    if(getenv("FIRST_CENSUS"))return;
    int lo=0,hi=choices.size();
    if(const char*x=getenv("FIRST_FROM"))lo=stoi(x);
    if(const char*x=getenv("FIRST_TO"))hi=stoi(x);
    require(0<=lo&&lo<=hi&&hi<=int(choices.size()),"first choice range");
    vector<int> selected;
    if(const char* list=getenv("FIRST_LIST")){
        ifstream in(list);require(bool(in),"missing shard list");
        int i,prior=-1;while(in>>i){
            require(lo<=i&&i<hi&&prior<i,"invalid shard list");selected.push_back(i);prior=i;
        }
        require(in.eof()&&!selected.empty(),"empty or invalid shard list");
    }else for(int z=lo;z<hi;++z)selected.push_back(z);
    if(const char*x=getenv("FIRST_BLOCK_FROM")){
        require(selected.size()==1&&getenv("FIRST_BLOCK_TO"),"block slice requires one shard and range");
        blockLo=stoi(x);blockHi=stoi(getenv("FIRST_BLOCK_TO"));
        require(0<=blockLo&&blockLo<blockHi&&blockHi<=int(kept.size()),"block slice range");
    }else require(!getenv("FIRST_BLOCK_TO"),"block slice requires both bounds");
    for(int z:selected){
        tie(firstJ,firstT)=choices[z];
        fill(begin(visits),end(visits),0);
        ticks=0;deadline=std::clock()+clock_t(rootSeconds)*CLOCKS_PER_SEC;
        trace={{0,k}};seamTrace.clear();
        auto emit=[&](string label){cerr<<(blockLo>=0?"block-":"shard-")<<label<<" "<<i<<" "<<k<<" "<<z<<" "<<firstJ<<" "<<firstT;if(blockLo>=0)cerr<<" "<<blockLo<<" "<<blockHi;};
        emit("start");cerr<<endl;
        try{dfs(state,v.mask,Bn-1,U-b.d,E-b.e,Q-b.q,left);}
        catch(const RootBudget&){trace.clear();emit("skip");cerr<<endl;continue;}
        emit("done");
        for(int q=0;q<Bn;++q)cerr<<" "<<visits[q];
        cerr<<endl;require(visits[0]==1&&visits[Bn-1]==0,"shard visits");
    }
}
void planRun(array<int,7> left,const char* filename){
    require(pattern>=0&&0<=low&&low<=high&&high<=int(roots.size()),"plan range");
    require(!getenv("FIRST_SPLIT")&&!getenv("FIRST_LIST")&&!getenv("FIRST_BLOCK_FROM")&&!getenv("FIRST_BLOCK_TO"),"plan mode exclusive");
    ifstream in(filename);require(bool(in),"missing shard plan");
    vector<pair<int,int>> plan;int i,z;
    const int count=pattern==0?304:52;
    while(in>>i>>z){
        pair<int,int> x{i,z};
        require(low<=i&&i<high&&0<=z&&z<count&&(plan.empty()||plan.back()<x),"invalid shard plan");
        plan.push_back(x);
    }
    require(in.eof()&&!plan.empty(),"empty or invalid shard plan");
    int lastRoot=-1;vector<pair<int,int>> choices;
    for(auto [i,z]:plan){
        const int k=roots[i],state=shapes[k].end;
        const auto& b=kept[k];const auto& v=shapes[k];
        minRank=orient?rankOf[k]:0;
        if(i!=lastRoot){
            choices.clear();
            for(int j=3;j<=6;++j)if(left[j])for(int t:bridge[j][state])choices.push_back({j,t});
            require(int(choices.size())==count,"first choice count");
            lastRoot=i;
        }
        tie(firstJ,firstT)=choices[z];
        fill(begin(visits),end(visits),0);
        ticks=0;deadline=std::clock()+clock_t(rootSeconds)*CLOCKS_PER_SEC;
        trace={{0,k}};seamTrace.clear();
        auto emit=[&](string label){cerr<<"shard-"<<label<<" "<<i<<" "<<k<<" "<<z<<" "<<firstJ<<" "<<firstT;};
        emit("start");cerr<<endl;
        try{dfs(state,v.mask,Bn-1,U-b.d,E-b.e,Q-b.q,left);}
        catch(const RootBudget&){trace.clear();emit("skip");cerr<<endl;continue;}
        emit("done");
        for(int z=0;z<Bn;++z)cerr<<" "<<visits[z];
        cerr<<endl;require(visits[0]==1&&visits[Bn-1]==0,"shard visits");
    }
}
void blockPlanRun(array<int,7> left,const char* filename){
    require(pattern>=0&&0<=low&&low<=high&&high<=int(roots.size()),"block plan range");
    require(!getenv("FIRST_SPLIT")&&!getenv("FIRST_PLAN")&&!getenv("FIRST_LIST")&&!getenv("FIRST_BLOCK_FROM")&&!getenv("FIRST_BLOCK_TO"),"block plan mode exclusive");
    ifstream in(filename);require(bool(in),"missing block plan");
    vector<array<int,4>> plan;int i,z,a,b;
    const int count=pattern==0?304:52;
    while(in>>i>>z>>a>>b){
        array<int,4> x{i,z,a,b};
        require(low<=i&&i<high&&0<=z&&z<count&&0<=a&&a<b&&b<=int(kept.size()),"invalid block plan");
        if(!plan.empty()){
            require(plan.back()<x,"block plan order");
            if(plan.back()[0]==i&&plan.back()[1]==z)require(plan.back()[3]<=a,"overlapping block plan");
        }
        plan.push_back(x);
    }
    require(in.eof()&&!plan.empty(),"empty or invalid block plan");
    int lastRoot=-1;vector<pair<int,int>> choices;
    bool adaptive=getenv("ADAPTIVE_BLOCK")!=nullptr;
    deque<array<int,4>> queue(plan.begin(),plan.end());
    while(!queue.empty()){
        auto [i,z,a,b]=queue.front();queue.pop_front();
        const int k=roots[i],state=shapes[k].end;
        const auto& block=kept[k];const auto& v=shapes[k];
        minRank=orient?rankOf[k]:0;
        if(i!=lastRoot){
            choices.clear();
            for(int j=3;j<=6;++j)if(left[j])for(int t:bridge[j][state])choices.push_back({j,t});
            require(int(choices.size())==count,"first choice count");
            lastRoot=i;
        }
        tie(firstJ,firstT)=choices[z];blockLo=a;blockHi=b;
        fill(begin(visits),end(visits),0);
        ticks=0;deadline=std::clock()+clock_t(rootSeconds)*CLOCKS_PER_SEC;
        trace={{0,k}};seamTrace.clear();
        auto emit=[&](string label){cerr<<"block-"<<label<<" "<<i<<" "<<k<<" "<<z<<" "<<firstJ<<" "<<firstT<<" "<<blockLo<<" "<<blockHi;};
        emit("start");cerr<<endl;
        try{dfs(state,v.mask,Bn-1,U-block.d,E-block.e,Q-block.q,left);}
        catch(const RootBudget&){
            trace.clear();emit("skip");cerr<<endl;
            if(adaptive&&b-a>1){int mid=a+(b-a)/2;queue.push_back({i,z,a,mid});queue.push_back({i,z,mid,b});}
            continue;
        }
        emit("done");
        for(int z=0;z<Bn;++z)cerr<<" "<<visits[z];
        cerr<<endl;require(visits[0]==1&&visits[Bn-1]==0,"block slice visits");
    }
}
void run(array<int,7> left){
    if(const char* plan=getenv("BLOCK_PLAN")){blockPlanRun(left,plan);return;}
    if(const char* plan=getenv("FIRST_PLAN")){planRun(left,plan);return;}
    if(getenv("FIRST_SPLIT")){splitRun(left);return;}
    fill(begin(visits),end(visits),0);
    int hi=high<0?int(roots.size()):high;
    require(0<=low&&low<=hi&&hi<=int(roots.size()),"root range");
    vector<int> selected;
    if(const char* list=getenv("ROOT_LIST")){
        ifstream in(list);require(bool(in),"missing root list");
        int i,prior=-1;while(in>>i){
            require(low<=i&&i<hi&&prior<i,"invalid root list");
            selected.push_back(i);prior=i;
        }
        require(in.eof()&&!selected.empty(),"empty or invalid root list");
    }else for(int i=low;i<hi;++i)selected.push_back(i);
    for(int i:selected){
        const int k=roots[i];const auto& v=shapes[k];const auto& b=kept[k];
        minRank=orient?rankOf[k]:0;
        uint64_t old[MaxBn];copy(begin(visits),end(visits),old);
        ticks=0;deadline=std::clock()+clock_t(rootSeconds)*CLOCKS_PER_SEC;
        trace={{0,k}};seamTrace.clear();
        cerr<<"root-start "<<i<<" "<<k<<endl;
        try{ dfs(v.end,v.mask,Bn-1,U-b.d,E-b.e,Q-b.q,left); }
        catch(const RootBudget&){
            copy(begin(old),end(old),begin(visits));trace.clear();
            cerr<<"root-skip "<<i<<" "<<k<<endl;continue;
        }
        cerr<<"root-done "<<i<<" "<<k;
        for(int z=0;z<Bn;++z)cerr<<" "<<visits[z]-old[z];
        cerr<<endl;
    }
    for(int j=3;j<=6;++j)cout<<left[j]<<" ";
    for(int i=0;i<Bn;++i)cout<<visits[i]<<" ";
    cout<<endl;
    require(visits[Bn-1]==0,"complete path found");
}
// Linux/POSIX accelerator: share the immutable precomputed bank and
// literal shapes through copy-on-write after initialization. Each child
// owns its search state, options caches, output files and root budget.
// Optional scheduling helper. Partition the full second-block offset
// domain by a bounded count of exact root/target-compatible extensions.
void cutPlan(const char* filename){
    require(!getenv("FORK_PLAN")&&!getenv("FORK_SHARD_PLAN")&&!getenv("FORK_BLOCK_PLAN")&&!getenv("FORK_MIXED_PLAN"),"cut mode exclusive");
    const char* outname=getenv("CUT_OUT");require(outname,"cut output required");
    ifstream in(filename);ofstream out(outname);require(bool(in)&&bool(out),"cut files");
    set<tuple<int,int,int>> seen;
    int p,i,z,limit;
    while(in>>p>>i>>z>>limit){
        require((p==0||p==1)&&0<=i&&i<int(roots.size())&&0<=z&&z<(p==0?304:52)&&limit>0,"invalid cut job");
        require(seen.emplace(p,i,z).second,"duplicate cut job");
        int k=roots[i],state=shapes[k].end;
        const auto& v=shapes[k];const auto& b=kept[k];
        vector<pair<int,int>> choices;
        for(int j:{3,p==0?5:4})for(int t:bridge[j][state])choices.push_back({j,t});
        require(int(choices.size())==(p==0?304:52),"cut targets");
        int t=choices[z].second,lo=0,count=0;
        auto emit=[&](int hi){require(lo<hi,"empty cut");out<<p<<" "<<i<<" "<<z<<" "<<lo<<" "<<hi<<" "<<count<<"\n";lo=hi;count=0;};
        if(!contains(v.mask,cls[t])){
            const auto& opts=getOptions(Bn-1,U-b.d,E-b.e,Q-b.q);
            Mask normalized=normalizeSparse(t,v.mask);
            for(int h:opts)if(disjoint(normalized,shapes[h].mask)){
                ++count;if(count==limit)emit(h+1);
            }
        }
        if(lo<int(kept.size()))emit(kept.size());
    }
    require(in.eof()&&!seen.empty()&&bool(out),"cut plan input/output");
}
void forkRun(const char* filename,int mode=0){
    require(pattern==-1&&!getenv("ROOT_LIST")&&!getenv("FIRST_SPLIT")&&!getenv("FIRST_PLAN")&&!getenv("BLOCK_PLAN"),"fork plan exclusive");
    struct Job{int p,kind,budget;string list,log,out;};
    vector<Job> jobs;set<tuple<int,int,int,int,int>> assigned;set<string> paths;
    ifstream plan(filename);require(bool(plan),"fork plan missing");
    Job j;
    while(plan>>j.p){
        if(mode==3)require(bool(plan>>j.kind>>j.budget)&&0<=j.kind&&j.kind<=2&&j.budget>=0,"mixed job mode/budget");
        else {j.kind=mode;j.budget=rootSeconds;}
        require(bool(plan>>j.list>>j.log>>j.out),"fork child paths");
        require(j.p==0||j.p==1,"fork plan pattern");
        require(j.list!=j.log&&j.list!=j.out&&j.log!=j.out,"fork plan paths");
        require(paths.insert(j.log).second&&paths.insert(j.out).second,"duplicate output path");
        ifstream list(j.list);require(bool(list),"fork root list missing");
        int i,z=-1,lo=0,hi=0,count=0;
        array<int,4> prior{-1,-1,0,0};
        while(list>>i){
            if(j.kind>=1)require(bool(list>>z)&&0<=z&&z<(j.p==0?304:52),"fork shard ordinal");
            if(j.kind==2)require(bool(list>>lo>>hi)&&0<=lo&&lo<hi&&hi<=int(kept.size()),"fork block interval");
            array<int,4> next{i,z,lo,hi};
            require(0<=i&&i<int(roots.size())&&prior<next,"fork plan order");
            if(j.kind==2&&prior[0]==i&&prior[1]==z)require(prior[3]<=lo,"child interval overlap");
            require(assigned.emplace(j.p,i,z,lo,hi).second,"duplicate fork assignment");prior=next;++count;
        }
        require(list.eof()&&count>0,"empty or invalid fork root list");
        jobs.push_back(j);
    }
    require(plan.eof()&&!jobs.empty()&&jobs.size()<=8,"invalid fork plan");
    {
        int prevP=-1,prevI=-1,prevZ=-1,prevHi=0;
        for(auto [p,i,z,a,b]:assigned){
            if(p==prevP&&i==prevI){
                require(prevZ>=0&&z>=0,"root overlaps child shard/interval");
                if(z==prevZ)require(prevHi>0&&b>0&&prevHi<=a,"shard or interval overlap");
            }
            prevP=p;prevI=i;prevZ=z;prevHi=b;
        }
    }
    for(auto &x:jobs) require(!paths.contains(x.list),"root list collides with output");
    vector<pid_t> children;
    cout.flush();cerr.flush();
    for(auto &x:jobs){
        pid_t pid=fork();require(pid>=0,"fork failed");
        if(pid==0){
            require(freopen(x.log.c_str(),"w",stderr)!=nullptr,"fork log");
            require(freopen(x.out.c_str(),"w",stdout)!=nullptr,"fork output");
            require(setenv(x.kind==2?"BLOCK_PLAN":x.kind==1?"FIRST_PLAN":"ROOT_LIST",x.list.c_str(),1)==0,"fork child plan setup");
            pattern=x.p;low=0;high=roots.size();rootSeconds=x.budget;
            if(pattern==0)run({0,0,0,4,0,1,0});
            else run({0,0,0,3,2,0,0});
            cout.flush();cerr.flush();
            _exit(0);
        }
        children.push_back(pid);
    }
    bool ok=true;
    for(size_t k=0;k<children.size();++k){
        int status;pid_t r;do{r=waitpid(children[k],&status,0);}while(r<0&&errno==EINTR);
        require(r==children[k],"waitpid failed");
        cout<<"fork-child "<<k<<" "<<status<<endl;
        ok=ok&&WIFEXITED(status)&&WEXITSTATUS(status)==0;
    }
    require(ok,"fork child failed");
}
void anchorFork(const char* filename,bool listmode=false){
    require(anchorMode&&pattern==-1,"anchor fork mode");
    struct Job{int p,pos,lo,hi,budget;string list,log,out;};
    vector<Job> jobs;set<tuple<int,int,int>> assigned;set<string> paths;
    ifstream f(filename);require(bool(f),"anchor plan missing");Job j;
    while(f>>j.p>>j.pos){
        if(listmode){require(bool(f>>j.budget>>j.list>>j.log>>j.out),"anchor list job");j.lo=0;j.hi=roots.size();}
        else require(bool(f>>j.lo>>j.hi>>j.budget>>j.log>>j.out),"anchor range job");
        require((j.p==0||j.p==1)&&0<=j.pos&&j.pos<=2&&0<=j.lo&&j.lo<j.hi&&j.hi<=int(roots.size())&&j.budget>=0,"anchor plan range");
        require(paths.insert(j.log).second&&paths.insert(j.out).second,"anchor output collision");
        if(listmode){
            ifstream list(j.list);require(bool(list),"anchor list file");int i,prev=-1,count=0;
            while(list>>i){require(0<=i&&i<int(roots.size())&&prev<i&&assigned.emplace(j.p,j.pos,i).second,"anchor list overlap/order");prev=i;++count;}
            require(list.eof()&&count>0,"invalid anchor list");
        }else for(int i=j.lo;i<j.hi;++i)require(assigned.emplace(j.p,j.pos,i).second,"overlapping anchor hypotheses");
        jobs.push_back(j);
    }
    if(listmode)for(auto& x:jobs)require(!paths.contains(x.list),"anchor list/output collision");
    require(f.eof()&&!jobs.empty()&&jobs.size()<=(getenv("ANCHOR_MAX_WORKERS")?32:8),"anchor plan invalid");
    size_t workers=jobs.size();
    if(const char* w=getenv("ANCHOR_MAX_WORKERS")){
        const int count=stoi(w);require(count>0&&count<=8,"anchor worker limit");
        workers=min<size_t>(count,jobs.size());
    }
    cout.flush();cerr.flush();map<pid_t,size_t> children;
    size_t next=0;bool ok=true;
    while(next<jobs.size()||!children.empty()){
        while(ok&&next<jobs.size()&&children.size()<workers){
            const size_t k=next++;auto &x=jobs[k];
            pid_t pid=fork();require(pid>=0,"anchor fork failed");
            if(!pid){
                require(freopen(x.log.c_str(),"w",stderr)!=nullptr,"anchor log");
                require(freopen(x.out.c_str(),"w",stdout)!=nullptr,"anchor output");
                pattern=x.p;low=x.lo;high=x.hi;rootSeconds=x.budget;
                if(listmode)require(setenv("ANCHOR_ROOT_LIST",x.list.c_str(),1)==0,"anchor child list setup");
                if(pattern==0)anchorRun({0,0,0,4,0,1,0},x.pos);
                else anchorRun({0,0,0,3,2,0,0},x.pos);
                cout.flush();cerr.flush();_exit(0);
            }
            require(children.emplace(pid,k).second,"duplicate child pid");
        }
        if(children.empty())break;
        int status;pid_t r;do{r=waitpid(-1,&status,0);}while(r<0&&errno==EINTR);
        auto it=children.find(r);require(it!=children.end(),"anchor wait failed");
        cout<<"anchor-child "<<it->second<<" "<<status<<endl;
        children.erase(it);
        ok=ok&&WIFEXITED(status)&&WEXITSTATUS(status)==0;
    }
    require(ok&&next==jobs.size(),"anchor child failed");
}
void anchorPartitionFork(const char* filename){
    require(anchorMode&&pattern==-1,"anchor partition fork");
    struct Job{int p,pos,mode,budget;string list,log,out;};
    vector<Job> jobs;set<tuple<int,int,int,int,int,int>> assigned;set<string> paths;ifstream f(filename);require(bool(f),"anchor partition plan");Job j;
    while(f>>j.p>>j.pos>>j.mode>>j.budget>>j.list>>j.log>>j.out){
        require((j.p==0||j.p==1)&&0<=j.pos&&j.pos<=2&&(j.mode==1||j.mode==2)&&j.budget>=0,"anchor partition job");
        require(paths.insert(j.log).second&&paths.insert(j.out).second,"anchor partition output collision");
        ifstream list(j.list);require(bool(list),"anchor partition child list");int i,z,a=0,b=0,n=0;
        while(list>>i>>z){
            if(j.mode==2)require(bool(list>>a>>b)&&0<=a&&a<b&&b<=int(kept.size()),"anchor child block");
            require(0<=i&&i<int(roots.size())&&0<=z&&z<(j.p==0?304:52)&&assigned.emplace(j.p,j.pos,i,z,a,b).second,"anchor partition assignment");++n;
        }
        require(list.eof()&&n>0,"anchor partition child empty");jobs.push_back(j);
    }
    require(f.eof()&&!jobs.empty()&&jobs.size()<=(getenv("ANCHOR_MAX_WORKERS")?32:8),"anchor partition plan invalid");
    for(auto &x:jobs)require(!paths.contains(x.list),"anchor partition path collision");
    tuple<int,int,int,int> key{-1,-1,-1,-1};int prevHi=0;
    for(auto [p,pos,i,z,a,b]:assigned){
        auto k=make_tuple(p,pos,i,z);
        if(k==key)require(prevHi>0&&b>0&&prevHi<=a,"anchor partition overlap");
        key=k;prevHi=b;
    }
    // Reuse the same initialized immutable bank across a larger validated plan,
    // with a bounded number of live children. All assignment checks precede fork.
    size_t workers=jobs.size();
    if(const char* w=getenv("ANCHOR_MAX_WORKERS")){
        const int count=stoi(w);require(count>0&&count<=8,"anchor worker limit");
        workers=min<size_t>(count,jobs.size());
    }
    cout.flush();cerr.flush();map<pid_t,size_t> children;
    size_t next=0;bool ok=true;
    while(next<jobs.size()||!children.empty()){
        while(ok&&next<jobs.size()&&children.size()<workers){
            const size_t k=next++;auto &x=jobs[k];
            pid_t pid=fork();require(pid>=0,"anchor partition fork");
            if(!pid){
                require(freopen(x.log.c_str(),"w",stderr)!=nullptr,"anchor partition log");
                require(freopen(x.out.c_str(),"w",stdout)!=nullptr,"anchor partition output");
                pattern=x.p;rootSeconds=x.budget;
                if(pattern==0)anchorPartitionRun({0,0,0,4,0,1,0},x.pos,x.mode,x.list.c_str());
                else anchorPartitionRun({0,0,0,3,2,0,0},x.pos,x.mode,x.list.c_str());
                cout.flush();cerr.flush();_exit(0);
            }
            require(children.emplace(pid,k).second,"duplicate child pid");
        }
        if(children.empty())break;
        int status;pid_t r;do{r=waitpid(-1,&status,0);}while(r<0&&errno==EINTR);
        auto it=children.find(r);require(it!=children.end(),"anchor partition wait");
        cout<<"anchor-partition-child "<<it->second<<" "<<status<<endl;
        children.erase(it);
        ok=ok&&WIFEXITED(status)&&WEXITSTATUS(status)==0;
    }
    require(ok&&next==jobs.size(),"anchor partition child failed");
}
void anchorMultiFilterFork(const char* filename){
    require(anchorMode&&pattern==-1,"anchor partition fork");
    struct Job{int p,pos,mode,budget;string list,log,out,allowed,prefix;};
    vector<Job> jobs;set<tuple<int,int,int,int,int,int>> assigned;set<string> paths;ifstream f(filename);require(bool(f),"anchor partition plan");Job j;
    while(f>>j.p>>j.pos>>j.mode>>j.budget>>j.list>>j.log>>j.out>>j.allowed>>j.prefix){
        require((j.p==0||j.p==1)&&0<=j.pos&&j.pos<=2&&(j.mode==1||j.mode==2)&&j.budget>=0,"anchor partition job");
        require(paths.insert(j.log).second&&paths.insert(j.out).second,"anchor partition output collision");
        ifstream list(j.list);require(bool(list),"anchor partition child list");int i,z,a=0,b=0,n=0;
        while(list>>i>>z){
            if(j.mode==2)require(bool(list>>a>>b)&&0<=a&&a<b&&b<=int(kept.size()),"anchor child block");
            require(0<=i&&i<int(roots.size())&&0<=z&&z<(j.p==0?304:52)&&assigned.emplace(j.p,j.pos,i,z,a,b).second,"anchor partition assignment");++n;
        }
        require(list.eof()&&n>0,"anchor partition child empty");jobs.push_back(j);
    }
    require(f.eof()&&!jobs.empty()&&jobs.size()<=(getenv("ANCHOR_MAX_WORKERS")?32:8),"anchor partition plan invalid");
    for(auto &x:jobs)require(!paths.contains(x.list),"anchor partition path collision");
    tuple<int,int,int,int> key{-1,-1,-1,-1};int prevHi=0;
    for(auto [p,pos,i,z,a,b]:assigned){
        auto k=make_tuple(p,pos,i,z);
        if(k==key)require(prevHi>0&&b>0&&prevHi<=a,"anchor partition overlap");
        key=k;prevHi=b;
    }
    // Reuse the same initialized immutable bank across a larger validated plan,
    // with a bounded number of live children. All assignment checks precede fork.
    size_t workers=jobs.size();
    if(const char* w=getenv("ANCHOR_MAX_WORKERS")){
        const int count=stoi(w);require(count>0&&count<=8,"anchor worker limit");
        workers=min<size_t>(count,jobs.size());
    }
    // Optional immutable prebuilt trees: exactly the same coarse trees as
    // lazy construction in each child; no additional exclusion condition.
    if(getenv("PREBUILD_RANK_TREES")){
        // The ordinary child still lazily builds any omitted rank tree.
        // Restrict only the parent cache to ranks mentioned in this plan.
        set<int> requested;set<string> resourceFiles;
        for(const auto& job:jobs)if(resourceFiles.insert(job.allowed).second){
            ifstream in(job.allowed);require(bool(in),"prebuild resource file");
            int r;while(in>>r){require(r>0,"prebuild rank");requested.insert(r);}
            require(in.eof(),"prebuild rank file");
        }
        require(!requested.empty(),"prebuild rank set");
        size_t words=0,bytes=0;
        for(const auto& [profile,ks]:profileGroups){
            require(is_sorted(ks.begin(),ks.end()),"rank words sorted");
            int r=rankOf[ks.front()];rankWords.emplace(r,&ks);
            if(ks.size()>=4096&&requested.contains(r)&&!mappedBitmaps.contains(r)){
                if(getenv("RANK_CLASS_BITMAP")){
                   auto [it,inserted]=rankBitmaps.try_emplace(r);require(inserted,"prebuilt bitmap unique");it->second=buildRankBitmap(ks);
                   words+=ks.size();for(auto& v:it->second.bits)bytes+=v.capacity()*sizeof(uint64_t);
                }else{
                   auto [it,inserted]=rankTrees.try_emplace(r);require(inserted,"prebuilt tree unique");
                   auto& nodes=it->second;buildCoarse(nodes,ks,0,ks.size());words+=ks.size();bytes+=nodes.capacity()*sizeof(PrefixNode);
                }
            }
        }
        cout<<"prebuilt immutable rank trees "<<rankTrees.size()<<" words "<<words<<" bytes "<<bytes<<endl;
    }
    // All jobs may use identical, immutable filter data. Load once before
    // fork so the read-only maps/vectors are shared by copy-on-write.
    const bool common=getenv("PRELOAD_COMMON_FILTERS")!=nullptr;
    if(common){
        require(!useAllowed&&prefixNext.empty(),"common filter precondition");
        for(const auto& x:jobs)require(x.allowed==jobs.front().allowed&&x.prefix==jobs.front().prefix,"common filter paths differ");
        loadAllowed(jobs.front().allowed.c_str());
        if(jobs.front().prefix!="-")loadOrdered(jobs.front().prefix.c_str());
        for(const auto& [p,ks]:profileGroups){require(is_sorted(ks.begin(),ks.end()),"rank words sorted");rankWords.emplace(rankOf[ks.front()],&ks);}
        cout<<"preloaded identical immutable resource and prefix filters for "<<jobs.size()<<" jobs"<<endl;
    }
    cout.flush();cerr.flush();map<pid_t,size_t> children;
    size_t next=0;bool ok=true;
    while(next<jobs.size()||!children.empty()){
        while(ok&&next<jobs.size()&&children.size()<workers){
            const size_t k=next++;auto &x=jobs[k];
            pid_t pid=fork();require(pid>=0,"anchor partition fork");
            if(!pid){
                require(freopen(x.log.c_str(),"w",stderr)!=nullptr,"anchor partition log");
                require(freopen(x.out.c_str(),"w",stdout)!=nullptr,"anchor partition output");
                pattern=x.p;rootSeconds=x.budget;
                if(!common){
                require(!useAllowed&&prefixNext.empty(),"multi filter parent must not carry resource filter");
                loadAllowed(x.allowed.c_str());
                if(x.prefix!="-")loadOrdered(x.prefix.c_str());
                for(const auto& [p,ks]:profileGroups){require(is_sorted(ks.begin(),ks.end()),"rank words sorted");rankWords.emplace(rankOf[ks.front()],&ks);}
                }else require(useAllowed&&x.allowed==jobs.front().allowed&&x.prefix==jobs.front().prefix,"shared filter identity");
                
                if(pattern==0)anchorPartitionRun({0,0,0,4,0,1,0},x.pos,x.mode,x.list.c_str());
                else anchorPartitionRun({0,0,0,3,2,0,0},x.pos,x.mode,x.list.c_str());
                cout.flush();cerr.flush();_exit(0);
            }
            require(children.emplace(pid,k).second,"duplicate child pid");
        }
        if(children.empty())break;
        int status;pid_t r;do{r=waitpid(-1,&status,0);}while(r<0&&errno==EINTR);
        auto it=children.find(r);require(it!=children.end(),"anchor partition wait");
        cout<<"anchor-partition-child "<<it->second<<" "<<status<<endl;
        children.erase(it);
        ok=ok&&WIFEXITED(status)&&WEXITSTATUS(status)==0;
    }
    require(ok&&next==jobs.size(),"anchor partition child failed");
}
void directBandFork(const char* filename){
    require(anchorMode&&!specialAnchorMode&&pattern==-1&&!census,"direct band parent must be ordinary anchor mode");
    int mx=*max_element(rankOf.begin(),rankOf.end());
    vector<array<int,3>> prof(mx+1);
    for(const auto& [p,ks]:profileGroups)prof[rankOf[ks.front()]]=p;
    struct Mode{int lo,hi;vector<int> rr;array<vector<array<int,4>>,MaxBn+1>sums;};
    map<tuple<int,int,int,int>,Mode> modes;
    auto setup=[&](int al,int ah,int lo,int hi)->const Mode&{
        require(1<=al&&al<=ah&&ah<mx,"A rank bounds");
        auto key=make_tuple(al,ah,lo,hi);if(auto it=modes.find(key);it!=modes.end())return it->second;
        require(ah<lo&&lo<=hi&&hi<=mx,"B rank bounds");
        Mode md{lo,hi,{},{}};
        md.sums[0].push_back({0,0,0,0});
        for(int n=1;n<=Bn;++n){
            set<array<int,4>> sums;
            for(auto [d,e,q,m]:md.sums[n-1]){
                for(int r=al;r<=ah;++r){auto[a,b,c]=prof[r];if(d+a<=U&&e+b<=E&&q+c<=Q)sums.insert({d+a,e+b,q+c,m|1});}
                for(int r=lo;r<=hi;++r){auto[a,b,c]=prof[r];if(d+a<=U&&e+b<=E&&q+c<=Q)sums.insert({d+a,e+b,q+c,m|2});}
            }
            md.sums[n].assign(sums.begin(),sums.end());
        }
        specialSums=md.sums;
        for(int k=0;k<int(kept.size());++k){
            const auto& b=kept[k];if(al<=rankOf[k]&&rankOf[k]<=ah&&specialCan(Bn-1,U-b.d,E-b.e,Q-b.q,2,hi+1))md.rr.push_back(k);
        }
        cout<<"direct-band-census "<<al<<" "<<ah<<" "<<lo<<" "<<hi<<" "<<md.rr.size()<<endl;
        for(int i=0;i<int(md.rr.size());++i)cout<<"direct-band-root "<<al<<" "<<ah<<" "<<lo<<" "<<hi<<" "<<i<<" "<<md.rr[i]<<" "<<rankOf[md.rr[i]]<<endl;
        return modes.emplace(key,std::move(md)).first->second;
    };
    struct Job{int al,ah,lo,hi,p,pos,budget;string list,log,out;};ifstream f(filename);require(bool(f),"direct band plan");
    vector<Job> jobs;Job j;set<string> paths;set<tuple<int,int,int,int,int,int,int>>assigned;
    while(f>>j.al>>j.ah>>j.lo>>j.hi>>j.p>>j.pos>>j.budget>>j.list>>j.log>>j.out){
        require((j.p==0||j.p==1)&&0<=j.pos&&j.pos<=2&&j.budget>=0,"direct band job");
        require(paths.insert(j.log).second&&paths.insert(j.out).second,"direct band output collision");
        const auto& md=setup(j.al,j.ah,j.lo,j.hi);ifstream list(j.list);require(bool(list),"direct band list");
        int i,prev=-1,n=0;
        while(list>>i){require(0<=i&&i<int(md.rr.size())&&prev<i&&assigned.emplace(j.al,j.ah,j.lo,j.hi,j.p,j.pos,i).second,"direct band list overlap/order");prev=i;++n;}
        require(list.eof()&&n>0,"direct band list empty");jobs.push_back(j);
    }
    require(f.eof()&&!jobs.empty()&&jobs.size()<=256,"direct band plan invalid");
    for(const auto&j:jobs)require(!paths.contains(j.list),"direct band list/output collision");
    int workers=1;if(const char* w=getenv("ANCHOR_MAX_WORKERS"))workers=stoi(w);require(0<workers&&workers<=8,"direct band workers");
    cout.flush();cerr.flush();map<pid_t,size_t> children;size_t next=0;bool ok=true;
    while(next<jobs.size()||!children.empty()){
        while(ok&&next<jobs.size()&&children.size()<size_t(workers)){
            size_t k=next++;auto& x=jobs[k];pid_t pid=fork();require(pid>=0,"direct band fork");
            if(!pid){
                require(freopen(x.log.c_str(),"w",stderr)!=nullptr&&freopen(x.out.c_str(),"w",stdout)!=nullptr,"direct band log/out");
                const auto& md=modes.at({x.al,x.ah,x.lo,x.hi});roots=md.rr;specialSums=md.sums;specialAnchorMode=true;directSpecialAnchor=true;specialLo=x.al;specialHi=x.ah;secondLo=x.lo;secondHi=x.hi;specialNeed=2;
                pattern=x.p;low=0;high=roots.size();rootSeconds=x.budget;
                require(setenv("ANCHOR_ROOT_LIST",x.list.c_str(),1)==0,"direct band root list");
                array<int,7> left=x.p==0?array<int,7>{0,0,0,4,0,1,0}:array<int,7>{0,0,0,3,2,0,0};
                anchorRun(left,x.pos);
                cout.flush();cerr.flush();_exit(0);
            }
            require(children.emplace(pid,k).second,"direct band pid");
        }
        if(children.empty())break;
        int status;pid_t r;do{r=waitpid(-1,&status,0);}while(r<0&&errno==EINTR);
        auto it=children.find(r);require(it!=children.end(),"direct band wait");
        cout<<"direct-band-child "<<it->second<<" "<<status<<endl;children.erase(it);
        ok=ok&&WIFEXITED(status)&&WEXITSTATUS(status)==0;
    }
    require(ok&&next==jobs.size(),"direct band child failed");
}

}
int main(int argc,char** argv){
    require(argc==4||argc==7,"usage: check bank.tsv weight deficit [pattern low high]");
    orient=getenv("NO_ORIENT")==nullptr;
    anchorMode=getenv("ANCHOR")!=nullptr;require(!anchorMode||orient,"anchor reversal required");
    const char* lo=getenv("SPECIAL_LO");const char* hi=getenv("SPECIAL_HI");const char* sp=getenv("SPECIAL_RANK");
    require(bool(lo)==bool(hi)&&!(sp&&lo),"choose a special rank or a closed interval");
    specialAnchorMode=getenv("ZERO_ANCHOR")!=nullptr||sp||lo;
    if(sp)specialLo=specialHi=stoi(sp);
    if(lo){specialLo=stoi(lo);specialHi=stoi(hi);}
    const char* slo=getenv("SPECIAL_SECOND_LO");const char* shi=getenv("SPECIAL_SECOND_HI");
    require(bool(slo)==bool(shi)&&(!slo||lo),"second interval requires explicit first interval");
    if(slo){secondLo=stoi(slo);secondHi=stoi(shi);require(secondLo>0&&secondHi>=secondLo,"second interval");}
    directSpecialAnchor=getenv("DIRECT_SPECIAL_ANCHOR")!=nullptr;
    require(!directSpecialAnchor||(anchorMode&&specialAnchorMode&&secondLo),"direct A anchor requires two special intervals");
    require(!specialAnchorMode||anchorMode,"special-anchor mode requires anchor mode");
    census=getenv("CENSUS")!=nullptr;
    if(argc==7){pattern=stoi(argv[4]);low=stoi(argv[5]);high=stoi(argv[6]);require(0<=pattern&&pattern<=2,"pattern");}
    if(const char* x=getenv("ROOT_SECONDS")){rootSeconds=stoi(x);require(rootSeconds>0&&(pattern>=0||getenv("FORK_PLAN")||getenv("FORK_SHARD_PLAN")||getenv("FORK_BLOCK_PLAN")||getenv("FORK_MIXED_PLAN")),"root budget");}
    U=stoi(argv[2]);int S=stoi(argv[3]);
    require(56<=U&&U<=56&&S>=0&&7*S<=60-U,"weight-seven five-join resources");
    E=U-40-S;Bn=6;Q=60-U-7*S;
    init();strandEnabled=getenv("STRAND_BOUND")!=nullptr;strandDual=getenv("STRAND_DUAL")!=nullptr;require(!strandDual||strandEnabled,"dual requires strand bound");if(strandEnabled)initStrand();load(argv[1]);if(const char* f=getenv("ALLOWED_RANK_TUPLES")){require(anchorMode,"allowed resource filter only for ordinary anchor mode");loadAllowed(f);for(const auto& [p,ks]:profileGroups){require(is_sorted(ks.begin(),ks.end()),"rank words sorted");rankWords.emplace(rankOf[ks.front()],&ks);}}if(const char* f=getenv("ALLOWED_ADJACENCY")){require(useAllowed||getenv("ANCHOR_MULTI_FILTER_PLAN"),"adjacency requires allowed tuple mode");loadAdj(f);}if(const char* f=getenv("ALLOWED_TRIPLES")){require(useAllowed||getenv("ANCHOR_MULTI_FILTER_PLAN"),"triple filter requires allowed tuple mode");loadTriple(f);}if(const char* f=getenv("ORDERED_PREFIXES")){require(useAllowed,"prefix requires allowed tuple mode");loadOrdered(f);}if(const char* f=getenv("SHARED_SHAPES_OUTPUT")){writeShapes(f);return 0;}if(census)return 0;masks();if(const char* bm=getenv("RANK_BITMAP_FILE"))loadMappedBitmaps(bm,getenv("RANK_BITMAP_META"));
    if(const char* bd=getenv("DIRECT_BAND_PLAN")){directBandFork(bd);return 0;}
    if(anchorMode){if(const char* ap=getenv("ANCHOR_MULTI_FILTER_PLAN")){require(!getenv("ANCHOR_PARTITION_PLAN")&&!getenv("ALLOWED_RANK_TUPLES")&&!getenv("ORDERED_PREFIXES"),"multi filter plan exclusive");anchorMultiFilterFork(ap);return 0;}if(const char* ap=getenv("ANCHOR_PARTITION_PLAN")){require(!getenv("ANCHOR_LIST_PLAN")&&!getenv("ANCHOR_PLAN"),"anchor plan exclusive");anchorPartitionFork(ap);return 0;}if(const char* ap=getenv("ANCHOR_LIST_PLAN")){require(!getenv("ANCHOR_PLAN"),"anchor plan exclusive");anchorFork(ap,true);return 0;}if(const char* ap=getenv("ANCHOR_PLAN")){anchorFork(ap);return 0;}const char* v=getenv("ANCHOR_POS");require(v&&pattern>=0,"anchor position/pattern");if(pattern==0)anchorRun({0,0,0,4,0,1,0},stoi(v));else anchorRun({0,0,0,3,2,0,0},stoi(v));return 0;}
    if(const char* cp=getenv("CUT_PLAN")){cutPlan(cp);return 0;}
    if(const char* fp=getenv("FORK_PLAN")){require(!getenv("FORK_SHARD_PLAN")&&!getenv("FORK_BLOCK_PLAN")&&!getenv("FORK_MIXED_PLAN"),"fork modes exclusive");forkRun(fp);return 0;}
    if(const char* fp=getenv("FORK_SHARD_PLAN")){require(!getenv("FORK_BLOCK_PLAN")&&!getenv("FORK_MIXED_PLAN"),"fork modes exclusive");forkRun(fp,1);return 0;}
    if(const char* fp=getenv("FORK_BLOCK_PLAN")){require(!getenv("FORK_MIXED_PLAN"),"fork modes exclusive");forkRun(fp,2);return 0;}
    if(const char* fp=getenv("FORK_MIXED_PLAN")){forkRun(fp,3);return 0;}
    if(pattern<0||pattern==0)run({0,0,0,4,0,1,0});
    if(pattern<0||pattern==1)run({0,0,0,3,2,0,0});
}

