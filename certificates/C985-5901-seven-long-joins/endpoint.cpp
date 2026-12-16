#include "u24-geometry.hpp"
using namespace u24;
struct Block { int d,e,q; string spelling; };
struct Variant { Mask classes; int end; };
vector<Block> blocks;
vector<Variant> variants[N];
int qmove[N], bmove[N];
int U,E,Q;
vector<int> ordinal;
vector<int> edges[6][N];
vector<int> candidates[9][49][9][7];
bool feasible[9][49][9][7];
uint64_t visits[10], survivors=0;
int ids[117649];
vector<array<int,3>> trace;
// Deliberate superset: no restriction on the intermediate windows.
bool fit(int j,const int* a) { return good(a+j); }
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
    for(int q=0;q<=Q;++q)feasible[0][0][0][q]=true;
    for(int n=1;n<=8;++n)for(int d=0;d<=U;++d)for(int e=0;e<=E;++e)for(int q=0;q<=Q;++q)
        for(int i=0;i<int(blocks.size());++i) {
            const Block& b=blocks[i];
            if(b.d<=d&&b.e<=e&&b.q<=q&&feasible[n-1][d-b.d][e-b.e][q-b.q]){
                feasible[n][d][e][q]=true;
                candidates[n][d][e][q].push_back(i);
            }
        }
    vector<int> kept=candidates[8][U][E][Q];
    for(const auto* list:{&candidates[1][2][3][1],&candidates[2][0][0][0]})
        kept.insert(kept.end(),list->begin(),list->end());
    sort(kept.begin(),kept.end()); kept.erase(unique(kept.begin(),kept.end()),kept.end());
    require(kept.size()<=8000,"mask storage cap exceeded");
    ordinal.assign(blocks.size(),-1);
    for(int i=0;i<int(kept.size());++i)ordinal[kept[i]]=i;
    cout<<"mask spellings "<<kept.size()<<"\n";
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
    for(int j=3;j<=5;++j){
        if(left[j]==0)continue;
        --left[j];
        for(int t:edges[j][state]) {
            if(contains(mask,cls[t]))continue;
            for(int i:candidates[n][d][e][q]){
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
    for(int i:candidates[n][D][E][Q]){
        require(ordinal[i]>=0,"unmapped root spelling");
        const Variant& v=variants[0][ordinal[i]];const Block& b=blocks[i];
        trace.push_back({0,0,i});
        dfs(v.end,v.classes,n-1,D-b.d,E-b.e,Q-b.q,left);
        trace.pop_back();
    }
    cout<<"run "<<D<<" "<<E<<" "<<Q<<" "<<n<<" "<<t3<<" "<<t4<<" "<<t5<<" visits";
    for(int k=n-1;k>=0;--k)cout<<" "<<visits[k];
    cout<<" survivors "<<survivors<<endl;
}
int main(int argc,char** argv){
    require(argc==4,"usage: endpoint bank U {control|two-t4|one-t5}");
    U=stoi(argv[2]);E=U-40;Q=48-U;
    require(U>=42&&U<=46,"bounded verifier covers caps two through six only");
    transitions();bank(argv[1]);
    string mode=argv[3];
    if(mode=="marked-control") run(2,3,1,1,0,0,0);
    else if(mode=="control") for(int j=3;j<=5;++j)run(0,0,0,2,j==3,j==4,j==5);
    else if(mode=="two-t4")run(U,E,Q,8,5,2,0);
    else if(mode=="one-t5")run(U,E,Q,8,6,0,1);
    else require(false,"bad mode");
}
