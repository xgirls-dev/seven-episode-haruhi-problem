set -e
if [ ! -x ./t3-exact ]; then
set -e

cat > t3-base.cpp <<'END_SRC'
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
END_SRC
cat > u24-geometry.hpp <<'END_SRC'
#pragma once
// Shared good-state and rotation-class geometry for single-translation-unit verifiers.
#include <algorithm>
#include <array>
#include <atomic>
#include <bit>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <thread>
#include <vector>
using namespace std;

namespace u24 {
constexpr int N = 5040, C = 720;
using State = array<int, 7>;
using Mask = array<uint64_t, 12>;
enum Direction { Left, Right };

void require(bool ok, const char* message) {
    if (!ok) {
        cerr << message << '\n';
        abort();
    }
}
bool contains(const Mask& m, int c) { return (m[c / 64] >> (c % 64)) & 1; }
void add(Mask& m, int c) { m[c / 64] |= uint64_t(1) << (c % 64); }
int sizeOf(const Mask& m) {
    int count = 0;
    for (auto x : m) count += popcount(x);
    return count;
}
bool disjoint(const Mask& a, const Mask& b) {
    for (int i = 0; i < 12; ++i) if (a[i] & b[i]) return false;
    return true;
}
Mask mergeMasks(const Mask& a, const Mask& b) {
    Mask result;
    for (int i = 0; i < 12; ++i) result[i] = a[i] | b[i];
    return result;
}

array<State, N> states;
array<int, N> cls, O[2], A[2];
array<array<int, 8>, N> bridge[2];
uint16_t normalize[N][C];
using Ring = array<int, 6>;
vector<Ring> through[C];

int code(State s) {
    int r = 0;
    for (int j = 0; j < 6; ++j) r = 7*r + s[j];
    return r;
}
bool good(const int* p) {
    int m = 0;
    for (int i = 0; i < 6; ++i) m |= 1 << p[i];
    return popcount(unsigned(m)) == 6;
}
void geometry() {
    array<int, 117649> id{};
    State p{0,1,2,3,4,5,6};
    int n = 0;
    do {
        id[code(p)] = n;
        states[n++] = p;
    } while (next_permutation(p.begin(), p.end()));
    require(n == N, "state count");
    array<int, N> in{};
    for (int i = 0; i < N; ++i) {
        auto s = states[i], t = s;
        rotate(t.begin(), find(t.begin(), t.end(), 0), t.end());
        cls[i] = id[code(t)];
        require(cls[i] < C, "class index");
        t = s;
        rotate(t.begin(), t.begin()+1, t.begin()+6);
        O[Right][i] = id[code(t)];
        O[Left][O[Right][i]] = i;
        t = {s[2],s[3],s[4],s[5],s[1],s[0],s[6]};
        A[Right][i] = id[code(t)];
        A[Left][A[Right][i]] = i;

        // Append three symbols. Both intervening windows must be bad
        // and the last window must have no shorter overlap bridge.
        int w[9];
        copy_n(s.begin(), 6, w);
        int out = 0;
        for (int x = 0; x < 343; ++x) {
            w[6] = x % 7;
            w[7] = x / 7 % 7;
            w[8] = x / 49;
            if (!good(w+3) || good(w+1) || good(w+2)) continue;
            if (equal(w+1,w+6,w+3) || equal(w+2,w+6,w+3)) continue;
            copy_n(w+3, 6, t.begin());
            int j = id[code(t)];
            require(out < 8 && in[j] < 8, "corridor overflow");
            bridge[Right][i][out++] = j;
            bridge[Left][j][in[j]++] = i;
        }
        require(out == 8, "outgoing corridors");
    }
    set<Ring> rings;
    for (int i = 0; i < N; ++i) {
        require(in[i] == 8 && O[Left][O[Right][i]] == i &&
                A[Left][A[Right][i]] == i, "inverse moves");
        int j = i;
        Ring r;
        for (int& c : r) {
            c = cls[j];
            j = O[Right][j];
        }
        sort(r.begin(), r.end());
        require(j == i && adjacent_find(r.begin(),r.end()) == r.end(), "ring");
        rings.insert(r);

        // Restore the labelling in which the left endpoint is 0123456.
        State inv;
        for (int k = 0; k < 7; ++k) inv[states[i][k]] = k;
        for (int c = 0; c < C; ++c) {
            auto q = states[c];
            for (int& a : q) a = inv[a];
            normalize[i][c] = cls[id[code(q)]];
        }
    }
    require(rings.size() == 840, "ring count");
    for (auto& r : rings) for (int c : r) through[c].push_back(r);
    for (auto& v : through) require(v.size() == 7, "ring degree");
}

} // namespace u24
END_SRC
cat > blocks-zero.cpp <<'END_SRC'
// Exhaustive low-excess census in the O/A/B/q grammar. Digits count O moves.
// A q seam merges the common endpoint slot. All other collisions add one
// repeat, even when a class has occurred more than twice.
#include "u24-geometry.hpp"
using namespace u24;

namespace {
int Q[N], B[N], cap;
uint64_t prefixes, retained, marked, repeating;
int maxDeficit;
ofstream bank;
string trace;

void extend(int start, char connector, Mask m, int d, int e, int q, int b, int r) {
    // e = 5 + 2d - (number of strands) + q + 6r.
    const int limit = cap + 5;
    e -= 1;
    if (connector == 'q') {
        ++q;
        ++e;
        require(contains(m, cls[start]), "q must begin in the current class");
    }
    if (connector == 'B') ++b;
    if (e > limit) return;
    if (connector) trace += connector;
    int s = start;
    for (int length = 0; length <= 5; ++length) {
        if (length) s = O[Right][s];
        if (length || connector != 'q') {
            if (contains(m, cls[s])) {
                break;
            } else add(m, cls[s]);
        }
        int u = d + 5 - length;
        int x = e + 2*(5-length);
        if (x > limit) continue;
        ++prefixes;
        require(x >= 0, "negative excess");
        trace += char('0'+length);
        if (x <= cap && u <= 42) {
            require(sizeOf(m) == 30 + 11*u - 6*x + 5*q + 35*r, "class count");
            int closure = A[Right][s] == 0 ? 1 : B[s] == 0 ? 2 : 0;
            bank << u << ' ' << x << ' ' << q << ' ' << r << ' ' << closure << ' ' << trace << '\n';
            ++retained;
            if (q || b) ++marked;
            if (r) ++repeating;
            maxDeficit = max(maxDeficit, u);
        }
        extend(A[Right][s], 'A', m, u, x, q, b, r);
        extend(B[s], 'B', m, u, x, q, b, r);
        // q is zero in the ten-join branch.
        trace.pop_back();
    }
    if (connector) trace.pop_back();
}
}

int main(int argc, char** argv) {
    if (argc != 3) {
        cerr << "usage: blocks excess-limit output.tsv\n";
        return 2;
    }
    cap = stoi(argv[1]);
    require(0 <= cap && cap <= 20, "excess limit");
    geometry();
    map<State,int> index;
    for (int i = 0; i < N; ++i) index[states[i]] = i;
    for (int i = 0; i < N; ++i) {
        auto s = states[i];
        Q[i] = index.at({s[1],s[2],s[3],s[4],s[5],s[6],s[0]});
        B[i] = index.at({s[2],s[3],s[4],s[5],s[1],s[6],s[0]});
        require(cls[Q[i]] == cls[i], "q merge");
    }
    bank.open(argv[2], ios::binary);
    require(bool(bank), "cannot open output");
    extend(0, 0, Mask{}, 0, 5, 0, 0, 0);
    bank.close();
    require(bool(bank), "could not write bank");
    cout << "cap prefixes retained marked repeating max-deficit\n"
         << cap << ' ' << prefixes << ' ' << retained << ' '
         << marked << ' ' << repeating << ' ' << maxDeficit << '\n';
}
END_SRC
g++ -O3 -std=c++20 blocks-zero.cpp -o blocks-zero
./blocks-zero 2 bank2-zero
./blocks-zero 12 bank12-zero
printf '%s  %s\n' 0c4d5bd588c4b0ac775ad90ec9ca8024f71a7b82b85469b70204550ba82df7cf bank12-zero | sha256sum -c
python - <<'PY'
from pathlib import Path
s=Path('t3-base.cpp').read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a))
 s=s.replace(a,b)
def region(a,b,new):
 global s
 i=s.index(a);j=s.index(b,i+len(a));s=s[:i]+new+s[j:]
rep('constexpr int MaxE = 11;','constexpr int MaxE = 12;')
region('bool onlyT3=false','int jump', '''bool possible[12][43][13];
void scalarCatalogue(const string& file);
int R=855, firstE, lastE, target, price=10, D, Bn, anchorId;
vector<pair<int,int>> tracePath[2];
''')
region('array<int,44> four','// A trace fixes','''void transitions() {
    geometry();
    map<State,int> index;
    for(int i=0;i<N;++i) index[states[i]]=i;
    for(int i=0;i<N;++i) {
        auto s=states[i];
        jump[Right][0][i]=O[Right][i];
        jump[Right][1][i]=A[Right][i];
        jump[Right][2][i]=index.at({s[2],s[3],s[4],s[5],s[1],s[6],s[0]});
        for(int a=0;a<3;++a) jump[Left][a][jump[Right][a][i]]=i;
    }
}
''')
rep('    if (useScalar) scalarCatalogue(file);','    scalarCatalogue(file);')
region('        const int need=target+firstE;','        if (!eligible)', '''        require(q==0 && r==0,"zero-q/r bank");
        bool eligible=d<=D && possible[Bn-1][D-d][lastE-e];
''')
region('    constexpr int sizes[]','    cerr<<"shapes "', '''    require(in.eof(),"bank read");
''')
region('void scalarCatalogue(const string& file) {','struct Totals {','''void scalarCatalogue(const string& file) {
    set<pair<int,int>> profiles;
    ifstream in(file);
    int d,e,q,r,c;
    string word;
    while(in>>d>>e>>q>>r>>c>>word) {
        require(q==0 && r==0 && d>=0 && e>=0,"zero-q/r profile");
        if(d<=D && e<=lastE) profiles.insert({d,e});
    }
    require(in.eof(),"profile read");
    possible[0][0][0]=true;
    for(int n=1;n<=Bn;++n)
      for(int x=0;x<=D;++x) for(int y=0;y<=lastE;++y)
        for(auto [u,v]:profiles)
          if(u<=x && v<=y && possible[n-1][x-u][y-v]) {
            possible[n][x][y]=true; break;
          }
    require(possible[Bn][D][lastE],"target has no scalar profiles");
}
''')
region('    int e = p.d-target;','template<Direction dir>\nvoid visit','''    if(p.d!=D || p.e!=lastE || p.links!=Bn-1) return;
    require(sizeOf(m)==30*Bn+11*D-6*lastE,"exact class count");
    auto& t=counts[lastE][0];
    ++t.paths;
    t.special+=p.marked;
    cout<<"CANDIDATE "<<anchorId<<" "<<head;
    for(int dir:{Left,Right}) {
      cout<<" side "<<dir;
      for(auto [b,end]:tracePath[dir]) cout<<" "<<b<<":"<<end;
    }
    cout<<endl;
}

''')
rep('''        if (p.e+z.e <= lastE && p.d+z.d <= target+lastE)
            visit<dir>(s,m,{p.d+z.d,p.e+z.e,p.q+z.q,p.r+z.r,p.links,
                            p.marked || z.marked,p.has4},turn);''','''        if (p.e+z.e <= lastE && p.d+z.d <= D) {
            tracePath[dir].emplace_back(a.leaf,s);
            visit<dir>(s,m,{p.d+z.d,p.e+z.e,0,0,p.links,p.marked||z.marked,false},turn);
            tracePath[dir].pop_back();
        }''')
region('    int umin =','    if ((++calls','''    int rest=Bn-1-p.links;
    if(rest<0 || !possible[rest][D-p.d][lastE-p.e]) return;
    int least=score(D,lastE,Bn);
''')
region('    if (p.links == joins)','\n}\nvoid start','''    if (rest==0) return;
    ++p.links;
    for (int t : bridge[dir][s]) step<dir>(t,m,p,turn);
''')
region('    R=stoi(argv[2]);','    transitions();','''    D=stoi(argv[2]);
    lastE=firstE=stoi(argv[3]);
    Bn=stoi(argv[4]);
    target=D-lastE;
    require(D>=0 && D<=42 && lastE>=0 && lastE<=12 && Bn>=1 && Bn<=11 &&
            score(D,lastE,Bn)>0,"exact target range and anchor score");
''')
rep('            start(shapes[i]);','            anchorId=int(i); start(shapes[i]);')
Path('t3-exact.cpp').write_text(s)
PY
g++ -O3 -std=c++20 t3-exact.cpp -o t3-exact
./t3-exact bank2-zero 8 2 2 ctl.masks >ctl.out

fi
cd .
printf '%s  %s\n' 1da35ce19b0ec6954dbfcdd8a50d56fddbbaf397935d39048ab937301f44346e t3-exact.cpp 0c4d5bd588c4b0ac775ad90ec9ca8024f71a7b82b85469b70204550ba82df7cf bank12-zero|sha256sum -c
test "$(grep -c '^CANDIDATE ' ctl.out)" = 87


cat > ring-cover.inc <<'EOF'
using Dsu = array<int,31>;
struct Option { array<int,6> v; uint32_t bits; };
int root(const Dsu& p,int a) { while(p[a]!=a) a=p[a]; return a; }
bool addRing(Dsu& p,const Option& x) {
    array<int,6> roots;
    for(int i=0;i<6;++i) roots[i]=root(p,x.v[i]);
    for(int i=0;i<6;++i) for(int j=0;j<i;++j) if(roots[i]==roots[j]) return false;
    for(int i=1;i<6;++i) p[roots[i]]=roots[0];
    return true;
}
struct Cover {
    vector<Option> incident[30];
    bool search(Dsu p,uint32_t todo,int left) const {
        if(!left) return todo==0;
        if(!todo) return false;
        vector<pair<Dsu,uint32_t>> best;
        size_t n=8;
        for(uint32_t b=todo;b;b&=b-1) {
            int i=countr_zero(b);
            vector<pair<Dsu,uint32_t>> options;
            for(const auto& x:incident[i]) {
                Dsu q=p;
                if(addRing(q,x)) options.emplace_back(q,x.bits);
            }
            if(options.empty()) return false;
            if(options.size()<n) {
                n=options.size(); best=move(options);
                if(n==1) break;
            }
        }
        for(auto& [q,bits]:best)
            if(search(q,todo&~bits,left-1)) return true;
        return false;
    }
};
bool canCover(const Mask& m) {
    array<int,C> id{};
    vector<int> holes;
    for(int c=0;c<C;++c) if(!contains(m,c)) { holes.push_back(c); id[c]=int(holes.size()); }
    require(holes.size()==30,"target holes");
    Cover cv;
    for(size_t i=0;i<holes.size();++i) {
        for(auto& ring:through[holes[i]]) {
            Option x{}; int atRoot=0;
            for(int j=0;j<6;++j) {
                x.v[j]=id[ring[j]];
                if(x.v[j]) x.bits|=uint32_t(1)<<(x.v[j]-1);
                else ++atRoot;
            }
            if(atRoot<=1) cv.incident[i].push_back(x);
        }
        if(cv.incident[i].empty()) return false;
    }
    Dsu p; iota(p.begin(),p.end(),0);
    return cv.search(p,(uint32_t(1)<<30)-1,6);
}
void ringControl() {
    set<Ring> rings;
    for(const auto& v:through) for(auto r:v) rings.insert(r);
    require(rings.size()==840,"control rings");
    for(int i=0;i<64;++i) {
        Mask seen{}, missing{}; add(seen,(37*i)%C);
        for(int k=0;k<6;++k) {
            vector<Ring> v;
            for(auto r:rings) if(count_if(r.begin(),r.end(),[&](int c){return contains(seen,c);})==1) v.push_back(r);
            require(!v.empty(),"construct ring fixture");
            for(int c:v[(113*i+79*k)%v.size()]) if(!contains(seen,c)) {add(missing,c);add(seen,c);}
        }
        Mask m{};
        for(int c=0;c<C;++c) if(!contains(missing,c)) add(m,c);
        require(canCover(m),"constructed ring tree rejected");
    }
    cerr<<"64 ring-tree controls passed"<<endl;
}
EOF
python - <<'PY'
from pathlib import Path
s=Path('t3-exact.cpp').read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
rep('void accept(int head', '#include "ring-cover.inc"\nbool ringTarget=false;\nuint64_t covered=0,rejected=0;\nvoid accept(int head')
rep('    auto& t=counts[lastE][0];','    if(ringTarget && !canCover(m)) { ++rejected; return; }\n    if(ringTarget) ++covered;\n    auto& t=counts[lastE][0];')
rep('    transitions();','    transitions();\n    ringTarget=(D==42 && lastE==12 && Bn==10);\n    if(ringTarget) ringControl();')
rep('        begin=end;\n    }\n}', '        begin=end;\n    }\n    cerr<<"ring filter: "<<covered<<" accepted, "<<rejected<<" rejected"<<endl;\n}')
Path('nine-e12.cpp').write_text(s)
PY
g++ -O3 -std=c++20 nine-e12.cpp -o nine-e12
./nine-e12 bank2-zero 8 2 2 nine-ctl.masks >nine-ctl.out 2>nine-ctl.log
cmp ctl.out nine-ctl.out
sha256sum nine-e12.cpp ring-cover.inc

printf '%s  %s\n' 02495f43d52f2575f9fd5e1e3ae7d56591d55a6562834d9fea423c53a2ba2917 nine-e12.cpp 065c2ab28637a1350b600afe2d90d8a45c23eac0fab0dad1f683f5583c9c6b7d ring-cover.inc | sha256sum -c -
