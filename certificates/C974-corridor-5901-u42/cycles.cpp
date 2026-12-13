// Remaining cases at total excess six through nine.
// A single cycle of cost >= 6, or a single unit of incidence rank.
#include "u24-geometry.hpp"
using namespace u24;

namespace {
constexpr int Limit = 41;
using Masks = set<Mask>;
Masks paths[Limit+1][6][2]; // deficit, block excess, repeated slot
// Ordinary/q, A/B closure, or long closure. The second index is cost minus six.
Masks cycles[3][6][Limit+1];
uint64_t visits[2];
vector<Mask> rings, rotors;
int B[N], Q[N];

struct Shape {
    int d, e, q, tail;
    Mask m;
};
vector<Shape> pieces[N];
int overlap(const Mask& a, const Mask& b) {
    int k = 0;
    for (int i = 0; i < 12 && k < 3; ++i) k += popcount(a[i] & b[i]);
    return k;
}
void setup(const string& file) {
    geometry();
    map<State,int> index;
    for (int i = 0; i < N; ++i) index[states[i]] = i;
    Masks one, five;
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
            if (!j) one.insert(m);
            t = A[Right][t];
        }
        require(t == i && sizeOf(m) == 30, "rotor");
        five.insert(m);
    }
    require(one.size() == 840 && five.size() == 504, "cycles");
    rings.assign(one.begin(),one.end());
    rotors.assign(five.begin(),five.end());
    // Only all-full or one length-four strand is affordable in O/q cycles.
    // Put the short strand first if present. Walk full strands until a
    // literal return or a repeated slot. On the closing q, only the
    // original starting slot may be shared with the last strand.
    for (int d : {0,1}) {
        int t = 0;
        Mask m{};
        add(m,cls[0]);
        for (int j = 0; ; ++j) {
            int len = j ? 5 : 5-d;
            bool repeated = false;
            for (int k = 0; k < len; ++k) {
                t = O[Right][t];
                if (contains(m,cls[t]) && !(k == len-1 && Q[t] == 0)) repeated = true;
                add(m,cls[t]);
            }
            if (repeated) break;
            t = Q[t];
            if (t == 0) {
                cycles[0][2*d][d].insert(m);
                break;
            }
        }
    }
    require(cycles[0][0][0].size()==1 && sizeOf(*cycles[0][0][0].begin())==10 &&
            cycles[0][2][1].empty(), "O/q closures");

    ifstream in(file);
    string word;
    int d,e,q,r,c, n=0, closed=0;
    while (in >> d >> e >> q >> r >> c >> word) {
        if (e > 5 && (!c || e > 10)) continue;
        require(!r && d <= Limit, "block");
        int count = e <= 5 ? N : 1;
        for (int i = 0; i < count; ++i) {
            int t = i;
            Mask m{};
            add(m,cls[i]);
            for (char ch : word) {
                if (ch >= '0' && ch <= '5') {
                    for (int j = 0; j < ch-'0'; ++j) {
                        t = O[Right][t];
                        add(m,cls[t]);
                    }
                } else {
                    t = ch == 'A' ? A[Right][t] : ch == 'B' ? B[t] : Q[t];
                    add(m,cls[t]);
                }
            }
            require(sizeOf(m) == 30 + 11*d - 6*e + 5*q, "block size");
            if (e <= 5) pieces[i].push_back({d,e,q,t,m});
            if (i == 0 && c) {
                require(A[Right][t] == 0 || B[t] == 0, "closure");
                if (e >= 5) {
                    ++closed;
                    cycles[1][e-5][d].insert(m);
                } else require(word == "5A5A5A5A5", "nonrotor");
            }
        }
        n += e<=5;
    }
    require(in.eof() && n == 3046 && closed == 68,"low bank");
    for (auto& v : pieces)
        stable_sort(v.begin(),v.end(),[](auto& x, auto& y){return x.e<y.e;});
}

void extendCycles(int t,int d,int e,int q,int n,const Mask& m) {
    // Each closed T3 chain charges one join per block. This cap
    // allows any candidate cycle with R855,U41,S>=1.
    if (q+6*n>54) return;
    if ((++visits[0] & ((1u<<24)-1))==0) cerr<<"cycle prefixes "<<visits[0]<<endl;
    for(int v:bridge[Right][t]) {
        if(!v) cycles[2][e][d].insert(m);
        if(q+6*(n+1)>54 || contains(m,cls[v])) continue;
        for(const auto& z:pieces[v]) {
            if(e+z.e>5) break;
            if(d+z.d>Limit || !disjoint(m,z.m)) continue;
            extendCycles(z.tail,d+z.d,e+z.e,q+z.q,n+1,mergeMasks(m,z.m));
        }
    }
}
void dumpCycles() {
    for(const auto& z:pieces[0]) extendCycles(z.tail,z.d,z.e,z.q,1,z.m);
    cerr<<"cycle total prefixes "<<visits[0]<<endl;
    for(int family=0;family<3;++family) for(int ec=0;ec<=5;++ec) for(int d=0;d<=Limit;++d)
        for (const auto& m:cycles[family][ec][d]) {
            const int size=sizeOf(m);
            const int charge=size-11*d+6*ec;
            require(charge>=0 && charge%5==0,"cycle resource invariant");
            cout<<family<<' '<<ec<<' '<<d<<' '<<size<<' '<<charge/5<<' '<<hex<<m.back();
            for(int j=10;j>=0;--j) cout<<setw(16)<<setfill('0')<<m[j];
            cout<<dec<<'\n';
        }
}
// All relabellings of a closed support are allowed. The literal closure
// was checked before forgetting the phases. Equal supports are equivalent
// for a coverage test at fixed deficit and cost.
vector<Mask> orbit(const Masks& input) {
    Masks seen;
    for (const auto& m : input) {
        if (seen.count(m)) continue;
        vector<int> ids;
        for (int c = 0; c < C; ++c) if (contains(m,c)) ids.push_back(c);
        for (int s = 0; s < N; ++s) {
            Mask z{};
            for (int i : ids) add(z,normalize[s][i]);
            seen.insert(z);
        }
    }
    return vector<Mask>(seen.begin(),seen.end());
}
Mask missing(const Mask& m) {
    Mask x{};
    for (int i=0;i<12;++i) x[i]=~m[i];
    x[11]&=65535;
    return x;
}
bool includesAll(const Mask& x,const Mask& sub) {
    for (int i=0; i<12; ++i) if (sub[i] & ~x[i]) return false;
    return true;
}
struct Count { uint64_t tests{}, fits{}, supported{}, connected{}; };
Count report[5][6][5]; // R-854, excess-6, cycle family or rank case

// One unit of rank beyond an incidence tree. If it is already used
// by the path, no other double contact is possible.
void rankCase(const Mask& m, int k, bool repeated, Count& c) {
    int gap = 720-sizeOf(m)-29*k+int(!repeated);
    require(gap%5==0,"rank incidence");
    if (gap < 0) return;
    ++c.tests;
    Mask u = m;
    vector<const Mask*> twice;
    auto use = [&](const vector<Mask>& pack){
        for (auto& x : pack) {
            int n = overlap(x,m);
            if (n <= 1) u = mergeMasks(u,x);
            else if (n == 2 && !repeated) twice.push_back(&x);
        }
    };
    if (gap) use(rings);
    if (k) use(rotors);
    Mask need = missing(u);
    if (sizeOf(need)==0) ++c.fits;
    if (sizeOf(need)==0 || any_of(twice.begin(),twice.end(),[&](auto x) {
        return includesAll(*x,need);
    })) {
        ++c.supported; ++c.connected;
        cout<<"rank "<<k<<" "<<repeated<<" "<<hex<<m.back();
        for (int j=10;j>=0;--j) cout<<setw(16)<<setfill('0')<<m[j];
        cout<<dec<<endl;
    }
}

// Z is the fixed exceptional cycle. Its support must contain everything
// that cannot be reached by rings/rotors eligible against the path alone.
// A tree can contain at most one common class of the path and the cycle.
using Groups = map<int,vector<Mask>>;
void pairs(const Mask& p,const Groups& groups,int k,Count& c) {
    Mask u = p;
    vector<const Mask*> usable;
    auto use = [&](const vector<Mask>& pack){
        for (auto& x : pack) if (overlap(x,p)<=1) {
            u = mergeMasks(u,x);
            usable.push_back(&x);
        }
    };
    use(rings);
    if (k) use(rotors);
    Mask need = missing(u);
    int free = 720-sizeOf(p)-29*k+1;
    int lack = sizeOf(need);
    for (const auto& [nz,zs] : groups) {
        if (nz > free) continue;
        require((free-nz)%5==0,"pair incidence");
        c.tests += zs.size();
        if (lack > nz) continue;
        for (const auto& z : zs) {
            if (!includesAll(z,need)) continue;
            int touch = overlap(p,z);
            if (touch > 1) continue;
            ++c.fits;
            auto both = mergeMasks(p,z), cover = both;
            for (auto x : usable) if (overlap(touch ? both : z,*x) <= 1)
                cover = mergeMasks(cover,*x);
            if (sizeOf(cover)!=720) continue;
            ++c.supported;
            // Even the graph containing ALL individually eligible cycles
            // must be connected once each fixed support is contracted.
            Mask reachable = p;
            for (;;) {
                auto before = reachable;
                if (!disjoint(reachable,z)) reachable = mergeMasks(reachable,z);
                for (auto x : usable)
                    if (overlap(touch ? both : z,*x) <= 1 && !disjoint(reachable,*x))
                        reachable=mergeMasks(reachable,*x);
                if (reachable == before) break;
            }
            cout << "pair " << k << ' ' << sizeOf(reachable);
            for (const auto* part : {&p, &z}) {
                cout << ' ' << hex << part->back();
                for (int j = 10; j >= 0; --j)
                    cout << setfill('0') << setw(16) << (*part)[j];
                cout << dec;
            }
            cout << '\n';
            if (sizeOf(reachable)==720) ++c.connected;
        }
    }
}
void check(int firstR,int lastR) {
    for (int i=0;i<3;++i) for (int ec=0;ec<=5;++ec) for (int d=0;d<=Limit;++d) {
        if (cycles[i][ec][d].empty()) continue;
        Groups groups;
        for (int R=firstR;R<=lastR;++R) for (int a=5;a<=5;++a) {
            int u = 4305-5*R + 6+a;
            if (u<d || u>Limit) continue;
            for (int e=0;e+ec<=a;++e) {
                auto& ps = paths[u-d][e][0];
                if (ps.empty()) continue;
                if (groups.empty())
                    for (auto& z : orbit(cycles[i][ec][d])) groups[sizeOf(z)].push_back(z);
                int k=a-e-ec;
                for (auto& p : ps) pairs(p,groups,k,report[R-854][a][i]);
            }
        }
        if (!groups.empty()) cerr << "cycle "<<i<<" cost "<<ec+6<<" d "<<d<<endl;
    }
    for (int R=firstR; R<=lastR; ++R) for (int a=5;a<=5;++a) {
        int u=4305-5*R+6+a;
        require(u<=Limit,"deficit range");
        for (int b=0;b<=a;++b) for (int r=0;r<=1;++r)
            for (const auto& m : paths[u][b][r]) rankCase(m,a-b,r,report[R-854][a][3+r]);
        for (int i=0;i<5;++i) {
            auto& c=report[R-854][a][i];
            cout<<R<<' '<<u<<' '<<i<<' '<<c.tests<<' '<<c.fits<<' '<<c.supported<<' '<<c.connected<<endl;
        }
    }
}
}
int main(int argc,char**argv) {
    if(argc!=4) return 2;
    int first=stoi(argv[2]),last=stoi(argv[3]);
    require(first==855 && last==855,"scope R=855, E=11");
    setup(argv[1]);
    cerr<<"setup complete"<<endl;
    dumpCycles();
}
