// Low-excess open paths, including B and q, with a tree of exterior
// ordinary rings and rotors. Enumerate all orientations. A strictly
// positive total score selects a unique starting block for each trace.
#include "u24-geometry.hpp"
using namespace u24;

namespace {
constexpr int MaxE = 12, BlockE=7;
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
    int op = 0;
};
struct Shape {
    int d, e, q, r;
    bool marked;
    string moves;
};
vector<Node> trie(1);
vector<Shape> shapes;
int roots[2][MaxE+1];

int node(int op = 0, int sibling = 0) {
    trie.push_back({0,sibling,-1,op});
    return int(trie.size())-1;
}

int score(int u, int e, int blocks) {
    return 4*(u-e) - price*blocks;
}
void catalogue(const string& file) {
    for (int dir : {Left,Right})
        for (int e = 0; e <= BlockE; ++e)
            roots[dir][e] = node();
    ifstream in(file);
    int d,e,q,r,c;
    string word;
    while (in >> d >> e >> q >> r >> c >> word) {
        if (e > BlockE) continue;
        require(e >= 0 && d >= 0 && q >= 0 && r >= 0, "block budget");
        string steps;
        for (size_t i = 0; i < word.size(); ++i) {
            if (i%2) steps += word[i] == 'A' ? 1 : word[i] == 'B' ? 2 : 3;
            else steps.append(word[i]-'0',char(0));
        }
        int id = int(shapes.size());
        shapes.push_back({d,e,q,r,word.find_first_of("Bq") != string::npos,steps});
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
            for (int j = e; j <= BlockE; ++j) {
                int v = roots[dir][j];
                for (int a : ops) {
                    int p = trie[v].child;
                    while (p && trie[p].op != a) p = trie[p].sibling;
                    if (!p) {
                        p = node(a,trie[v].child);
                        trie[v].child = p;
                    }
                    v = p;
                }
                require(trie[v].leaf < 0,"duplicate shape");
                trie[v].leaf = id;
            }
        }
    }
    constexpr int sizes[] = {3,18,65,220,851,3046,10144,34350,115727,375080};
    require(in.eof() && int(shapes.size()) == sizes[BlockE], "bank");
    cerr << "shapes " << shapes.size() << " tree " << trie.size() << endl;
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
struct Cost {
    int d, e, q, r, links;
    bool marked, has4;
};

void accept(int head, const Mask& m, Cost p) {
    int e = p.d-target;
    if (!p.has4 || p.links!=9 || p.q || p.r || e!=12 || p.e!=12) return;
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
        if (!z.q && !z.r && p.d+z.d <= target+lastE)
            visit<dir>(s,m,{p.d+z.d,p.e+z.e,p.q+z.q,p.r+z.r,p.links,
                            p.marked || z.marked,p.has4},turn);
    }
    for (int i=a.child; i; i=trie[i].sibling) {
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
    scan<dir>(s,roots[dir][BlockE-(p.e-5*int(p.has4))],m,p,turn);
    m[cls[s]/64] ^= uint64_t(1)<<(cls[s]%64);
}
template<Direction dir>
void visit(int s, Mask& m, Cost p, int turn) {
    // Score counts block excess only, excluding a possible T4 surcharge.
    int value = score(p.d,p.e-5*int(p.has4),p.links+1);
    if (dir == Right ? value <= 0 : value > turn) return;
    int umin = max(p.d,target+max(firstE,p.e));
    int room = capacity-umin-p.q-7*p.r-6; // one T4 is mandatory
    if (room < 6*p.links) return;
    int joins = room/6;
    int least = 4*(target+5)-price*(joins+1);
    // A partial left score may fall below least and rise again. Only
    // the score at a proposed turn must exceed this lower bound.
    if ((++calls[dir] & ((1u<<26)-1))==0)
        cerr << "prefixes " << calls[Left] << ' ' << calls[Right] << endl;

    // The last minimum of the cumulative score defines the anchor.
    // Right prefixes are positive, left prefixes are nonpositive.
    if constexpr (dir == Right) {
        if (value >= least) visit<Left>(0,m,p,value);
    } else accept(s,m,p);
    if (p.links == joins) return;
    ++p.links;
    for (int t : bridge[dir][s]) step<dir>(t,m,p,turn);
    if (!p.has4) {
        p.e += 5;
        p.has4 = true;
        for (int t : four[dir][s]) step<dir>(t,m,p,turn);
    }
}
void start(const Shape& z) {
    if (z.q || z.r || score(z.d,z.e,1) <= 0 || z.d > target+lastE) return;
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
    if (argc != 6 && argc != 8) {
        cerr << "usage: paths bank R min-excess max-excess survivors\n";
        return 2;
    }
    R=stoi(argv[2]);
    firstE=stoi(argv[3]);
    lastE=stoi(argv[4]);
    require(R==855 && firstE==12 && lastE==12, "scope: R=855, E=12, exactly one T4 and nine joins");
    target=4305-5*R;
    capacity=6*R-5028;
    int maxBlocks=1+(capacity-target-firstE-6)/6;
    price=(4*(target+5)-1)/maxBlocks;
    require(score(target+5,0,maxBlocks)>0, "positive total score");
    transitions();
    catalogue(argv[1]);
    const size_t lo=argc==8 ? stoull(argv[6]) : 0;
    const size_t hi=argc==8 ? stoull(argv[7]) : shapes.size();
    require(lo<=hi && hi<=shapes.size(),"anchor interval");
    cerr << "anchor interval " << lo << " " << hi << endl;
    for (size_t i=lo; i<hi; ++i) {
        start(shapes[i]);
        if (i%25000==0) cerr<<"anchor "<<i<<" prefixes "<<calls[Left]<<' '<<calls[Right]<<endl;
    }
    ofstream out(argv[5],ios::binary);
    cout << "left " << calls[Left] << " right " << calls[Right] << '\n';
    cout << "R U K paths marked T4 repeating supported distinct\n";
    for (int e=firstE; e<=lastE; ++e) for(int k=0;k<=e;++k) {
        auto& t=counts[e][k];
        if (!t.paths) continue;
        cout<<R<<' '<<target+e<<' '<<k<<' '<<t.paths<<' '<<t.special<<' '<<t.t4
            <<' '<<t.internal<<' '<<t.possible<<' '<<t.masks.size()<<endl;
        for (const auto& x : t.masks) {
            out<<R<<':'<<target+e<<':'<<k<<':'<<hex<<x.back();
            for(int j=10;j>=0;--j)out<<setw(16)<<setfill('0')<<x[j];
            out<<dec<<'\n';
        }
    }
    out.close();
    require(bool(out),"writing survivors");
}
