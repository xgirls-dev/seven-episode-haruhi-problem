// Anchor at the last minimum of cumulative score.
#include "u24-geometry.hpp"
#include <mutex>
#include <unordered_set>
using namespace u24;

constexpr int U = 24, L = 9, MaxJ = 16;
constexpr int weight(int d, int l) { return d + 2*l; }
// Weight orders the cache only. Score anchors the search. The full
// score is strictly positive for any allowable number of chains.
constexpr int score(int d, int l, int n) { return 5*d - 6*l - 2*n; }
static_assert(score(U, L, MaxJ+1) > 0);

struct Shape {
    int d, l, w;
    string word;
    string moves[2];
};
struct Piece {
    Mask m{};
    int end;
};
vector<Shape> shapes;
vector<Piece> small[2];
int stride = 0;

Piece spell(int direction, int start, const Shape& z) {
    Piece p;
    int s = start;
    add(p.m, cls[s]);
    int n = int(z.word.size());
    for (int k = 0; k < n; ++k) {
        if (k) {
            s = A[direction][s];
            add(p.m, cls[s]);
        }
        int count = z.word[direction == Right ? k : n-1-k] - '0';
        while (count--) {
            s = O[direction][s];
            add(p.m, cls[s]);
        }
    }
    p.end = s;
    return p;
}

int need[U+1][L+1];
struct Option { int i, minimum; };

// A compressed tree of all affordable O/A spellings, read from the
// relevant end. Test a shared prefix just once, stopping at the first
// occupied class. Each node can terminate one shape and have two children.
struct Node {
    int representative, child[2];
    int length, minimum, terminal;
};
vector<Node> tree{{}};
int roots[2][U+1][L+1];
int buildTree(int dir, const vector<Option>& order, int lo, int hi, int offset) {
    if (lo == hi) return 0;
    auto steps = [&](int j) -> const string& { return shapes[order[j].i].moves[dir]; };
    int end = offset, shortest = MaxJ+1;
    while (end < int(steps(lo).size()) && steps(lo)[end] == steps(hi-1)[end]) ++end;
    for (int j = lo; j < hi; ++j) shortest = min(shortest, order[j].minimum);
    Node v{order[lo].i, {}, end, shortest, MaxJ+1};
    if (end == int(steps(lo).size())) v.terminal = order[lo++].minimum;
    int mid = lo;
    while (mid < hi && steps(mid)[end] == 'A') ++mid;
    v.child[0] = buildTree(dir, order, lo, mid, end);
    v.child[1] = buildTree(dir, order, mid, hi, end);
    tree.push_back(v);
    return int(tree.size())-1;
}

void prepare(const string& bank) {
    ifstream file(bank);
    int d,l;
    string word;
    while (file >> d >> l >> word) {
        require(d >= 0 && d <= U && l >= 0 && l <= L, "budget");
        int actual = 0;
        for (char c : word) {
            require(c >= '0' && c <= '5', "strand");
            actual += '5'-c;
        }
        require(actual == d && int(word.size()) == 5+2*d-l, "weight");
        Shape z{d, l, weight(d,l), word, {}};
        for (int k = 0; k < int(word.size()); ++k) {
            if (k) z.moves[Right] += 'A';
            z.moves[Right].append(word[k]-'0','O');
        }
        z.moves[Left] = string(z.moves[Right].rbegin(), z.moves[Right].rend());
        Piece p = spell(Right, 0, z);
        Piece q = spell(Left, p.end, z);
        require(sizeOf(p.m) == 30+11*d-6*l && p.m == q.m && q.end == 0, "spelling");
        shapes.push_back(z);
    }
    require(file.eof() && shapes.size() == 43779, "bank");
    stable_sort(shapes.begin(), shapes.end(), [](auto& a, auto& b){ return a.w < b.w; });
    while (stride < int(shapes.size()) && shapes[stride].w <= 12) ++stride;
    for (int dir : {Left, Right}) {
        small[dir].resize(N*stride);
        for (int s = 0; s < N; ++s)
            for (int i = 0; i < stride; ++i)
                small[dir][s*stride+i] = spell(dir, s, shapes[i]);
    }
    // need[x][y] is the minimum number of remaining chains if
    // geometry is ignored. Every tree terminal includes one more.
    for (int x = 0; x <= U; ++x) for (int y = 0; y <= L; ++y) {
        int& v = need[x][y];
        v = x || y ? MaxJ+1 : 0;
        for (const auto& z : shapes)
            if (z.d <= x && z.l <= y && z.w)
                v = min(v, 1 + need[x-z.d][y-z.l]);
        for (int dir : {Left,Right}) {
            vector<Option> out;
            for (int i = 0; i < int(shapes.size()); ++i) {
                const auto& z = shapes[i];
                if (z.d > x || z.l > y) continue;
                int m = need[x-z.d][y-z.l];
                if (m < MaxJ) out.push_back({i, 1+m});
            }
            sort(out.begin(), out.end(), [dir](auto& x, auto& y){
                return shapes[x.i].moves[dir] < shapes[y.i].moves[dir];
            });
            roots[dir][x][y] = buildTree(dir, out, 0, int(out.size()), 0);
        }
    }
}

int low, high;
mutex logLock;
struct MaskHash {
    size_t operator()(const Mask& m) const {
        size_t h = 0;
        for (auto v : m) h = (h ^ v) * 1099511628211ULL;
        return h;
    }
};
using Masks = unordered_set<Mask, MaskHash>; // equality uses all 720 bits
struct Endpoint { int s, d; };
struct Census {
    uint64_t calls[MaxJ+1]{}, all[MaxJ+1]{}, ordered[MaxJ+1]{};
    uint64_t visits = 0;
    Masks results[MaxJ+1];
    int task = -1, lastTurn = 0;

    void accept(int depth, Endpoint first, Endpoint last, const Mask& mask) {
        ++all[depth];
        if (first.d > last.d) return;
        ++ordered[depth];
        Mask m{};
        for (int i = 0; i < 12; ++i) {
            for (uint64_t bits = mask[i]; bits; bits &= bits-1)
                add(m, normalize[first.s][64*i+countr_zero(bits)]);
        }
        require(sizeOf(m) == 240+30*depth, "exact path cardinality");
        results[depth].insert(m);
    }

    template<Direction dir>
    void visit(int index, int offset, int t, int s, int depth, int d, int l,
               Endpoint first, Endpoint last, const Mask& mask) {
        const auto& v = tree[index];
        if (v.minimum > high-depth) return;
        int i = v.representative;
        const auto& z = shapes[i];
        bool terminal = v.terminal <= high-depth;
        if (!v.child[0] && !v.child[1] && i < stride) {
            if (!disjoint(mask,small[dir][t*stride+i].m)) return;
        } else {
            const auto& moves = z.moves[dir];
            for (int k = offset; k < v.length; ++k) {
                s = moves[k] == 'O' ? O[dir][s] : A[dir][s];
                if (contains(mask,cls[s])) return;
            }
        }
        // To the right the anchor is a strict minimum. To the
        // left a tie with it is allowed. A recursive right call
        // starts no left branch until it has chosen its own turn.
        if (terminal && (dir == Right ?
                score(U-d+z.d,L-l+z.l,depth+2) > 0 :
                score(U-d+z.d,L-l+z.l,depth+2) <= lastTurn)) {
            const auto& p = i < stride ? small[dir][t*stride+i] : spell(dir,t,z);
            Endpoint next{p.end,z.d};
            extend<dir>(depth+1, d-z.d, l-z.l, dir == Left ? next : first,
                        dir == Right ? next : last, mergeMasks(mask,p.m));
        }
        for (int x : v.child) if (x)
            visit<dir>(x, v.length, t, s, depth, d, l, first, last, mask);
    }

    template<Direction dir>
    void extend(int depth, int d, int l, Endpoint first, Endpoint last, const Mask& mask) {
        ++calls[depth];
        if ((++visits & ((1u<<26)-1)) == 0) {
            lock_guard<mutex> lock(logLock);
            cerr << "worker visits " << visits << " at chain " << task << endl;
        }
        if constexpr (dir == Right) {
            // A turn fixes the original right endpoint. Left prefixes
            // must have nonpositive score. Check even the most generous
            // number of remaining slots before making the turn.

            if (score(d,l,high-depth) <= 0) {
                lastTurn = score(U-d,L-l,depth+1);
                extend<Left>(depth, d, l, first, last, mask);
            }
        } else if (!d && !l && depth >= low)
            accept(depth, first, last, mask);
        if (depth == high) return;
        int root = roots[dir][d][l];
        if (!root || tree[root].minimum > high-depth) return;
        int s = dir == Left ? first.s : last.s;
        for (int t : bridge[dir][s]) {
            if (contains(mask, cls[t])) continue;
            visit<dir>(root,0,t,t,depth,d,l,first,last,mask);
        }
    }
    void start(const Shape& z) {
        if (score(z.d,z.l,1) <= 0 || need[U-z.d][L-z.l] > high) return;
        Piece p = spell(Right, 0, z);
        extend<Right>(0, U-z.d, L-z.l, {0,z.d}, {p.end,z.d}, p.m);
    }
};

bool supported(const Mask& m) {
    for (int c = 0; c < C; ++c) {
        if (contains(m,c)) continue;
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
void writeMask(ostream& out, int depth, const Mask& m) {
    out << "0:0:" << depth << ':' << hex << m.back();
    for (int i = 10; i >= 0; --i) out << setw(16) << setfill('0') << m[i];
    out << dec << '\n';
}
int main(int argc, char** argv) {
    if (argc != 6) {
        cerr << "usage: slope K0.bank min-joins max-joins workers supported.paths\n";
        return 2;
    }
    low = stoi(argv[2]);
    high = stoi(argv[3]);
    int workers = stoi(argv[4]);
    require(0 <= low && low <= high && high <= MaxJ && workers > 0 && workers <= 32, "range");
    auto start = chrono::steady_clock::now();
    geometry();
    prepare(argv[1]);
    vector<Census> jobs(workers);
    vector<thread> pool;
    atomic<int> next{0};
    for (auto& job : jobs) pool.emplace_back([&job, &next] {
        for (;;) {
            int i = next++;
            if (i >= int(shapes.size())) break;
            job.task = i;
            job.start(shapes[i]);
            if (i < 25 || i % 1000 == 0) {
                lock_guard<mutex> lock(logLock);
                cerr << "finished chain " << i << " worker visits " << job.visits << endl;
            }
        }
    });
    for (auto& t : pool) t.join();
    ofstream output(argv[5], ios::binary);
    cout << "joins visits directed canonical distinct supported\n";
    for (int k = low; k <= high; ++k) {
        uint64_t calls = 0, all = 0, ordered = 0, passed = 0;
        Masks masks;
        for (auto& job : jobs) {
            calls += job.calls[k];
            all += job.all[k];
            ordered += job.ordered[k];
            masks.merge(job.results[k]);
            Masks().swap(job.results[k]);
        }
        vector<Mask> filtered;
        for (auto& m : masks) if (supported(m)) filtered.push_back(m);
        sort(filtered.begin(), filtered.end());
        for (auto& m : filtered) {
            writeMask(output, k, m);
            ++passed;
        }
        cout << k << ' ' << calls << ' ' << all << ' ' << ordered << ' '
             << masks.size() << ' ' << passed << endl;
    }
    output.close();
    require(bool(output), "could not write support");
    cerr << chrono::duration<double>(chrono::steady_clock::now()-start).count() << " seconds\n";
}
