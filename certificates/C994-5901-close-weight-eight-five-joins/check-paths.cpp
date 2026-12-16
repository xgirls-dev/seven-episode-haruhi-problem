#include "u24-geometry.hpp"
using namespace u24;

namespace {
constexpr int MaxU=55,MaxE=10,MaxQ=7,MaxBn=6;
int U,E,Bn,Q;
struct Block {int d,e,q; string word;};
struct Shape {Mask mask; State end;};
struct Variant {Mask mask; int end;};
vector<Block> bank,kept;
vector<Variant> variant[N];
vector<int> bridge[7][N];
int ids[117649];
vector<int> options[MaxBn+1][MaxU+1][MaxE+1][MaxQ+1];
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
    }
}

void load(const char* filename){
    ifstream f(filename);
    require(bool(f),"cannot open bank");
    int d,e,q,r,c;
    string w;
    int total=0;
    while(f>>d>>e>>q>>r>>c>>w){
        ++total;if(r)continue;
        if(d<=U&&e<=E&&q<=Q)bank.push_back({d,e,q,w});
    }
    require(f.eof()&&total==1180617,"bank census");
    set<array<int,3>> profiles;
    for(auto b:bank)profiles.insert({b.d,b.e,b.q});
    for(q=0;q<=Q;++q)reachable[0][0][0][q]=true;
    for(int n=1;n<=Bn;++n)for(d=0;d<=U;++d)for(e=0;e<=E;++e)for(q=0;q<=Q;++q)
        for(auto [a,b,c]:profiles)if(a<=d&&b<=e&&c<=q&&reachable[n-1][d-a][e-b][q-c]){
            reachable[n][d][e][q]=true;
            break;
        }
    for(auto b:bank)if(reachable[Bn-1][U-b.d][E-b.e][Q-b.q])kept.push_back(b);
    cout<<"bank "<<kept.size()<<endl;
    for(int n=1;n<=Bn-1;++n)for(d=0;d<=U;++d)for(e=0;e<=E;++e)for(q=0;q<=Q;++q)
        for(int k=0;k<int(kept.size());++k){
            auto& b=kept[k];
            if(b.d<=d&&b.e<=e&&b.q<=q&&reachable[n-1][d-b.d][e-b.e][q-b.q])
                options[n][d][e][q].push_back(k);
        }
}

void masks(){
    for(int s=0;s<N;++s)for(const auto& b:kept){
        int p=s;
        Mask m{};add(m,cls[p]);
        auto place=[&](){require(!contains(m,cls[p]),"literal repeat");add(m,cls[p]);};
        for(char c:b.word){
            if(c=='A'){p=A[Right][p];place();}
            else if(c=='B'){p=bmove[p];place();}
            else if(c=='q'){p=qmove[p];require(contains(m,cls[p]),"q merge");}
            else for(int i=0;i<c-'0';++i){p=O[Right][p];place();}
        }
        require(sizeOf(m)==30+11*b.d-6*b.e+5*b.q,"mask size");
        variant[s].push_back({m,p});
    }
}

void dfs(int state,const Mask& mask,int n,int d,int e,int q,array<int,7> left){
    ++visits[Bn-1-n];
    if(!n){
        require(d==0&&e==0&&sizeOf(mask)==30*Bn+11*U-6*E+5*(Q-q),"terminal resources");
        return;
    }
    const auto& opts=options[n][d][e][q];
    if(opts.empty())return;
    for(int j=3;j<=6;++j)if(left[j]){
        --left[j];
        for(int t:bridge[j][state])for(int k:opts){
            const auto& v=variant[t][k];
            if(!disjoint(mask,v.mask))continue;
            Mask next{};
            for(int w=0;w<12;++w)next[w]=mask[w]|v.mask[w];
            const auto& b=kept[k];
            dfs(v.end,next,n-1,d-b.d,e-b.e,q-b.q,left);
        }
        ++left[j];
    }
}

void run(array<int,7> left){
    fill(begin(visits),end(visits),0);
    for(int k=0;k<int(kept.size());++k){
        const auto& v=variant[0][k];
        const auto& b=kept[k];
        dfs(v.end,v.mask,Bn-1,U-b.d,E-b.e,Q-b.q,left);
    }
    for(int j=3;j<=6;++j)cout<<left[j]<<" ";
    for(int i=0;i<Bn;++i)cout<<visits[i]<<" ";
    cout<<endl;
    require(visits[Bn-1]==0,"complete path found");
}
}
int main(int argc,char** argv){
    require(argc==4,"usage: check bank.tsv weight deficit");
    const string w=argv[2];
    U=stoi(argv[3]);E=U-45;
    if(w=="7"){require(U>=53&&U<=55,"weight-seven deficit");Bn=5;Q=60-U;}
    else if(w=="8"){require(U>=53&&U<=54,"weight-eight deficit");Bn=6;Q=54-U;}
    else require(false,"weight");
    init();load(argv[1]);masks();
    if(w=="7"){
        run({0,0,0,3,0,0,1});
        run({0,0,0,2,1,1,0});
        run({0,0,0,1,3,0,0});
    }else{
        run({0,0,0,4,0,0,1});
        run({0,0,0,3,1,1,0});
        run({0,0,0,2,3,0,0});
    }
}
