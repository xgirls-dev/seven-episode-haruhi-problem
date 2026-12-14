#!/usr/bin/env bash
set -euo pipefail
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
python3 - "$here" <<'PY'
import sys
from pathlib import Path
p=Path(sys.argv[1])
rows=[list(map(int,l.split())) for l in (p/'ledger.tsv').read_text().splitlines()]
shards=[list(map(int,l.split())) for l in (p/'shards.tsv').read_text().splitlines()]
end=0
for a,b,*v in rows:
    assert a==end and a<b and len(v)==10 and v[0]==0 and v[-1]==b-a
    end=b
assert end==130568
assert all(len(s)==14 and s[4]==0 and s[-1]==1 for s in shards)
for a,plan,weight in [(93763,{b:1 for b in range(8)},1),(121748,{0:1,2:1,3:16,4:16},2)]:
    subset=[s for s in shards if s[0]==a]
    assert sorted(tuple(s[1:4]) for s in subset)==[(b,m,r) for b,m in plan.items() for r in range(m)]
    expected=[weight*sum(s[4+j] for s in subset) for j in range(9)]+[1]
    assert [v for lo,hi,*v in rows if (lo,hi)==(a,a+1)]==[expected]
assert {s[0] for s in shards}=={93763,121748}
print(f'Ledger: {len(rows)} intervals, {len(shards)} split jobs, all {end} starts')
PY
if [[ ${1:-} == --audit ]]; then exit 0; fi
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

./qprofiles 12 4 > profiles.out
python3 - <<'PY'
p = {}
for line in open('profiles.out'):
    if line.startswith('P '):
        d,e,q,n = map(int,line.split()[1:])
        p[d,e,q] = n
assert sum(p.values())==11004353-743-11964
dp = {(0,0,0)}
for _ in range(9):
    dp = {(d+a,e+b,q+c) for d,e,q in dp for a,b,c in p
          if d+a<=42 and e+b<=12 and q+c<=4}
eligible = [k for k in sorted(p) if tuple(x-y for x,y in zip((42,12,4),k)) in dp]
assert sum(p[k] for k in eligible)==130568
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
./qbank 12 4 | awk '/^B / {print $2,$3,$4,$5}' >q4.bank
test "$(wc -l <q4.bank)" = 130568
echo 'a2584016477976089c128ad525f8cfc786fb46f5fcbb36f1cf61d730fba313bb  q4.bank' | sha256sum -c -
cat > qforward.cpp <<'EOF'
#include "u24-geometry.hpp"
using namespace u24;
struct Block {int d,e,q; vector<int> moves; Mask normal{};};
vector<Block> bs;
int D,E,Q,Bn,J[4][N],firstBridge=-1,rootMod=1,rootResidue=0;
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
bool ringCover(const Mask& used) {
        int hole=0;
        while(hole<C && contains(used,hole)) ++hole;
        require(hole<C && sizeOf(used)==710,"q4 complement");
        bool cover=false;
        for(const auto& a : through[hole]){
            Mask filled=used;
            int ah=0; for(int c:a) {ah+=contains(used,c);add(filled,c);}
            if(ah>1) continue;
            int other=0; while(other<C && contains(filled,other)) ++other;
            require(other<C,"one ring cannot fill ten holes");
            for(const auto& b : through[other]){
                int bh=0,newholes=0;
                for(int c:b){ bh+=contains(used,c); newholes+=!contains(filled,c); }
                if(bh<=1 && ah+bh>=1 && 6-ah+newholes==10){cover=true;break;}
            }
            if(cover) break;
        }
        return cover;
}
void checkRingFixtures() {
    const int fixtures[3][10]={{1,3,4,5,18,19,96,97,600,601},{0,1,3,4,6,18,48,96,360,600},{1,7,20,50,92,100,280,512,640,719}};
    for(int i=0;i<3;++i){
        Mask used{};
        for(int c=0;c<C;++c)if(find(begin(fixtures[i]),end(fixtures[i]),c)==end(fixtures[i])) add(used,c);
        require(ringCover(used)==(i!=2),"ring fixture mismatch");
    }
    cerr<<"ring controls: two positive, one negative\n";
}
void go(int state,const Mask& used,int k,int d,int e,int q) {
    ++visits[k];
    if(!k) {
        require(d==0&&e==0&&q==0,"resource terminal");
        require(sizeOf(used)==30*Bn+11*D-6*E+5*Q,"class count");
        ++raw;
        if(!ringCover(used)) return;
        ++survivors;cout<<"TRACE";
        for(int u:path) cout<<' '<<u;
        cout<<endl; return;
    }
    auto [it,fresh]=cache.try_emplace({k,d,e,q});
    if(fresh) for(int i=0;i<int(bs.size());++i) {
        const auto& b=bs[i];
        if(b.d<=d&&b.e<=e&&b.q<=q&&ok[k-1][d-b.d][e-b.e][q-b.q]) it->second.push_back(i);
    }
    if(it->second.size()>=128) {
        for(int bn=0;bn<8;++bn) {
            if(k==Bn-1 && firstBridge>=0 && bn!=firstBridge) continue;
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
                if(k==Bn-1 && i%rootMod!=rootResidue) continue;
                const auto& b=bs[i];
                if(!disjoint(rel,b.normal)) continue;
                Mask carry=used;
                int end=chase(next,b,carry);
                require(end>=0,"normalized collision test mismatch");
                path.push_back(i);go(end,carry,k-1,d-b.d,e-b.e,q-b.q);path.pop_back();
            }
        }
        return;
    }
    for(int i:it->second) {
        if(k==Bn-1 && i%rootMod!=rootResidue) continue;
        const auto& b=bs[i];
        for(int bn=0;bn<8;++bn) {
            if(k==Bn-1 && firstBridge>=0 && bn!=firstBridge) continue;
            const int next=bridge[Right][state][bn];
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
    if(const char* v=getenv("FIRST_BRIDGE")) {
        firstBridge=stoi(v);
        require(firstBridge>=0 && firstBridge<8 && hi==lo+1 && Bn>1,"split first bridge");
    }
    if(const char* v=getenv("ROOT_MOD")) {
        rootMod=stoi(v);
        const char* r=getenv("ROOT_RESIDUE");
        require(r!=nullptr && firstBridge>=0,"root residue requires bridge");
        rootResidue=stoi(r);
        require(rootMod>=1 && rootResidue>=0 && rootResidue<rootMod,"root residue range");
    }
    require(D>=0&&D<=42&&E>=0&&E<=12&&Q>=0&&Q<=6&&Bn>=1&&Bn<=10,"resource range");
    geometry();
    checkRingFixtures();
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
        b.normal=m;
        bs.push_back(b);profiles.insert({d,e,q});
    }
    require(f.eof()&&0<=lo&&lo<=hi&&hi<=int(bs.size()),"bank/range");
    ok[0][0][0][0]=true;
    for(int k=1;k<=Bn;++k)for(int d=0;d<=D;++d)for(int e=0;e<=E;++e)for(int q=0;q<=Q;++q)
        for(auto [a,b,c]:profiles) if(a<=d&&b<=e&&c<=q&&ok[k-1][d-a][e-b][q-c]) {ok[k][d][e][q]=true;break;}
    for(int i=lo;i<hi;++i) {
        if(i<lo+30) cerr<<"start "<<i<<'\n';
        const auto& b=bs[i];
        if(b.d>D||b.e>E||b.q>Q||!ok[Bn-1][D-b.d][E-b.e][Q-b.q])continue;
        Mask start{};const int end=chase(0,b,start);
        if(i==121748) {
            array<Mask,8> relabeled{};
            for(int j=0;j<8;++j) for(int c=0;c<C;++c)
                if(contains(start,c)) add(relabeled[j],normalize[bridge[Right][end][j]][c]);
            require(relabeled[0]==relabeled[1] && relabeled[2]==relabeled[5] &&
                    relabeled[3]==relabeled[6] && relabeled[4]==relabeled[7],"bridge symmetry");
            cerr<<"checked symmetry 0~1 2~5 3~6 4~7\n";
        }
        path.push_back(i);go(end,start,Bn-1,D-b.d,E-b.e,Q-b.q);path.pop_back();
        if(i<lo+30 || (i+1)%25==0) {
            cerr<<"prefix "<<i+1<<" raw "<<raw<<" survivor "<<survivors<<" visits";
            for(int k=0;k<Bn;++k) cerr<<" "<<visits[k];
            cerr<<'\n';
        }
    }
    cerr<<"root residue "<<rootResidue<<"/"<<rootMod<<'\n';
    cerr<<"first bridge "<<firstBridge<<'\n';
    cerr<<"raw "<<raw<<'\n';
    cerr<<"complete "<<lo<<" "<<hi<<" survivors "<<survivors<<" visits";
    for(int k=0;k<Bn;++k)cerr<<" "<<visits[k];
    cerr<<endl;
}
EOF
g++ -std=c++20 -O3 qforward.cpp -o qforward
check() {
    local lo=$1 hi=$2 expected=$3
    shift 3
    "$@" ./qforward q4.bank 42 12 4 10 "$lo" "$hi" >trace.out 2>stats.out
    test ! -s trace.out
    grep -Fxq 'raw 0' stats.out
    grep -Fx "complete $lo $hi survivors 0 visits $expected" stats.out
}
shard() {
    local a=$1 bridge=$2 modulus=$3 residue=$4
    shift 4
    check "$a" "$((a+1))" "$*" env FIRST_BRIDGE="$bridge" ROOT_MOD="$modulus" ROOT_RESIDUE="$residue"
    grep -Fxq "first bridge $bridge" stats.out
    grep -Fxq "root residue $residue/$modulus" stats.out
    if [[ $a == 121748 ]]; then grep -Fxq 'checked symmetry 0~1 2~5 3~6 4~7' stats.out; fi
}
row() {
    local lo=$1 hi=$2
    shift 2
    if [[ $lo == 93763 || $lo == 121748 ]]; then
        while read -r a rest; do
            if [[ $lo == "$a" ]]; then shard "$a" $rest; fi
        done < "$here/shards.tsv"
    else
        check "$lo" "$hi" "$*" env -u FIRST_BRIDGE -u ROOT_MOD -u ROOT_RESIDUE
    fi
}
case "${1:-}" in
    --smoke)
        read -r first < "$here/ledger.tsv"
        row $first
        control=$(awk '$1==121748 && $2==3 && $4==0' "$here/shards.tsv")
        shard $control
        quiet=$(awk '$1==121748 && $2==4 && $4==15' "$here/shards.tsv")
        shard $quiet
        ;;
    --row) line=$(sed -n "${2:?row number}p" "$here/ledger.tsv"); test -n "$line"; row $line ;;
    "") while read -r line; do row $line; done < "$here/ledger.tsv" ;;
    *) echo 'usage: verify.sh [--audit | --smoke | --row N]' >&2; exit 2 ;;
esac
