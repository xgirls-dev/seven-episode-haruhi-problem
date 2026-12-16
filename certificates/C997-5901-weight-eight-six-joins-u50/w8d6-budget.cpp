#include "u24-geometry.hpp"
#include <climits>
using namespace u24;
struct Block { int d,e,q; string spelling; };
struct Variant { Mask classes; int end; };
vector<Block> blocks;
struct Shape { Mask normal; vector<uint16_t> classes; State end; };
vector<Shape> templates;
uint16_t invClass[N][C];
vector<Mask> intersections[10][55][15][11];
bool ready[10][55][15][11]{};
constexpr int Batch=16;
int qmove[N], bmove[N];
int U,E,Q, Bn=8, minRank=0;
int ranks[10][55][15][11];
vector<int> rankOf, roots;
bool orient=true, census=false;
int lo=0,hi=-1;
int firstType=0,firstA=0,firstB=INT_MAX;
bool firstLog=false;

bool intermediate_bad=false;
vector<int> ordinal;
vector<int> edges[6][N];
vector<int> candidates[10][55][15][11];
bool listed[10][55][15][11]{};
map<array<int,3>,vector<int>> grouped;
bool feasible[10][55][15][11];
uint64_t visits[10], survivors=0;
int ids[117649];
vector<array<int,3>> trace;
struct RootBudget {};
std::chrono::steady_clock::time_point deadline;
uint64_t budgetTick=0;
vector<bool> selectRoot;
int rootSeconds=0;

// Deliberate superset: no restriction on the intermediate windows.
bool fit(int j,const int* a) {
    if(!good(a+j))return false;
    if(intermediate_bad)for(int k=1;k<j;++k)if(good(a+k))return false;
    return true;
}
vector<State> reference(int j) {
    vector<State> r;
    int a[11]={0,1,2,3,4,5};
    int p=1;
    for(int k=0;k<j;++k)p*=7;
    for(int i=0;i<p;++i) {
        int t=i;
        for(int k=0;k<j;++k){a[6+k]=t%7;t/=7;}
        if(!fit(j,a))continue;
        State b{};
        copy_n(a+j,6,b.begin());
        int mask=0;
        for(int k=0;k<6;++k)mask|=1<<b[k];
        b[6]=countr_zero(unsigned(127^mask));r.push_back(b);
    }
    sort(r.begin(),r.end());
    require(adjacent_find(r.begin(),r.end())==r.end(),"duplicate bridge");
    return r;
}
vector<State> permutation_reference(int j) {
    vector<State> r;
    int a[11]={0,1,2,3,4,5};
    vector<int> letters(j+1);iota(letters.begin(),letters.end()-1,0);
    letters.back()=6;
    do {
        copy_n(letters.begin(),j,a+6);
        if(fit(j,a)) {
            State b{};
            copy_n(a+j,6,b.begin());b[6]=letters.back();
            r.push_back(b);
        }
    }while(next_permutation(letters.begin(),letters.end()));
    sort(r.begin(),r.end());return r;
}
void transitions(){
    geometry();
    for(int s=0;s<N;++s)ids[code(states[s])]=s;
    for(int s=0;s<N;++s) {
        auto a=states[s];
        qmove[s]=ids[code({a[1],a[2],a[3],a[4],a[5],a[6],a[0]})];
        bmove[s]=ids[code({a[2],a[3],a[4],a[5],a[1],a[6],a[0]})];
        require(cls[qmove[s]]==cls[s],"q changes class");
    }
    auto rev=[](int i){auto s=states[i];reverse(s.begin(),s.begin()+6);return ids[code(s)];};
    for(int s=0;s<N;++s) {
        require(cls[rev(s)]==cls[rev(cls[s])],"reverse classes");
        require(O[Right][rev(O[Right][s])]==rev(s),"reverse O");
        require(A[Right][rev(A[Right][s])]==rev(s),"reverse A");
        require(bmove[rev(bmove[s])]==rev(s),"reverse B");
        require(qmove[rev(qmove[s])]==rev(s),"reverse q");
    }
    for(int j=3;j<=5;++j) {
        auto ref=reference(j);
        require(ref==permutation_reference(j),"bridge generators disagree");
        int indeg[N]{};
        for(int s=0;s<N;++s) {
            for(auto a:ref) {
                for(auto &c:a)c=states[s][c];
                int t=ids[code(a)];
                require(states[t]==a,"mapped bridge state");
                edges[j][s].push_back(t);
                ++indeg[t];
            }
            sort(edges[j][s].begin(),edges[j][s].end());
        }
        for(int n:indeg)require(n==int(ref.size()),"incoming bridge count");
        if(intermediate_bad) require(ref.size()==(j==3?8:j==4?44:296),"intermediate-bad bridge count");
        auto rev=[](int i){auto s=states[i];reverse(s.begin(),s.begin()+6);return ids[code(s)];};
        for(int s=0;s<N;++s)for(int t:edges[j][s]){
            const auto& r=edges[j][rev(t)];
            require(binary_search(r.begin(),r.end(),rev(s)),"reverse join");
        }
        cout<<"bridges "<<j<<" "<<ref.size()<<"\n";
    }
}
const vector<int>& choices(int n,int d,int e,int q){
    auto& c=candidates[n][d][e][q];
    if(listed[n][d][e][q])return c;
    listed[n][d][e][q]=true;
    for(const auto& [p,group]:grouped){
        const auto [dd,ee,qq]=p;
        if(dd>d||ee>e||qq>q||!feasible[n-1][d-dd][e-ee][q-qq])continue;
        c.insert(c.end(),group.begin(),group.end());
    }
    sort(c.begin(),c.end());
    return c;
}
void bank(const string& path){
    ifstream in(path);
    require(bool(in),"missing bank");
    int d,e,q,r,close;
    string str;
    while(in>>d>>e>>q>>r>>close>>str){
        require(d>=0&&e>=0&&q>=0&&r>=0,"negative resources");
        if(d>U||e>E||q>Q||r)continue;
        require(str.find_first_not_of("012345ABq")==string::npos,"unexpected block instruction");
        blocks.push_back({d,e,q,str});
    }
    require(in.eof()&&!blocks.empty(),"incomplete bank");
    set<string> spellings;
    for (const auto& b : blocks) require(spellings.insert(b.spelling).second,"duplicate block");
    cout<<"bank "<<blocks.size()<<"\n";
    map<array<int,3>,int> profileCounts;
    for(const auto& b:blocks)++profileCounts[{b.d,b.e,b.q}];
    vector<pair<int,array<int,3>>> ranked;
    for(const auto& [p,n]:profileCounts)ranked.push_back({n,p});
    sort(ranked.begin(),ranked.end());
    map<array<int,3>,int> byRank;
    for(int i=0;i<int(ranked.size());++i)byRank[ranked[i].second]=i+1;
    for(const auto& b:blocks)rankOf.push_back(byRank.at({b.d,b.e,b.q}));
    for(int i=0;i<int(blocks.size());++i) {
        const auto& b=blocks[i]; grouped[{b.d,b.e,b.q}].push_back(i);
    }
    for(int q=0;q<=Q;++q)feasible[0][0][0][q]=true;
    for(int n=1;n<=Bn;++n)for(int d=0;d<=U;++d)for(int e=0;e<=E;++e)for(int q=0;q<=Q;++q){
        for(const auto& [p,group]:grouped){
            auto [dd,ee,qq]=p;
            if(dd>d||ee>e||qq>q||!feasible[n-1][d-dd][e-ee][q-qq])continue;
            feasible[n][d][e][q]=true;
            ranks[n][d][e][q]=max(ranks[n][d][e][q],n==1?rankOf[group.front()]:ranks[n-1][d-dd][e-ee][q-qq]);
        }
    }
    vector<int> kept=choices(Bn,U,E,Q);
    for(int i:kept) {
        const auto& b=blocks[i];
        if(!orient || rankOf[i]<=ranks[Bn-1][U-b.d][E-b.e][Q-b.q])roots.push_back(i);
    }
    cout<<"root census "<<kept.size()<<" "<<roots.size()<<"\n";
    if(census){
        for(size_t p=0;p<roots.size();++p) {
            const auto& a=blocks[roots[p]];
            cout<<"root "<<p<<" "<<roots[p]<<" "<<a.d<<" "<<a.e<<" "<<a.q<<" "<<rankOf[roots[p]]<<" "<<a.spelling<<"\n";
        }
        return;
    }
    for(const auto* list:{&choices(1,2,3,1),&choices(2,0,0,0)})
        kept.insert(kept.end(),list->begin(),list->end());
    sort(kept.begin(),kept.end()); kept.erase(unique(kept.begin(),kept.end()),kept.end());
    ordinal.assign(blocks.size(),-1);
    for(int i=0;i<int(kept.size());++i)ordinal[kept[i]]=i;
    cout<<"mask spellings "<<kept.size()<<"\n";
    auto literal=[](int s,const Block& b) {
        int t=s;Mask m{};add(m,cls[t]);int def=0,k=0,q=0;
        for(int i=0;i<int(b.spelling.size());++i){
            char c=b.spelling[i];
            const bool seam=(c=='A'||c=='B'||c=='q');
            require((i%2)==seam,"bad spelling form");
            if(c=='q'){
                t=qmove[t];++q;
            } else if(seam){
                t=c=='A'?A[Right][t]:bmove[t];
                require(!contains(m,cls[t]),"seam repeat");add(m,cls[t]);
            } else {
                ++k;def+=5-(c-'0');
                for(int z=0;z<c-'0';++z){
                    t=O[Right][t];require(!contains(m,cls[t]),"O repeat");add(m,cls[t]);
                }
            }
        }
        require(def==b.d&&5+2*def-k+q==b.e&&q==b.q,"bad block resources");
        require(sizeOf(m)==30+11*def-6*b.e+5*q,"bad block class count");
        return Variant{m,t};
    };
    for(int i:kept){
        const auto t=literal(0,blocks[i]);
        Shape sh;
        sh.end=states[t.end];sh.normal=t.classes;
        for(int w=0;w<12;++w)for(uint64_t word=t.classes[w];word;word&=word-1)
            sh.classes.push_back(w*64+countr_zero(word));
        templates.push_back(move(sh));
    }
    const bool check_all=getenv("VERIFY_RELABEL")!=nullptr;
    for(int s=0;s<N;++s) {
        array<bool,C> seen{};
        for(int c=0;c<C;++c){
            int j=normalize[s][c];
            require(j<C&&!seen[j],"class relabel is not bijective");
            seen[j]=true; invClass[s][j]=c;
        }
        if(check_all || s%433==0)for(int i=0;i<int(kept.size());i+=check_all?1:41){
            const auto& sh=templates[i]; Mask actual{};
            for(int c:sh.classes) add(actual,invClass[s][c]);
            auto end=sh.end;
            for(int& c:end)c=states[s][c];
            int t=ids[code(end)];require(states[t]==end,"relabeled end");
            const auto ctrl=literal(s,blocks[kept[i]]);
            require(ctrl.classes==actual&&ctrl.end==t,"mask relabel mismatch");
        }
    }
}

Mask normalized_occupied(int state, const Mask& used, bool invert){
    Mask output{};
    for(int w=0;w<12;++w){
        uint64_t all=w==11?(uint64_t{1}<<(C-64*11))-1:~uint64_t{0};
        for(uint64_t word=invert?(all^used[w]):used[w];word;word&=word-1)
            add(output,normalize[state][w*64+countr_zero(word)]);
    }
    if(invert)for(int w=0;w<12;++w){
        uint64_t all=w==11?(uint64_t{1}<<(C-64*11))-1:~uint64_t{0};
        output[w]^=all;
    }
    return output;
}

void dfs(int state,const Mask& mask,int n,int d,int e,int q,array<int,6> left) {
    ++visits[n];
    if(rootSeconds && (++budgetTick & 16383)==0 && std::chrono::steady_clock::now()>=deadline)throw RootBudget{};

    if(n==0){
        require(d==0&&e==0&&left[3]+left[4]+left[5]==0,"incomplete terminal resources");
        ++survivors;
        cout<<"path";
        for(auto a:trace)cout<<" "<<a[0]<<":"<<a[1]<<":"<<blocks[a[2]].spelling;
        cout<<" classes="<<sizeOf(mask)<<endl;
        return;
    }
    if(n && ranks[n][d][e][q]<minRank)return;
    const bool invert=sizeOf(mask)>C/2;
    for(int j=3;j<=5;++j){
        if(left[j]==0 || (n==Bn-1 && firstType && j!=firstType))continue;
        --left[j];
        for(int k=0;k<int(edges[j][state].size());++k) {
            const int t=edges[j][state][k];
            if(n==Bn-1 && firstType && (k<firstA||k>=firstB))continue;
            if(n==Bn-1 && firstLog)cerr<<"bridge-start "<<j<<" "<<k<<" "<<t<<"\n";
            if(!contains(mask,cls[t])){
                const auto& opts=choices(n,d,e,q);
                // The direct mask test is equivalent to normalization, but
                // usually aborts in a few bits when only a few candidates fit.
                if(opts.size()<=size_t(n<=3?48:16)) {
                    for(int i:opts){
                        if(n==1&&rankOf[i]<minRank)continue;
                        const auto& sh=templates.at(ordinal[i]);
                        bool hit=false;
                        for(int c:sh.classes)if(contains(mask,invClass[t][c])){hit=true;break;}
                        if(hit)continue;
                        Mask next=mask;for(int c:sh.classes)add(next,invClass[t][c]);
                        auto end=sh.end;for(int& c:end)c=states[t][c];
                        const Block& b=blocks[i];
                        trace.push_back({j,t,i});
                        dfs(ids[code(end)],next,n-1,d-b.d,e-b.e,q-b.q,left);
                        trace.pop_back();
                    }
                } else {
                const Mask normalized=normalized_occupied(t,mask,invert);
                auto& common=intersections[n][d][e][q];
                if(!ready[n][d][e][q]){
                    ready[n][d][e][q]=true;
                    for(int i=0;i<int(opts.size());i+=Batch){
                        Mask m=templates.at(ordinal[opts[i]]).normal;
                        for(int k=i+1;k<min(int(opts.size()),i+Batch);++k){
                            const auto& sh=templates.at(ordinal[opts[k]]);
                            for(int w=0;w<12;++w)m[w]&=sh.normal[w];
                        }
                        common.push_back(m);
                    }
                }
                for(int g=0;g<int(common.size());++g){
                    if(!disjoint(normalized,common[g]))continue;
                    for(int k=g*Batch;k<min(int(opts.size()),(g+1)*Batch);++k){
                        const int i=opts[k];
                        if(n==1&&rankOf[i]<minRank)continue;
                        const auto& sh=templates[ordinal[i]];
                        if(!disjoint(normalized,sh.normal))continue;
                        Mask next=mask;
                        for(int c:sh.classes)add(next,invClass[t][c]);
                        auto end=sh.end;for(int& c:end)c=states[t][c];
                        const Block& b=blocks[i];
                        trace.push_back({j,t,i});
                        dfs(ids[code(end)],next,n-1,d-b.d,e-b.e,q-b.q,left);
                        trace.pop_back();
                    }
                }
            }
            }
            if(n==Bn-1 && firstLog) {
                cerr<<"bridge-done "<<j<<" "<<k<<" "<<t<<" "<<survivors;
                for(int i=Bn-1;i>=0;--i)cerr<<" "<<visits[i];
                cerr<<"\n";
            }
        }
        ++left[j];
    }
}
void run(int D,int E,int Q,int n,int t3,int t4,int t5) {
    survivors=0;fill(begin(visits),end(visits),0);
    array<int,6> left{0,0,0,t3,t4,t5};
    require(t3+t4+t5==n-1,"join count");
    const bool target=(D==U&&E==::E&&Q==::Q&&n==Bn);
    const auto& starts=target?roots:choices(n,D,E,Q);
    int l=target?lo:0, h=target&&hi>=0?hi:int(starts.size());
    require(0<=l&&l<=h&&h<=int(starts.size()),"bad root range");
    if(const char* selection=getenv("ROOT_ONLY")){
        require(target,"root selection requires target run");
        ifstream list(selection);
        require(bool(list),"cannot open root selection");
        selectRoot.assign(starts.size(),false);
        int p,last=-1;
        while(list>>p){
            require(p>=l&&p<h&&p>last,"root selection must be sorted, unique and in range");
            selectRoot[p]=true; last=p;
        }
        require(list.eof()&&last>=0,"invalid or empty root selection");
    }
    for(int p=l;p<h;++p){
        const int i=starts[p];
        if(!selectRoot.empty()&&!selectRoot[p]){
            cerr<<"root-omitted "<<p<<" "<<i<<"\n";
            continue;
        }
        require(ordinal[i]>=0,"unmapped root spelling");
        const auto& v=templates[ordinal[i]];const Block& b=blocks[i];
        minRank=target&&orient?rankOf[i]:0;
        trace.push_back({0,0,i});
        if(target)cerr<<"root-start "<<p<<" "<<i<<"\n";
        uint64_t saved[10];
        if(rootSeconds)copy(begin(visits),end(visits),saved);
        const uint64_t priorSurvivors=survivors;
        if(rootSeconds)deadline=std::chrono::steady_clock::now()+std::chrono::seconds(rootSeconds);
        budgetTick=0;
        try {
            dfs(ids[code(v.end)],v.normal,n-1,D-b.d,E-b.e,Q-b.q,left);
        }catch(const RootBudget&){
            cerr<<"root-skip "<<p<<" "<<i<<" "<<survivors-priorSurvivors<<" "<<budgetTick<<"\n";
            survivors=priorSurvivors;
            copy(begin(saved),end(saved),visits);
            trace.clear();
            continue;
        }
        if(target) {
            cerr<<"root-done "<<p<<" "<<i<<" "<<survivors;
            for(int k=n-1;k>=0;--k)cerr<<" "<<visits[k];
            cerr<<"\n";
        }
        trace.pop_back();
    }
    cout<<"run "<<D<<" "<<E<<" "<<Q<<" "<<n<<" "<<t3<<" "<<t4<<" "<<t5<<" visits";
    for(int k=n-1;k>=0;--k)cout<<" "<<visits[k];
    cout<<" survivors "<<survivors<<endl;
}
int main(int argc,char** argv){
    require(argc==4||argc==6,"usage: endpoint bank U {census|one-t4|two-t4|one-t5}");
    U=stoi(argv[2]);Bn=7;E=U-40;Q=54-U;
    require(U>=44&&U<=54,"U must be 44 through 54");
    string mode=argv[3];
    if(mode.ends_with("-bad")){intermediate_bad=true;mode.resize(mode.size()-4);}
    census=(mode=="census");
    orient=getenv("NO_ORIENT")==nullptr;
    if(argc==6){lo=stoi(argv[4]);hi=stoi(argv[5]);}
    firstLog=getenv("FIRST_LOG")!=nullptr;
    if(const char* e=getenv("ROOT_SECONDS")){
        rootSeconds=stoi(e);
        require(rootSeconds>=1&&!firstLog&&!getenv("FIRST_TYPE"),"budgeted sweep requires whole roots with no bridge logging");
    }
    if(const char* e=getenv("FIRST_TYPE")){
        firstType=stoi(e);
        const char* a=getenv("FIRST_LO"),*b=getenv("FIRST_HI");
        require((firstType==3||firstType==4||firstType==5)&&a&&b&&argc==6&&hi==lo+1,"bad first split");
        firstA=stoi(a); firstB=stoi(b);
        int cap=intermediate_bad?(firstType==3?8:firstType==4?44:296):(firstType==3?24:firstType==4?120:720);
        require(0<=firstA && firstA<firstB && firstB<=cap,"bad bridge range");
    }else require(!getenv("FIRST_LO")&&!getenv("FIRST_HI"),"missing FIRST_TYPE");
    transitions();bank(argv[1]);
    if(census)return 0;
    if(mode=="marked-control") run(2,3,1,1,0,0,0);
    else if(mode=="control") for(int j=3;j<=5;++j)run(0,0,0,2,j==3,j==4,j==5);
    else if(mode=="one-t4") {require(Bn==9,"one T4 mode needs D8=1");run(U,E,Q,9,7,1,0);}
    else if(mode=="two-t4")run(U,E,Q,7,4,2,0);
    else if(mode=="one-t5")run(U,E,Q,7,5,0,1);
    else require(false,"bad mode");
}
