#include "u24-geometry.hpp"
using namespace u24;
struct Block { int d,e,q; string spelling; };
struct Variant { Mask classes; int end; };
vector<Block> blocks;
vector<Variant> variants[N];
int qmove[N], bmove[N];
int U,E,Q, minRank=0;
int ranks[9][49][9][7];
vector<int> rankOf, roots;
bool orient=true, census=false;
int lo=0,hi=-1;

bool intermediate_bad=false;
vector<int> ordinal;
vector<int> edges[6][N];
vector<int> candidates[9][49][9][7];
bool feasible[9][49][9][7];
uint64_t visits[10], survivors=0;
int ids[117649];
vector<array<int,3>> trace;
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
    map<array<int,3>,vector<int>> grouped;
    for(int i=0;i<int(blocks.size());++i) {
        const auto& b=blocks[i]; grouped[{b.d,b.e,b.q}].push_back(i);
    }
    for(int q=0;q<=Q;++q)feasible[0][0][0][q]=true;
    for(int n=1;n<=8;++n)for(int d=0;d<=U;++d)for(int e=0;e<=E;++e)for(int q=0;q<=Q;++q){
        auto& c=candidates[n][d][e][q];
        for(const auto& [p,group]:grouped){
            auto [dd,ee,qq]=p;
            if(dd>d||ee>e||qq>q||!feasible[n-1][d-dd][e-ee][q-qq])continue;
            feasible[n][d][e][q]=true;
            ranks[n][d][e][q]=max(ranks[n][d][e][q],n==1?rankOf[group.front()]:ranks[n-1][d-dd][e-ee][q-qq]);
            c.insert(c.end(),group.begin(),group.end());
        }
        sort(c.begin(),c.end());
    }
    vector<int> kept=candidates[8][U][E][Q];
    for(int i:kept) {
        const auto& b=blocks[i];
        if(!orient || rankOf[i]<=ranks[7][U-b.d][E-b.e][Q-b.q])roots.push_back(i);
    }
    cout<<"root census "<<kept.size()<<" "<<roots.size()<<"\n";
    if(census){
        for(size_t p=0;p<roots.size();++p) {
            const auto& a=blocks[roots[p]];
            cout<<"root "<<p<<" "<<roots[p]<<" "<<a.d<<" "<<a.e<<" "<<a.q<<" "<<rankOf[roots[p]]<<" "<<a.spelling<<"\n";
        }
        return;
    }
    for(const auto* list:{&candidates[1][2][3][1],&candidates[2][0][0][0]})
        kept.insert(kept.end(),list->begin(),list->end());
    sort(kept.begin(),kept.end()); kept.erase(unique(kept.begin(),kept.end()),kept.end());
    require(kept.size()<=8000,"mask storage cap exceeded");
    ordinal.assign(blocks.size(),-1);
    for(int i=0;i<int(kept.size());++i)ordinal[kept[i]]=i;
    cout<<"mask spellings "<<kept.size()<<"\n";
    for(auto& v:variants)v.reserve(kept.size());
    for(int s=0;s<N;++s)for(int index:kept){
        const auto& b=blocks[index];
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
        variants[s].push_back({m,t});
    }
}

void dfs(int state,const Mask& mask,int n,int d,int e,int q,array<int,6> left) {
    ++visits[n];
    if(n==0){
        require(d==0&&e==0&&left[3]+left[4]+left[5]==0,"incomplete terminal resources");
        ++survivors;
        cout<<"path";
        for(auto a:trace)cout<<" "<<a[0]<<":"<<a[1]<<":"<<blocks[a[2]].spelling;
        cout<<" classes="<<sizeOf(mask)<<endl;
        return;
    }
    if(n && ranks[n][d][e][q]<minRank)return;
    for(int j=3;j<=5;++j){
        if(left[j]==0)continue;
        --left[j];
        for(int t:edges[j][state]) {
            if(contains(mask,cls[t]))continue;
            for(int i:candidates[n][d][e][q]){
                if(n==1 && rankOf[i]<minRank)continue;
                require(ordinal[i]>=0,"used a spell absent from the full resource tuple list");
                const Variant& v=variants[t][ordinal[i]];
                if(!disjoint(mask,v.classes))continue;
                trace.push_back({j,t,i});
                const Block& b=blocks[i];
                dfs(v.end,mergeMasks(mask,v.classes),n-1,d-b.d,e-b.e,q-b.q,left);
                trace.pop_back();
            }
        }
        ++left[j];
    }
}
void run(int D,int E,int Q,int n,int t3,int t4,int t5) {
    survivors=0;fill(begin(visits),end(visits),0);
    array<int,6> left{0,0,0,t3,t4,t5};
    require(t3+t4+t5==n-1,"join count");
    const bool target=(D==U&&E==::E&&Q==::Q&&n==8);
    const auto& starts=target?roots:candidates[n][D][E][Q];
    int l=target?lo:0, h=target&&hi>=0?hi:int(starts.size());
    require(0<=l&&l<=h&&h<=int(starts.size()),"bad root range");
    for(int p=l;p<h;++p){
        const int i=starts[p];
        require(ordinal[i]>=0,"unmapped root spelling");
        const Variant& v=variants[0][ordinal[i]];const Block& b=blocks[i];
        minRank=target&&orient?rankOf[i]:0;
        trace.push_back({0,0,i});
        if(target)cerr<<"root-start "<<p<<" "<<i<<"\n";
        dfs(v.end,v.classes,n-1,D-b.d,E-b.e,Q-b.q,left);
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
    require(argc==4||argc==6,"usage: endpoint bank U {control|two-t4|one-t5}");
    U=stoi(argv[2]);E=U-40;Q=48-U;
    require(U>=42&&U<=48,"bounded verifier covers caps two through six only");
    string mode=argv[3];
    if(mode.ends_with("-bad")){intermediate_bad=true;mode.resize(mode.size()-4);}
    census=(mode=="census");
    orient=getenv("NO_ORIENT")==nullptr;
    if(argc==6){lo=stoi(argv[4]);hi=stoi(argv[5]);}
    transitions();bank(argv[1]);
    if(census)return 0;
    if(mode=="marked-control") run(2,3,1,1,0,0,0);
    else if(mode=="control") for(int j=3;j<=5;++j)run(0,0,0,2,j==3,j==4,j==5);
    else if(mode=="two-t4")run(U,E,Q,8,5,2,0);
    else if(mode=="one-t5")run(U,E,Q,8,6,0,1);
    else require(false,"bad mode");
}
