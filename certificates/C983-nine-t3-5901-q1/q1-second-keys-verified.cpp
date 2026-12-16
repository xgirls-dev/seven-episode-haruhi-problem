#include <climits>
#include "u24-geometry.hpp"
using namespace u24;
struct Block {int d,e,q,rank=-1; vector<int> moves; Mask normal{};};
vector<Block> bs;
int D,E,Q,Bn,J[4][N],firstBridge=-1,rootMod=1,rootResidue=0,rootExclude=-1,thirdMod=1,thirdResidue=0,thirdExclude=-1;
bool ok[11][43][13][7];
int lastRank[11][43][13][7];
bool orient=false;
uint64_t visits[11]{}, survivors=0;
vector<int> path;
map<array<int,4>,vector<int>> cache;
map<array<int,3>,vector<int>> byProfile;
uint64_t raw=0, pruned=0;
int secondLo=0, secondHi=INT_MAX;
bool secondLog=false, thirdLog=false;
int secondBridge=-1, thirdLo=0, thirdHi=INT_MAX;
void printSecond(const char* label,int i) {
    cerr<<label<<" "<<i<<" raw "<<raw<<" survivors "<<survivors<<" visits";
    for(int u=0;u<Bn;++u) cerr<<" "<<visits[u];
    cerr<<endl;
}
bool pruneRings=false;
vector<Mask> ringMasks;
bool enoughRingSpace(const Mask& used,int n) {
    Mask available{};
    int eligible=0;
    for(const auto& r:ringMasks) {
        int hits=0;
        for(int w=0;w<12 && hits<2;++w) hits+=popcount(r[w]&used[w]);
        if(hits>1) continue;
        ++eligible;
        for(int w=0;w<12;++w) available[w]|=r[w]&~used[w];
        if(eligible>=n && sizeOf(available)>=5*n) return true;
    }
    return false;
}
int chase(int s,const Block& b,Mask& m) {
    if(contains(m,cls[s])) return -1;
    add(m,cls[s]);
    for(int v:b.moves) {
        s=J[v][s];
        if(v!=3) { if(contains(m,cls[s]))return -1; add(m,cls[s]); }
    }
    return s;
}
bool ringCover(const Mask& used,int n) {
    if(!n) return sizeOf(used)==C;
    // In the tree rooted at the path, take the next ring incident to the
    // previously covered classes. It adds exactly five new class vertices.
    for(int hole=0;hole<C;++hole) if(!contains(used,hole)){
        for(const auto& ring:through[hole]){
            int first=C,hits=0;
            Mask next=used;
            for(int c:ring) {
                if(contains(used,c)) ++hits;
                else first=min(first,c);
                add(next,c);
            }
            if(hits==1 && hole==first && ringCover(next,n-1)) return true;
        }
    }
    return false;
}
void checkRingFixtures() {
    const int fixtures[3][10]={{1,3,4,5,18,19,96,97,600,601},{0,1,3,4,6,18,48,96,360,600},{1,7,20,50,92,100,280,512,640,719}};
    for(int i=0;i<3;++i){
        Mask used{};
        for(int c=0;c<C;++c)if(find(begin(fixtures[i]),end(fixtures[i]),c)==end(fixtures[i])) add(used,c);
        require(ringCover(used,2)==(i!=2),"ring fixture mismatch");
    }
    const int f3[2][15]={{0,2,3,4,6,7,10,18,20,48,96,98,360,600,602},{1,7,20,50,92,100,280,512,640,678,690,700,710,716,719}};
    for(int i=0;i<2;++i){
        Mask used{};
        for(int c=0;c<C;++c) if(find(begin(f3[i]),end(f3[i]),c)==end(f3[i])) add(used,c);
        require(ringCover(used,3)==(i==0),"three-ring fixture mismatch");
    }
    cerr<<"ring controls: two-ring 2+,1-; three-ring 1+,1-\n";
}
void go(int state,const Mask& used,int k,int d,int e,int q) {
    ++visits[k];
    if(orient && k && lastRank[k][d][e][q]<bs[path.front()].rank) return;
    if(orient && !k && bs[path.back()].rank<bs[path.front()].rank) return;
    if(pruneRings && k==1 && !enoughRingSpace(used,5)) {++pruned;return;}
    if(!k) {
        require(d==0&&e==0&&q==0,"resource terminal");
        require(sizeOf(used)==30*Bn+11*D-6*E+5*Q,"class count");
        ++raw;
        require(sizeOf(used)==695,"q1 complement");
        if(!ringCover(used,5)) return;
        ++survivors;cout<<"TRACE";
        for(int u:path) cout<<' '<<u;
        cout<<endl; return;
    }
    auto [it,fresh]=cache.try_emplace({k,d,e,q});
    if(fresh) {
        for(const auto& [profile, ids]:byProfile) {
            const auto [a,b,c]=profile;
            if(a<=d&&b<=e&&c<=q&&ok[k-1][d-a][e-b][q-c])
                it->second.insert(it->second.end(),ids.begin(),ids.end());
        }
        sort(it->second.begin(),it->second.end());
    }
    if(it->second.size()>=128) {
        for(int bn=0;bn<8;++bn) {
            if(k==Bn-1 && firstBridge>=0 && bn!=firstBridge) continue;
            if(k==Bn-2 && secondBridge>=0 && bn!=secondBridge) continue;
            const int next=bridge[Right][state][bn];
            Mask rel{};
            for(int w=0;w<12;++w){
                uint64_t word=used[w];
                while(word){
                    int c=64*w+countr_zero(word); word &= word-1;
                    add(rel,normalize[next][c]);
                }
            }
            for(int i:it->second){
                if(k==Bn-1 && (i<secondLo || i>=secondHi || i%rootMod!=rootResidue || i==rootExclude)) continue;
        if(k==Bn-2 && (i<thirdLo || i>=thirdHi || i%thirdMod!=thirdResidue || i==thirdExclude)) continue;
                const auto& b=bs[i];
                if(!disjoint(rel,b.normal)) continue;
                Mask carry=used;
                int end=chase(next,b,carry);
                require(end>=0,"normalized collision test mismatch");
                if(secondLog && k==Bn-1) printSecond("second-start",i);
                if(thirdLog && k==Bn-2) printSecond("third-start",i);
                path.push_back(i);go(end,carry,k-1,d-b.d,e-b.e,q-b.q);path.pop_back();
                if(secondLog && k==Bn-1) printSecond("second-done",i);
                if(thirdLog && k==Bn-2) printSecond("third-done",i);
            }
        }
        return;
    }
    for(int i:it->second) {
        if(k==Bn-1 && (i<secondLo || i>=secondHi || i%rootMod!=rootResidue || i==rootExclude)) continue;
        if(k==Bn-2 && (i<thirdLo || i>=thirdHi || i%thirdMod!=thirdResidue || i==thirdExclude)) continue;
        const auto& b=bs[i];
        for(int bn=0;bn<8;++bn) {
            if(k==Bn-1 && firstBridge>=0 && bn!=firstBridge) continue;
            if(k==Bn-2 && secondBridge>=0 && bn!=secondBridge) continue;
            const int next=bridge[Right][state][bn];
            Mask carry=used;
            const int end=chase(next,b,carry);
            if(end<0)continue;
            if(secondLog && k==Bn-1) printSecond("second-start",i);
                if(thirdLog && k==Bn-2) printSecond("third-start",i);
                path.push_back(i);go(end,carry,k-1,d-b.d,e-b.e,q-b.q);path.pop_back();
                if(secondLog && k==Bn-1) printSecond("second-done",i);
                if(thirdLog && k==Bn-2) printSecond("third-done",i);
        }
    }
}
int main(int argc,char**argv) {
    require(argc==8,"bank D E Q Bn lo hi");
    D=stoi(argv[2]);E=stoi(argv[3]);Q=stoi(argv[4]);Bn=stoi(argv[5]);int lo=stoi(argv[6]),hi=stoi(argv[7]);
    if(const char* v=getenv("FIRST_BRIDGE")) {
        firstBridge=stoi(v);
        require(firstBridge>=0 && firstBridge<8 && hi==lo+1 && Bn>1,"split first bridge");
    }
    if(const char* v=getenv("THIRD_EXCLUDE")) thirdExclude=stoi(v);
    if(const char* v=getenv("THIRD_MOD")) {
        thirdMod=stoi(v);
        const char* r=getenv("THIRD_RESIDUE");
        require(r&&firstBridge>=0&&Bn>2,"third split scope");
        thirdResidue=stoi(r);
        require(thirdMod>=1&&thirdResidue>=0&&thirdResidue<thirdMod,"third residue range");
    }
    if(const char* v=getenv("ROOT_EXCLUDE")) rootExclude=stoi(v);
    if(const char* v=getenv("ROOT_MOD")) {
        rootMod=stoi(v);
        const char* r=getenv("ROOT_RESIDUE");
        require(r!=nullptr && firstBridge>=0,"root residue requires bridge");
        rootResidue=stoi(r);
        require(rootMod>=1 && rootResidue>=0 && rootResidue<rootMod,"root residue range");
    }
    if(const char* l=getenv("SECOND_LO")) {
        const char* h=getenv("SECOND_HI");
        require(h && firstBridge>=0,"second-index interval requires one bridge");
        secondLo=stoi(l); secondHi=stoi(h);
        require(0<=secondLo&&secondLo<=secondHi&&secondHi<=2496167,"second-index interval range");
    } else require(!getenv("SECOND_HI"),"second interval needs both endpoints");
    if(const char* b=getenv("SECOND_BRIDGE")) {
        secondBridge=stoi(b);
        require(firstBridge>=0 && secondHi==secondLo+1 && secondBridge>=0 && secondBridge<8,"second bridge scope");
    }
    if(const char* l=getenv("THIRD_LO")) {
        const char* h=getenv("THIRD_HI");
        require(h && secondBridge>=0,"third-index interval requires two fixed bridges");
        thirdLo=stoi(l); thirdHi=stoi(h);
        require(0<=thirdLo&&thirdLo<=thirdHi&&thirdHi<=2496167,"third interval range");
    } else require(!getenv("THIRD_HI"),"third interval needs both endpoints");
    thirdLog=getenv("THIRD_LOG")!=nullptr;
    require(!thirdLog||secondBridge>=0,"third logging needs fixed second bridge");
    secondLog=getenv("SECOND_LOG")!=nullptr;
    require(!secondLog||firstBridge>=0,"second logging requires one bridge");
    require(D>=0&&D<=42&&E>=0&&E<=12&&Q>=0&&Q<=6&&Bn>=1&&Bn<=10,"resource range");
    geometry();
    checkRingFixtures();
    orient=getenv("ORIENT_RANK")!=nullptr;
    require(D==42&&E==12&&Q==1&&Bn==10,"q1 rank scope");
    pruneRings=getenv("PRUNE_RINGS")!=nullptr;
    set<Ring> rings;
    for(const auto& v:through) rings.insert(v.begin(),v.end());
    for(const auto& r:rings) {
        Mask m{};
        for(int c:r) add(m,c);
        ringMasks.push_back(m);
    }
    Mask grow{};add(grow,0);
    for(int i=0;i<5;++i) {
        bool added=false;
        for(const auto& r:ringMasks) {
            Mask next=mergeMasks(grow,r);
            if(sizeOf(next)==sizeOf(grow)+5) {grow=next;added=true;break;}
        }
        require(added,"five-ring fixture construction");
    }
    Mask fixture{};add(fixture,0);
    for(int c=1;c<C;++c) if(!contains(grow,c)) add(fixture,c);
    require(ringCover(fixture,5) && enoughRingSpace(fixture,5),"four-ring positive fixture");
    map<State,int> index;
    for(int i=0;i<N;++i)index[states[i]]=i;
    for(int i=0;i<N;++i) { auto s=states[i];
      J[0][i]=O[Right][i];J[1][i]=A[Right][i];
      J[2][i]=index.at({s[2],s[3],s[4],s[5],s[1],s[6],s[0]});
      J[3][i]=index.at({s[1],s[2],s[3],s[4],s[5],s[6],s[0]});
      require(cls[J[3][i]]==cls[i],"q seam");
    }
    auto rev=[&](int i) {auto s=states[i];reverse(s.begin(),s.begin()+6);return index.at(s);};
    for(int i=0;i<N;++i) {
        for(int j=0;j<4;++j) require(J[j][rev(J[j][i])]==rev(i),"reverse O/A/B/q");
        for(int out:bridge[Right][i]) {
            auto edges=bridge[Right][rev(out)];
            require(find(edges.begin(),edges.end(),rev(i))!=edges.end(),"reverse T3");
        }
    }
    for(int i=0;i<N;++i) {
        require(cls[rev(i)]==cls[rev(cls[i])],"class reflection");
    }
    set<array<int,3>> profiles;
    map<array<int,3>,int> counts;

    ifstream f(argv[1]);int d,e,q;string s;
    while(f>>d>>e>>q>>s){
        Block b{d,e,q,-1,{}};
        ++counts[{d,e,q}];
        int seams=0;
        for(size_t i=0;i<s.size();++i) if(i%2) {
            require(s[i]=='A'||s[i]=='B'||s[i]=='q',"step letter");
            b.moves.push_back(s[i]=='A'?1:s[i]=='B'?2:3); seams+=s[i]=='q';
        } else {
            require(s[i]>='0'&&s[i]<='5',"strand length");
            for(int j=0;j<s[i]-'0';++j)b.moves.push_back(0);
        }
        Mask m{};
        require(seams==q&&chase(0,b,m)>=0&&sizeOf(m)==30+11*d-6*e+5*q,"normalized block");
        b.normal=m;
        byProfile[{d,e,q}].push_back(int(bs.size()));
        bs.push_back(b);profiles.insert({d,e,q});
    }
    require(f.eof()&&0<=lo&&lo<=hi&&hi<=int(bs.size()),"bank/range");
    ok[0][0][0][0]=true;
    for(int k=1;k<=Bn;++k)for(int d=0;d<=D;++d)for(int e=0;e<=E;++e)for(int q=0;q<=Q;++q)
        for(auto [a,b,c]:profiles) if(a<=d&&b<=e&&c<=q&&ok[k-1][d-a][e-b][q-c]) {ok[k][d][e][q]=true;break;}
    vector<pair<int,array<int,3>>> order;
    for(const auto& [p,n]:counts) order.emplace_back(n,p);
    sort(order.begin(),order.end());
    map<array<int,3>,int> rank;
    for(int i=0;i<int(order.size());++i) rank[order[i].second]=i;
    for(auto& b:bs) b.rank=rank.at({b.d,b.e,b.q});
    for(auto& k:lastRank) for(auto& d:k) for(auto& e:d) fill(begin(e),end(e),-1);
    for(const auto& [p,r]:rank) lastRank[1][p[0]][p[1]][p[2]]=r;
    for(int k=2;k<=Bn;++k)for(int d=0;d<=D;++d)for(int e=0;e<=E;++e)for(int q=0;q<=Q;++q)
        if(ok[k][d][e][q]) for(auto [a,b,c]:profiles)
            if(a<=d&&b<=e&&c<=q)
                lastRank[k][d][e][q]=max(lastRank[k][d][e][q],lastRank[k-1][d-a][e-b][q-c]);
    size_t roots=0; set<int> usable;
    for(const auto& b:bs) if(lastRank[Bn-1][D-b.d][E-b.e][Q-b.q]>=b.rank){++roots;usable.insert(b.rank);}
    require(bs.size()==2496167 && profiles.size()==341 && roots==7303 && usable.size()==164,"one-seam census");
    cerr<<"eligible "<<roots<<" profiles "<<usable.size()<<endl;
    if (getenv("PAIR_KEYS")) {
        const int roots[] = {2139942,2337122};
        const int seconds[] = {1019050,1176303,2139942,2337122};
        using Key=tuple<int,int,int,int,Mask>;
        map<Key,vector<array<int,3>>> groups;
        int good=0;
        for(int i:roots) for(int j:seconds) {
            const auto& a=bs[i];const auto& b=bs[j];
            const int d=D-a.d-b.d,e=E-a.e-b.e,q=Q-a.q-b.q;
            if(d<0||e<0||q<0||lastRank[Bn-2][d][e][q]<a.rank) continue;
            Mask ma{};const int s0=chase(0,a,ma);require(s0>=0,"root");
            for(int k=0;k<8;++k) {
                Mask m=ma;const int end=chase(bridge[Right][s0][k],b,m);
                if(end<0) continue;
                for(int k2=0;k2<8;++k2) {
                    const int next=bridge[Right][end][k2];
                    Mask normalized{};
                    for(int c=0;c<C;++c)if(contains(m,c))add(normalized,normalize[next][c]);
                    require(sizeOf(normalized)==sizeOf(m),"normalization cardinality");
                    groups[{a.rank,d,e,q,normalized}].push_back({i,j,k*8+k2});++good;
                }
            }
        }
        cout<<"valid "<<good<<" keys "<<groups.size()<<endl;
        for(const auto& [_,g]:groups) if(g.size()>1){
            auto endAt=[&](const array<int,3>& item) {
                Mask used{};
                int end=chase(0,bs[item[0]],used);
                require(end>=0,"invalid root");
                end=chase(bridge[Right][end][item[2]/8],bs[item[1]],used);
                require(end>=0,"invalid second");
                return pair{bridge[Right][end][item[2]%8],used};
            };
            const auto [from, usedFrom]=endAt(g.front());
            for (size_t j=1;j<g.size();++j) {
                const auto [to,usedTo]=endAt(g[j]);
                State perm{};
                for(int k=0;k<7;++k) perm[states[from][k]]=states[to][k];
                array<int,N> m{};
                set<int> distinct;
                for(int i=0;i<N;++i) {
                    auto t=states[i];for(int& v:t)v=perm[v];
                    m[i]=index.at(t);distinct.insert(m[i]);
                }
                require(m[from]==to && distinct.size()==N,"state bijection");
                Mask image{};
                for(int c=0;c<C;++c)if(contains(usedFrom,c))add(image,cls[m[c]]);
                require(image==usedTo,"direct used-mask image");
                for(int i=0;i<N;++i) {
                    require(cls[m[i]]==cls[m[cls[i]]],"class equivariance");
                    for(int k=0;k<4;++k)require(m[J[k][i]]==J[k][m[i]],"move equivariance");
                    auto a=bridge[Right][i], b=bridge[Right][m[i]];
                    for(int& v:a)v=m[v];
                    sort(a.begin(),a.end());sort(b.begin(),b.end());
                    require(a==b,"bridge equivariance");
                }
                for(int c=0;c<C;++c)for(auto r:through[c]){
                    for(int& v:r)v=cls[m[v]];
                    sort(r.begin(),r.end());
                    const auto& dest=through[cls[m[c]]];
                    require(find(dest.begin(),dest.end(),r)!=dest.end(),"ring equivariance");
                }
            }
            for(auto [i,j,k]:g) cout<<i<<':'<<j<<':'<<k/8<<':'<<k%8<<' ';
            cout<<'\n';
        }
        return 0;
    }
    for(int i=lo;i<hi;++i) {
        const auto& b=bs[i];
        if(b.d>D||b.e>E||b.q>Q||!ok[Bn-1][D-b.d][E-b.e][Q-b.q])continue;
        if(orient&&lastRank[Bn-1][D-b.d][E-b.e][Q-b.q]<b.rank) continue;
        cerr<<"start "<<i<<'\n';
        Mask start{};const int end=chase(0,b,start);
        path.push_back(i);go(end,start,Bn-1,D-b.d,E-b.e,Q-b.q);path.pop_back();
        {
            cerr<<"prefix "<<i+1<<" raw "<<raw<<" survivor "<<survivors<<" visits";
            for(int k=0;k<Bn;++k) cerr<<" "<<visits[k];
            cerr<<'\n';
        }
    }
    cerr<<"root residue "<<rootResidue<<"/"<<rootMod<<'\n';
    cerr<<"first bridge "<<firstBridge<<'\n';
    cerr<<"ring-space pruned "<<pruned<<'\n';
    cerr<<"raw "<<raw<<'\n';
    cerr<<"complete "<<lo<<" "<<hi<<" survivors "<<survivors<<" visits";
    for(int k=0;k<Bn;++k)cerr<<" "<<visits[k];
    cerr<<endl;
}
