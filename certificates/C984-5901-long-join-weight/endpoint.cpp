#include "u24-geometry.hpp"
using namespace u24;
struct Block { int d,e; string spelling; };
struct Variant { Mask classes; int end; };
vector<Block> blocks;
vector<Variant> variants[N];
vector<int> edges[6][N];
vector<int> candidates[10][43][3];
uint64_t tuples[10][43][3], visits[10], survivors=0;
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
    vector<pair<int,int>> histogram;
    while(in>>d>>e>>q>>r>>close>>str){
        require(e>=0&&e<=2&&q==0&&r==0,"bank filter");
        require(str.find_first_not_of("012345A")==string::npos,"unexpected block instruction");
        blocks.push_back({d,e,str});histogram.push_back({d,e});
    }
    require(in.eof()&&blocks.size()==65,"block count");
    set<string> spellings;
    for (const auto& b : blocks) require(spellings.insert(b.spelling).second,"duplicate block");
    sort(histogram.begin(),histogram.end());
    for(int d=0;d<=14;++d)for(int e=0;e<=2;++e) {
        auto n=count(histogram.begin(),histogram.end(),pair{d,e});
        if(n)cout<<"profile "<<d<<" "<<e<<" "<<n<<"\n";
    }
    for(int s=0;s<N;++s)for(const auto& b:blocks){
        int t=s;Mask m{};add(m,cls[t]);int d=0,k=0;
        for(int i=0;i<int(b.spelling.size());++i){
            char c=b.spelling[i];
            require((i%2)==(c=='A'),"bad spelling form");
            if(c=='A'){
                t=A[Right][t];require(!contains(m,cls[t]),"A repeat");add(m,cls[t]);
            } else {
                ++k;d+=5-(c-'0');
                for(int z=0;z<c-'0';++z){
                    t=O[Right][t];require(!contains(m,cls[t]),"O repeat");add(m,cls[t]);
                }
            }
        }
        require(d==b.d&&5+2*d-k==b.e,"bad block resources");
        require(sizeOf(m)==30+11*d-6*b.e,"bad block class count");
        variants[s].push_back({m,t});
    }
    tuples[0][0][0]=1;
    for(int n=1;n<=9;++n)for(int d=0;d<=42;++d)for(int e=0;e<=2;++e)
        for(int i=0;i<int(blocks.size());++i) {
            const Block& b=blocks[i];
            if(b.d<=d&&b.e<=e&&tuples[n-1][d-b.d][e-b.e]>0){
                tuples[n][d][e]+=tuples[n-1][d-b.d][e-b.e];
                candidates[n][d][e].push_back(i);
            }
        }
    require(tuples[9][42][2]==32175,"profile tuple census");
    cout<<"tuples "<<tuples[9][42][2]<<" roots "<<candidates[9][42][2].size()<<"\n";
}
void dfs(int state,const Mask& mask,int n,int d,int e,array<int,6> left) {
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
            for(int i:candidates[n][d][e]){
                const Variant& v=variants[t][i];
                if(!disjoint(mask,v.classes))continue;
                trace.push_back({j,t,i});
                const Block& b=blocks[i];
                dfs(v.end,mergeMasks(mask,v.classes),n-1,d-b.d,e-b.e,left);
                trace.pop_back();
            }
        }
        ++left[j];
    }
}
void run(int D,int E,int n,int t3,int t4,int t5) {
    survivors=0;fill(begin(visits),end(visits),0);
    array<int,6> left{0,0,0,t3,t4,t5};
    require(t3+t4+t5==n-1,"join count");
    for(int i:candidates[n][D][E]){
        const Variant& v=variants[0][i];const Block& b=blocks[i];
        trace.push_back({0,0,i});
        dfs(v.end,v.classes,n-1,D-b.d,E-b.e,left);
        trace.pop_back();
    }
    cout<<"run "<<D<<" "<<E<<" "<<n<<" "<<t3<<" "<<t4<<" "<<t5<<" visits";
    for(int k=n-1;k>=0;--k)cout<<" "<<visits[k];
    cout<<" survivors "<<survivors<<endl;
}
int main(int argc,char** argv){
    require(argc==3,"usage: exact bank {control|two-t4|one-t5|w9-two-t4|w9-one-t5}");
    transitions();bank(argv[1]);
    string mode=argv[2];
    if(mode=="control") {
        for(int j=3;j<=5;++j)run(0,0,2,j==3,j==4,j==5);
    }else if(mode=="two-t4")run(42,2,9,6,2,0);
    else if(mode=="one-t5")run(42,2,9,7,0,1);
    else if(mode=="w9-two-t4")run(42,2,8,5,2,0);
    else if(mode=="w9-one-t5")run(42,2,8,6,0,1);
    else require(false,"bad mode");
}
