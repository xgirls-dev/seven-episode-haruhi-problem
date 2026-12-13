#include <unistd.h>
#include <sys/wait.h>
#include <filesystem>
// Low-excess open paths, including B and q, with a tree of exterior
// ordinary rings and rotors. Enumerate all orientations. A strictly
// positive total score selects a unique starting block for each trace.
#include "u24-geometry.hpp"
using namespace u24;

namespace {
constexpr int MaxE = 11;
bool onlyT3=false, useScalar=false;
constexpr int Inf=1000000;
int minResource[42][12];
void scalarCatalogue(const string& file);
int R, firstE, lastE, target, capacity, price;
int jump[2][4][N];
array<int,44> four[2][N];
vector<Mask> rotors;

void transitions() {
    geometry();
    map<State,int> index;
    for (int i = 0; i < N; ++i) index[states[i]] = i;
    set<Mask> cycles;
    array<int,N> incoming{};
    for (int i = 0; i < N; ++i) {
        auto s = states[i];
        jump[Right][0][i] = O[Right][i];
        jump[Right][1][i] = A[Right][i];
        jump[Right][2][i] = index.at({s[2],s[3],s[4],s[5],s[1],s[6],s[0]});
        jump[Right][3][i] = index.at({s[1],s[2],s[3],s[4],s[5],s[6],s[0]});
        for (int a = 0; a < 4; ++a) jump[Left][a][jump[Right][a][i]] = i;
        Mask m{};
        int t = i;
        for (int j = 0; j < 5; ++j) {
            add(m,cls[t]);
            for (int k = 0; k < 5; ++k) {
                t = O[Right][t];
                add(m,cls[t]);
            }
            t = A[Right][t];
        }
        require(t == i && sizeOf(m) == 30, "rotor size");
        cycles.insert(m);
        // A T4 target begins with the last two known letters.
        array<int,5> p{0,1,2,3,6};
        int n = 0;
        do {
            int a[] = {s[0],s[1],s[2],s[3],s[4],s[5],s[p[0]],s[p[1]],s[p[2]],s[p[3]]};
            bool ok = true;
            for (int k = 1; k <= 3; ++k)
                if (good(a+k) || equal(a+k,a+6,a+4)) ok = false;
            if (ok) {
                t = index.at({s[4],s[5],a[6],a[7],a[8],a[9],s[p[4]]});
                require(n < 44 && incoming[t] < 44, "T4 overflow");
                four[Right][i][n++] = t;
                four[Left][t][incoming[t]++] = i;
            }
        } while (next_permutation(p.begin(),p.end()));
        require(n == 44, "T4 count");
    }
    for (int i = 0; i < N; ++i) {
        require(incoming[i] == 44, "inverse T4 count");
        for (int a = 0; a < 4; ++a)
            require(jump[Left][a][jump[Right][a][i]] == i, "inverse move");
    }
    require(cycles.size() == 504, "rotor count");
    rotors.assign(cycles.begin(),cycles.end());
}

// A trace fixes which of its classes are new relative to the same
// block, independently of relabelling. Bit 2 on an instruction means
// an internal revisit, including the automatic q merge.
struct Node {
    int child = 0, sibling = 0, leaf = -1;
    uint8_t op=0, minE=MaxE+1, minD=255;
};
struct Shape {
    int d, e, q, r;
    bool marked, eligible;
    string moves;
};
static_assert(sizeof(Node)==16);
vector<Node> trie(1);
vector<Shape> shapes;
int roots[2];

int node(int op = 0, int sibling = 0) {
    trie.push_back({0,sibling,-1,uint8_t(op)});
    return int(trie.size())-1;
}

int score(int u, int e, int blocks) {
    return 4*(u-e) - price*blocks;
}
void catalogue(const string& file) {
    if (useScalar) scalarCatalogue(file);
    size_t eligibleCount=0;
    for (int dir : {Left,Right}) roots[dir] = node();
    ifstream in(file);
    int d,e,q,r,c;
    string word;
    while (in >> d >> e >> q >> r >> c >> word) {
        if (e > lastE) continue;
        require(e >= 0 && d >= 0 && q >= 0 && r >= 0, "block budget");
        const int need=target+firstE;
        const bool eligible=!useScalar || (d<=need &&
            6+q+7*r+minResource[need-d][firstE-e] <= capacity-need+6);
        if (!eligible) {
            // Preserve each original bank ID so existing anchor ranges stay valid.
            shapes.push_back({d,e,q,r,false,false,{}});
            continue;
        }
        ++eligibleCount;
        string steps;
        for (size_t i = 0; i < word.size(); ++i) {
            if (i%2) steps += word[i] == 'A' ? 1 : word[i] == 'B' ? 2 : 3;
            else steps.append(word[i]-'0',char(0));
        }
        int id = int(shapes.size());
        shapes.push_back({d,e,q,r,word.find_first_of("Bq") != string::npos,true,steps});
        for (int dir : {Right, Left}) {
            if (dir == Left) reverse(steps.begin(),steps.end());
            Mask used{};
            add(used,cls[0]);
            int t = 0;
            string ops;
            for (int a : steps) {
                t = jump[dir][a][t];
                ops += char(a + (contains(used,cls[t]) ? 4 : 0));
                add(used,cls[t]);
            }
            require(sizeOf(used)==30+11*d-6*e+5*q+35*r, "block size");
            int v = roots[dir];
            trie[v].minE=min(int(trie[v].minE),e);
            trie[v].minD=min(int(trie[v].minD),d);
            for (int a : ops) {
                int p = trie[v].child;
                while (p && trie[p].op != a) p = trie[p].sibling;
                if (!p) {
                    p = node(a,trie[v].child);
                    trie[v].child = p;
                }
                v = p;
                trie[v].minE=min(int(trie[v].minE),e);
                trie[v].minD=min(int(trie[v].minD),d);
            }
            require(trie[v].leaf < 0,"duplicate shape");
            trie[v].leaf = id;
        }
    }
    constexpr int sizes[] = {3,18,65,220,851,3046,10144,34350,115727,375080,1180617,3641065};
    require(in.eof() && int(shapes.size()) == sizes[lastE], "bank");
    cerr<<"shapes "<<shapes.size()<<" eligible "<<eligibleCount<<" tree "<<trie.size()<<endl;
}
void scalarCatalogue(const string& file) {
    map<pair<int,int>,int> profiles;
    ifstream profileInput(file);
    int d,e,q,r,c; string word;
    const int targetD=target+firstE;
    while (profileInput>>d>>e>>q>>r>>c>>word) {
        if (d>targetD || e>firstE || (d==0 && e==0)) continue;
        const int charge=6+q+7*r;
        auto [it,inserted]=profiles.try_emplace({d,e},charge);
        if (!inserted) it->second=min(it->second,charge);
    }
    require(profileInput.eof(),"scalar bank read");
    int dp[42][12];
    for (auto& row: dp) fill(begin(row),end(row),Inf);
    dp[0][0]=0;
    // Every nonzero profile increases at least one coordinate. Each added
    // block costs one T3 join plus its q and internally repeated classes.
    for (int d=0;d<=targetD;++d) for (int e=0;e<=firstE;++e) {
        if (dp[d][e]==Inf) continue;
        for (const auto& [key,charge]:profiles) {
            const int D=d+key.first,E=e+key.second;
            if (D<=targetD && E<=firstE) dp[D][E]=min(dp[D][E],dp[d][e]+charge);
        }
    }
    for (int d=0;d<=targetD;++d) for (int e=0;e<=firstE;++e) {
        int best=Inf;
        for (int b=0;b<=e;++b) best=min(best,dp[d][b]+7*(e-b));
        minResource[d][e]=best;
    }
    cerr<<"scalar profiles "<<profiles.size()<<endl;
}
bool supported(const Mask& m, int k) {
    Mask u = m;
    if (k) for (auto& x : rotors) {
        int n = 0;
        for (int j = 0; j < 12 && n < 2; ++j) n += popcount(x[j]&m[j]);
        if (n < 2) u = mergeMasks(u,x);
    }
    for (int c = 0; c < C; ++c) {
        if (contains(u,c)) continue;
        bool ok = false;
        for (auto& r : through[c]) {
            int n = 0;
            for (int x : r) n += contains(m,x);
            if (n <= 1) { ok = true; break; }
        }
        if (!ok) return false;
    }
    return true;
}
struct Totals {
    uint64_t paths{}, special{}, t4{}, internal{}, possible{};
    set<Mask> masks;
};
Totals counts[MaxE+1][MaxE+1];
uint64_t calls[2];
int split=-1, splitLeft=-1;
struct Cost {
    int d, e, q, r, links;
    bool marked, has4;
};

void accept(int head, const Mask& m, Cost p) {
    int e = p.d-target;
    if (e < firstE || e < p.e) return;
    int k = e-p.e;
    int c = capacity-p.d-p.q-6*(p.links+int(p.has4))-7*(k+p.r);
    if (c < 0) return;
    require(sizeOf(m)+29*k+5*c == C, "incidence identity");
    auto& t = counts[e][k];
    ++t.paths;
    t.special += p.marked;
    t.t4 += p.has4;
    t.internal += p.r != 0;
    if (supported(m,k)) {
        ++t.possible;
        Mask normal{};
        for (int i = 0; i < 12; ++i)
            for (uint64_t bits = m[i]; bits; bits &= bits-1)
                add(normal, normalize[head][i*64+countr_zero(bits)]);
        t.masks.insert(normal);
    }
}

template<Direction dir>
void visit(int s, Mask& m, Cost p, int turn);
template<Direction dir>
void scan(int s, int v, Mask& m, const Cost& p, int turn) {
    const auto& a = trie[v];
    if (a.leaf >= 0) {
        const auto& z = shapes[a.leaf];
        if (p.e+z.e <= lastE && p.d+z.d <= target+lastE)
            visit<dir>(s,m,{p.d+z.d,p.e+z.e,p.q+z.q,p.r+z.r,p.links,
                            p.marked || z.marked,p.has4},turn);
    }
    for (int i=a.child; i; i=trie[i].sibling) {
        if (p.e+trie[i].minE > lastE || p.d+trie[i].minD > target+lastE) continue;
        int op = trie[i].op;
        int u = jump[dir][op&3][s];
        if (op & 4) scan<dir>(u,i,m,p,turn);
        else if (!contains(m,cls[u])) {
            add(m,cls[u]);
            scan<dir>(u,i,m,p,turn);
            m[cls[u]/64] ^= uint64_t(1)<<(cls[u]%64);
        }
    }
}

template<Direction dir>
void step(int s, Mask& m, const Cost& p, int turn) {
    if (contains(m,cls[s])) return;
    add(m,cls[s]);
    scan<dir>(s,roots[dir],m,p,turn);
    m[cls[s]/64] ^= uint64_t(1)<<(cls[s]%64);
}
template<Direction dir>
void visit(int s, Mask& m, Cost p, int turn) {
    // Score counts block excess only, excluding a possible T4 surcharge.
    int value = score(p.d,p.e-5*int(p.has4),p.links+1);
    if (dir == Right ? value <= 0 : value > turn) return;
    int umin = max(p.d,target+max(firstE,p.e));
    int room = capacity-umin-p.q-7*p.r-6*int(p.has4);
    if (room < 6*p.links) return;
    if (useScalar && minResource[target+firstE-p.d][firstE-p.e] >
                     capacity-target-firstE-p.q-7*p.r-6*p.links) return;
    int joins = room/6;
    int least = 4*(target+5*int(p.has4))-price*(joins+1);
    // A partial left score may fall below least and rise again. Only
    // the score at a proposed turn must exceed this lower bound.
    bool anchor = dir == Right && p.links == 0;
    bool leftAnchor = dir == Left && p.links == 0;
    bool countHere = (!anchor || split <= 0) && (!(anchor || leftAnchor) || splitLeft <= 0);
    if (countHere && (++calls[dir] & ((1u<<26)-1))==0)
        cerr << "prefixes " << calls[Left] << ' ' << calls[Right] << endl;

    // The last minimum of the cumulative score defines the anchor.
    // Right prefixes are positive, left prefixes are nonpositive.
    if constexpr (dir == Right) {
        if ((!anchor || split <= 0) && value >= least) visit<Left>(0,m,p,value);
    } else if (!leftAnchor || splitLeft <= 0) accept(s,m,p);
    if (p.links == joins) return;
    ++p.links;
    int ix=0;
    for (int t : bridge[dir][s]) {
        ++ix;
        if ((!anchor || split<0 || ix==split) && (!leftAnchor || splitLeft<0 || ix==splitLeft)) step<dir>(t,m,p,turn);
    }
    if (anchor && split==0) cerr<<"first-right-bridge-count "<<ix<<endl;
    if (!onlyT3 && p.e + 5 <= lastE) {
        p.e += 5;
        p.has4 = true;
        for (int t : four[dir][s]) step<dir>(t,m,p,turn);
    }
}
void start(const Shape& z) {
    if (!z.eligible || score(z.d,z.e,1) <= 0 || z.d > target+lastE) return;
    Mask m{};
    int t = 0;
    add(m,cls[t]);
    for (int op : z.moves) {
        t = jump[Right][op][t];
        add(m,cls[t]);
    }
    visit<Right>(t,m,{z.d,z.e,z.q,z.r,0,z.marked,false},0);
}
}
int main(int argc, char** argv) {
    if (argc != 6 && argc != 8 && argc != 9 && argc != 10) {
        cerr << "usage: paths bank R min-excess max-excess survivors\n";
        return 2;
    }
    R=stoi(argv[2]);
    firstE=stoi(argv[3]);
    lastE=stoi(argv[4]);
    onlyT3=argc>=9;
    useScalar=onlyT3 && string(argv[8])=="t3-scalar";
    require(!onlyT3 || ((useScalar || string(argv[8])=="t3-only") && firstE==lastE && ((R==855 && (firstE==10 || firstE==11)) || (R==856 && firstE==9))),"T3-only scope");
    require(lastE<=9 || onlyT3,"Excess above nine requires the T3-only scope");
    require(854<=R && R<=858 && firstE>=0 && firstE<=lastE && lastE<=MaxE, "range");
    target=4305-5*R;
    capacity=6*R-5028;
    int maxBlocks=1+(capacity-target-firstE)/6;
    price=(4*target-1)/maxBlocks;
    require(score(target,0,maxBlocks)>0, "positive total score");
    if (const char* u=getenv("HARUHI_SPLIT_RIGHT")) {
        split=stoi(u);
        require(split>=0 && onlyT3 && argc==9,"first-right-bridge partition");
    }
    transitions();
    catalogue(argv[1]);
    const size_t lo=argc>=8 ? stoull(argv[6]) : 0;
    const size_t hi=argc>=8 ? stoull(argv[7]) : shapes.size();
    require(lo<=hi && hi<=shapes.size(),"anchor range");
    const size_t step=argc==10?stoull(argv[9]):max<size_t>(1,hi-lo);
    require(step>0 && step<=shapes.size(), "chunk size");
    const string base=argv[5];
    auto emit=[&](ostream& countsOut,ostream& out) {
        countsOut << "left " << calls[Left] << " right " << calls[Right] << '\n';
        countsOut << "R U K paths marked T4 repeating supported distinct\n";
        for (int e=firstE; e<=lastE; ++e) for(int k=0;k<=e;++k) {
            auto& t=counts[e][k];
            if (!t.paths) continue;
            countsOut<<R<<' '<<target+e<<' '<<k<<' '<<t.paths<<' '<<t.special<<' '<<t.t4
                <<' '<<t.internal<<' '<<t.possible<<' '<<t.masks.size()<<endl;
            for (const auto& x : t.masks) {
                out<<R<<':'<<target+e<<':'<<k<<':'<<hex<<x.back();
                for(int j=10;j>=0;--j)out<<setw(16)<<setfill('0')<<x[j];
                out<<dec<<'\n';
            }
        }
        require(bool(out) && bool(countsOut), "writing census");
    };
    if (const char* cap=getenv("HARUHI_FORK_CAP")) {
        require(argc==9 && onlyT3 && split<0,"fork scope");
        vector<pair<int,pid_t>> pids;
        const string jobs=getenv("HARUHI_FORK_JOBS") ? getenv("HARUHI_FORK_JOBS") : "012345678";
        for (char c : jobs) {
            int j=c-'0';
            require(0<=j && j<=8,"fork child ID");
            auto pid=fork();
            require(pid>=0,"fork");
            if(pid==0) {
                alarm(stoul(cap));
                if (getenv("HARUHI_FORK_LEFT")) { split=0; splitLeft=j; }
                else split=j;
                for(size_t a=lo;a<hi;++a) start(shapes[a]);
                const string prefix=base+"-"+to_string(j);
                const string stage=prefix+".stage", output=prefix+".done";
                require(filesystem::create_directory(stage),"new empty staging directory");
                ofstream report(stage+"/counts",ios::binary), masks(stage+"/masks",ios::binary);
                emit(report,masks);
                report.close(); masks.close();
                require(bool(report)&&bool(masks),"closing census");
                require(!filesystem::exists(output),"no clobber");
                filesystem::rename(stage,output);
                _exit(0);
            }
            pids.emplace_back(j,pid);
        }
        for(auto [j,pid]:pids) {
            int ws=0;
            require(waitpid(pid,&ws,0)==pid,"waitpid");
            cout<<j<<" "<<ws<<endl;
        }
        return 0;
    }
    for (size_t begin=lo;begin<hi || (lo==hi && begin==lo);) {
        const size_t end=min(hi,begin+step);
        for(auto& row:counts) for(auto& t:row) t=Totals{};
        calls[Left]=calls[Right]=0;
        cerr<<"anchor interval "<<begin<<" "<<end<<endl;
        for (size_t i=begin; i<end; ++i) {
            start(shapes[i]);
            if (i%250==0) cerr<<"anchor "<<i<<" prefixes "<<calls[Left]<<' '<<calls[Right]<<endl;
        }
        if(argc==10) {
            const string prefix=base+"-"+to_string(begin)+"-"+to_string(end);
            const string stage=prefix+".stage", output=prefix+".done";
            require(filesystem::create_directory(stage),"new empty staging directory");
            ofstream report(stage+"/counts",ios::binary), masks(stage+"/masks",ios::binary);
            emit(report,masks);
            report.close(); masks.close();
            require(bool(report) && bool(masks),"closing census");
            require(!filesystem::exists(output),"refusing to replace finished shard");
            filesystem::rename(stage,output);
            cerr<<"completed "<<begin<<" "<<end<<endl;
        } else {
            ofstream out(base,ios::binary);
            emit(cout,out);
            out.close();
            require(bool(out),"closing masks");
        }
        if(end==hi) break;
        begin=end;
    }
}
