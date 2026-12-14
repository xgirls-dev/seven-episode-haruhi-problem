#!/usr/bin/env bash
set -euo pipefail
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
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

python3 - <<'PY'
from pathlib import Path
p=Path('blocks-zero.cpp')
s=p.read_text()
def rep(a,b):
 global s
 assert s.count(a)==1,a
 s=s.replace(a,b)
rep('int maxDeficit;','int maxDeficit, qmax;\nuint64_t profile[43][21][7];')
rep('    const int limit = cap + 5;','    if(d>42) return;\n    const int limit = cap + 5;')
rep("        int u = d + 5 - length;","        int u = d + 5 - length;\n        if (u > 42) continue;")
rep("            bank << u << ' ' << x << ' ' << q << ' ' << r << ' ' << closure << ' ' << trace << '\\n';","            ++profile[u][x][q];")
rep("        // q is zero in the ten-join branch.","        if(q<qmax) extend(Q[s], 'q', m, u, x, q, b, r);")
rep('    bank.open(argv[2], ios::binary);','    qmax=stoi(argv[2]);\n    require(qmax>=0 && qmax<=6,"q limit");')
rep('    require(bool(bank), "cannot open output");','')
rep('    bank.close();','')
rep('    require(bool(bank), "could not write bank");','    for(int u=0;u<=42;++u) for(int e=0;e<=cap;++e) for(int q=0;q<=qmax;++q)\n        if(profile[u][e][q]) cout<<"P "<<u<<" "<<e<<" "<<q<<" "<<profile[u][e][q]<<endl;')
Path('qprofiles.cpp').write_text(s)
PY
g++ -O3 -std=c++20 qprofiles.cpp -o qprofiles
sha256sum qprofiles.cpp

./qprofiles 12 5 > profiles.out
python3 - <<'PY'
p = {}
for line in open('profiles.out'):
    if line.startswith('P '):
        d,e,q,n = map(int,line.split()[1:])
        p[d,e,q] = n
assert sum(p.values())==11004353-743
dp = {(0,0,0)}
for _ in range(9):
    dp = {(d+a,e+b,q+c) for d,e,q in dp for a,b,c in p
          if d+a<=42 and e+b<=12 and q+c<=5}
eligible = [k for k in sorted(p) if tuple(x-y for x,y in zip((42,12,5),k)) in dp]
assert sum(p[k] for k in eligible)==17936
print(len(eligible),'target profiles',flush=True)
with open('eligible.tsv','w') as out:
    for k in eligible:
        print(*k,file=out)
PY
python3 - <<'PY'
from pathlib import Path
s=Path('qprofiles.cpp').read_text().replace('int maxDeficit, qmax;','int maxDeficit, qmax;\nset<array<int,3>> eligible;')
s=s.replace('            ++profile[u][x][q];','            ++profile[u][x][q];\n            if (eligible.count({u,x,q})) cout<<"B "<<u<<" "<<x<<" "<<q<<" "<<trace<<endl;')
s=s.replace('    extend(0, 0, Mask{}, 0, 5, 0, 0, 0);','    ifstream filter("eligible.tsv");\n    int d,e,q; while(filter>>d>>e>>q) eligible.insert({d,e,q});\n    require(filter.eof(),"eligible profile file");\n    extend(0, 0, Mask{}, 0, 5, 0, 0, 0);')
Path('qbank.cpp').write_text(s)
PY
g++ -std=c++20 -O3 qbank.cpp -o qbank
./qbank 12 5 | awk '/^B / {print $2,$3,$4,$5}' >q5.bank
test "$(wc -l <q5.bank)" = 17936
echo '622b49312382e4c1d628b931198d945ef2fee368fae5b03dfd4736deeff9a4a0  q5.bank' | sha256sum -c -
cat > qforward.cpp <<'EOF'
#include "u24-geometry.hpp"
using namespace u24;
struct Block {int d,e,q; vector<int> moves;};
vector<Block> bs;
int D,E,Q,Bn,J[4][N];
bool ok[11][43][13][7];
uint64_t visits[11]{}, survivors=0;
vector<int> path;
map<array<int,4>,vector<int>> cache;
uint64_t raw=0;
int chase(int s,const Block& b,Mask& m) {
    if(contains(m,cls[s])) return -1;
    add(m,cls[s]);
    for(int v:b.moves) {
        s=J[v][s];
        if(v!=3) { if(contains(m,cls[s]))return -1; add(m,cls[s]); }
    }
    return s;
}
void go(int state,const Mask& used,int k,int d,int e,int q) {
    ++visits[k];
    if(!k) {
        require(d==0&&e==0&&q==0,"resource terminal");
        require(sizeOf(used)==30*Bn+11*D-6*E+5*Q,"class count");
        ++raw;
        if(D==42 && E==12 && Q==5 && Bn==10) {
        int hole=0;
        while(hole<C && contains(used,hole)) ++hole;
        require(hole<C && sizeOf(used)==715,"q5 complement");
        bool cover=false;
        for(const auto& ring : through[hole]){
            int holes=0; for(int c:ring) holes+=!contains(used,c);
            if(holes==5){cover=true;break;}
        }
        if(!cover) return;
        }
        ++survivors;cout<<"TRACE";
        for(int u:path) cout<<' '<<u;
        cout<<endl; return;
    }
    auto [it,fresh]=cache.try_emplace({k,d,e,q});
    if(fresh) for(int i=0;i<int(bs.size());++i) {
        const auto& b=bs[i];
        if(b.d<=d&&b.e<=e&&b.q<=q&&ok[k-1][d-b.d][e-b.e][q-b.q]) it->second.push_back(i);
    }
    for(int i:it->second) {
        const auto& b=bs[i];
        for(int next:bridge[Right][state]) {
            Mask carry=used;
            const int end=chase(next,b,carry);
            if(end<0)continue;
            path.push_back(i);go(end,carry,k-1,d-b.d,e-b.e,q-b.q);path.pop_back();
        }
    }
}
int main(int argc,char**argv) {
    require(argc==8,"bank D E Q Bn lo hi");
    D=stoi(argv[2]);E=stoi(argv[3]);Q=stoi(argv[4]);Bn=stoi(argv[5]);int lo=stoi(argv[6]),hi=stoi(argv[7]);
    require(D>=0&&D<=42&&E>=0&&E<=12&&Q>=0&&Q<=6&&Bn>=1&&Bn<=10,"resource range");
    geometry();
    map<State,int> index;
    for(int i=0;i<N;++i)index[states[i]]=i;
    for(int i=0;i<N;++i) { auto s=states[i];
      J[0][i]=O[Right][i];J[1][i]=A[Right][i];
      J[2][i]=index.at({s[2],s[3],s[4],s[5],s[1],s[6],s[0]});
      J[3][i]=index.at({s[1],s[2],s[3],s[4],s[5],s[6],s[0]});
      require(cls[J[3][i]]==cls[i],"q seam");
    }
    set<array<int,3>> profiles;
    ifstream f(argv[1]);int d,e,q;string s;
    while(f>>d>>e>>q>>s){
        Block b{d,e,q,{}};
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
        bs.push_back(b);profiles.insert({d,e,q});
    }
    require(f.eof()&&0<=lo&&lo<=hi&&hi<=int(bs.size()),"bank/range");
    ok[0][0][0][0]=true;
    for(int k=1;k<=Bn;++k)for(int d=0;d<=D;++d)for(int e=0;e<=E;++e)for(int q=0;q<=Q;++q)
        for(auto [a,b,c]:profiles) if(a<=d&&b<=e&&c<=q&&ok[k-1][d-a][e-b][q-c]) {ok[k][d][e][q]=true;break;}
    for(int i=lo;i<hi;++i) {
        const auto& b=bs[i];
        if(b.d>D||b.e>E||b.q>Q||!ok[Bn-1][D-b.d][E-b.e][Q-b.q])continue;
        Mask start{};const int end=chase(0,b,start);
        path.push_back(i);go(end,start,Bn-1,D-b.d,E-b.e,Q-b.q);path.pop_back();
    }
    cerr<<"raw "<<raw<<'\n';
    cerr<<"complete "<<lo<<" "<<hi<<" survivors "<<survivors<<" visits";
    for(int k=0;k<Bn;++k)cerr<<" "<<visits[k];
    cerr<<endl;
}
EOF
g++ -std=c++20 -O3 qforward.cpp -o qforward
g++ -std=c++20 -O3 blocks-zero.cpp -o blocks-zero
./blocks-zero 2 q0-control.raw
awk '{print $1,$2,$3,$6}' q0-control.raw >q0-control.bank
./qforward q0-control.bank 8 2 0 2 0 65 >q0-control.out
test "$(wc -l <q0-control.out)" = 87
./qprofiles 3 1 | awk '/^P / {print $2,$3,$4}' >eligible.tsv
./qbank 3 1 | awk '/^B / {print $2,$3,$4,$5}' >q-control.bank
./qforward q-control.bank 2 3 1 2 0 "$(wc -l <q-control.bank)" >q-control.out
python3 - <<'PY'
from collections import Counter
from itertools import product
base=tuple(range(7))
def cls(s):
    i=s.index(0)
    return s[i:]+s[:i]
def move(s,c):
    if c=='q': return s[1:]+s[:1]
    if c=='A': return s[2:6]+(s[1],s[0],s[6])
    if c=='B': return s[2:6]+(s[1],s[6],s[0])
    return s[1:6]+s[:1]+s[6:]
def chase(s,spell,used):
    used=set(used)
    if cls(s) in used: return
    used.add(cls(s))
    for c in spell:
        for op in 'O'*int(c) if c.isdigit() else c:
            s=move(s,op)
            if op=='q': continue
            if cls(s) in used: return
            used.add(cls(s))
    return s,used
def joins(s):
    for t in product(range(7),repeat=3):
        w=s[:6]+t
        if len(set(w[3:]))!=6 or len(set(w[1:7]))==6 or len(set(w[2:8]))==6: continue
        if w[1:4]==t or w[2:5]==t: continue
        yield w[3:]+(next(x for x in range(7) if x not in w[3:]),)
bank=[line.split() for line in open('q-control.bank')]
left=[(i,s) for i,(d,e,q,s) in enumerate(bank) if (d,e,q)==('0','0','0')]
right=[(i,s) for i,(d,e,q,s) in enumerate(bank) if (d,e,q)==('2','3','1')]
expected=Counter()
for a,b in ((left,right),(right,left)):
    for i,s in a:
        end,used=chase(base,s,set())
        for nxt in joins(end):
            for j,t in b:
                if chase(nxt,t,used): expected[i,j]+=1
actual=Counter(tuple(map(int,line.split()[1:])) for line in open('q-control.out'))
assert expected and actual==expected, (expected,actual)
print('Independent q-bearing control:',sum(actual.values()),'paths')
PY

./qforward q5.bank 42 12 5 10 0 17936 >q5-target.out 2>q5-target.log
test ! -s q5-target.out
cat q5-target.log
grep -Fx 'raw 0' q5-target.log
grep -Fx 'complete 0 17936 survivors 0 visits 0 6952 128712 481665 1413169 2462061 2379753 1029444 215798 17936' q5-target.log
