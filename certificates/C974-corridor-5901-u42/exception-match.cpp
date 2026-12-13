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
Mask parseMask(const string& h) {
    Mask m{};
    int end=int(h.size());
    for(int w=0;end>0 && w<12;++w) {
        const int start=max(0,end-16);
        m[w]=stoull(h.substr(start,end-start),nullptr,16);
        end=start;
    }
    require(end==0 && m.back()<=65535,"mask field");
    return m;
}
}
int main(int argc,char** argv) {
    require(argc==3,"cycle bank and path group directory");
    setup("");
    map<array<int,4>,Masks> profiles;
    {
        ifstream in(argv[1]);
        int family,ec,d,size,charge; string value;
        while(in>>family>>ec>>d>>size>>charge>>value) {
            if(family!=2) continue;
            auto m=parseMask(value);
            require(sizeOf(m)==size,"cycle bank size");
            profiles[{41-d,5-ec,charge,size}].insert(m);
        }
        require(in.eof(),"cycle input");
    }
    for(const auto& [key,cycles]:profiles) {
        const auto [dp,e,charge,zSize]=key;
        const string name=string(argv[2])+ "/exception-t3-"+to_string(dp)+"-"+
            to_string(e)+"-"+to_string(charge)+"-"+to_string(zSize)+".done/masks";
        ifstream in(name);
        if(!in) { cout<<"missing "<<dp<<' '<<e<<' '<<charge<<' '<<zSize<<endl; continue; }
        int k; string value;
        Count c{};
        uint64_t np=0;
        Groups groups;
        while(in>>k>>value) {
            ++np;
            if(groups.empty()) groups[zSize]=orbit(cycles);
            const auto m=parseMask(value);
            require(720-sizeOf(m)-29*k+1>=zSize,"pair budget");
            pairs(m,groups,k,c);
        }
        require(in.eof(),"path input");
        if(np) cout<<"profile "<<dp<<' '<<e<<' '<<charge<<' '<<zSize<<' '<<np<<' '
                   <<c.tests<<' '<<c.fits<<' '<<c.supported<<' '<<c.connected<<endl;
    }
}
