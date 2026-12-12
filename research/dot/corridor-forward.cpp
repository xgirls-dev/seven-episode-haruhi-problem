// Enumerate paths from normalized state 0123456 in literal corridor phases.
#include "u24-geometry.hpp"
using namespace u24;
namespace {
constexpr int E = 5, D = 35;
int B[N], Q[N];
array<int,44> four[N];
vector<Mask> rotors;
struct Node {
    int leaf = -1;
    int child[4]{};
};
struct Shape {
    int d, e, q, marks;
};
vector<Node> trie(1);
vector<Shape> shapes;
int roots[E+1];

int node() {
    trie.emplace_back();
    return int(trie.size())-1;
}
void catalogue(const string& file) {
    map<State,int> index;
    for (int i = 0; i < N; ++i) index[states[i]] = i;
    set<Mask> cycles;
    for (int i = 0; i < N; ++i) {
        auto s = states[i];
        B[i] = index.at({s[2],s[3],s[4],s[5],s[1],s[6],s[0]});
        Q[i] = index.at({s[1],s[2],s[3],s[4],s[5],s[6],s[0]});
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
        auto p = State{0,1,2,3,6,4,5};
        int n = 0;
        do {
            int a[] = {s[0],s[1],s[2],s[3],s[4],s[5],s[p[0]],s[p[1]],s[p[2]],s[p[3]]};
            bool ok = true;
            for (int k = 1; k <= 3; ++k)
                if (good(a+k) || equal(a+k,a+6,a+4)) ok = false;
            if (ok) {
                require(n < 44, "T4 overflow");
                four[i][n++] = index.at({s[4],s[5],a[6],a[7],a[8],a[9],s[p[4]]});
            }
        } while (next_permutation(p.begin(),p.begin()+5));
        require(n == 44, "T4 count");
    }
    require(cycles.size() == 504, "rotor count");
    rotors.assign(cycles.begin(),cycles.end());
    for (int& i : roots) i = node();
    ifstream in(file);
    int d,e,q,r,c;
    string word;
    while (in >> d >> e >> q >> r >> c >> word) {
        if (e > E) continue;
        require(!r && (e == E || !c || word == "5A5A5A5A5"), "repeat or other cycle");
        string steps;
        for (size_t i = 0; i < word.size(); ++i) {
            if (i%2) steps += word[i];
            else steps.append(word[i]-'0','O');
        }
        for (int j = e; j <= E; ++j) {
            int v = roots[j];
            for (char ch : steps) {
                int dir = ch == 'O' ? 0 : ch == 'A' ? 1 : ch == 'B' ? 2 : 3;
                int p = trie[v].child[dir];
                if (!p) {
                    p = node();
                    trie[v].child[dir] = p;
                }
                v = p;
            }
            require(trie[v].leaf < 0,"duplicate shape");
            trie[v].leaf = int(shapes.size());
        }
        shapes.push_back({d,e,q,int(word.find_first_of("Bq") != string::npos)});
    }
    require(in.eof() && shapes.size()==3046,"bank");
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
    uint64_t paths{}, special{}, t4{}, possible{};
    set<Mask> masks;
};
Totals counts[5][D+1][E+1];
uint64_t calls;
struct Cost {
    int d, e, q, links;
    bool marked, has4;
};
void scan(int s, int v, Mask& m, Cost cost);

void step(int s, Mask& m, Cost p) {
    if (contains(m,cls[s])) return;
    add(m,cls[s]);
    scan(s,roots[E-p.e],m,p);
    m[cls[s]/64] ^= uint64_t(1)<<(cls[s]%64);
}
void visit(int s, Mask& m, Cost p) {
    if ((++calls & ((1u<<25)-1))==0) cerr<<"paths "<<calls<<endl;
    for (int R=854; R<=858; ++R) {
        int e = p.d+5*R-4305;
        if (e < p.e || e > E) continue;
        int k = e-p.e;
        int c = 6*R-5028-p.d-p.q-6*(p.links+int(p.has4))-7*k;
        if (c < 0) continue;
        require(sizeOf(m)+29*k+5*c == C, "incidence identity");
        auto& t = counts[R-854][p.d][k];
        ++t.paths;
        t.special += p.marked;
        t.t4 += p.has4;
        if (supported(m,k)) {
            ++t.possible;
            t.masks.insert(m);
        }
    }
    // With at least 15 deficit units, R <= 858 allows at most 17 joins.
    if (p.links == 17) return;
    ++p.links;
    for (int t : bridge[Right][s]) step(t,m,p);
    if (!p.e) {
        p.e = E;
        p.has4 = true;
        for (int t : four[s]) step(t,m,p);
    }
}
void scan(int s, int v, Mask& m, Cost cost) {
    auto& a = trie[v];
    if (a.leaf >= 0) {
        auto z = shapes[a.leaf];
        if (cost.d+z.d <= D)
            visit(s,m,{cost.d+z.d,cost.e+z.e,cost.q+z.q,cost.links,
                        bool(cost.marked || z.marks),cost.has4});
    }
    for (int i = 0; i < 4; ++i) if (a.child[i]) {
        int u = i==0 ? O[Right][s] : i==1 ? A[Right][s] : i==2 ? B[s] : Q[s];
        if (i == 3) scan(u,a.child[i],m,cost);
        else if (!contains(m,cls[u])) {
            add(m,cls[u]);
            scan(u,a.child[i],m,cost);
            m[cls[u]/64] ^= uint64_t(1)<<(cls[u]%64);
        }
    }
}
}
int main(int argc, char** argv) {
    if (argc != 3) return 2;
    geometry();
    catalogue(argv[1]);
    ofstream out(argv[2],ios::binary);
    Mask m{};
    step(0,m,{});
    cout << "visits " << calls << '\n';
    cout << "R U K paths marked T4 supported distinct\n";
    for (int i=0; i<=4; ++i) for (int d=0; d<=D; ++d) for(int k=0;k<=E;++k) {
        auto& t=counts[i][d][k];
        if (!t.paths) continue;
        cout<<854+i<<' '<<d<<' '<<k<<' '<<t.paths<<' '<<t.special<<' '<<t.t4
            <<' '<<t.possible<<' '<<t.masks.size()<<endl;
        for (const auto& x : t.masks) {
            out<<854+i<<':'<<d<<':'<<k<<':'<<hex<<x.back();
            for(int j=10;j>=0;--j)out<<setw(16)<<setfill('0')<<x[j];
            out<<dec<<'\n';
        }
    }
    out.close();
    require(bool(out),"writing survivors");
}
