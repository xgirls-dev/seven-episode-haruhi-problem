// Replay phase-preserving replacements for the six dear terminal suffixes.
#define main residual15_catalogue_main
#include "verify-residual15.cc"
#undef main
#include <cstdint>
#include <unordered_map>

using Mask = uint64_t;
Mask incoming[53][3], outgoing[53][3];
unordered_map<Mask, int> failed;
vector<int> order;

int low(Mask mask) { return __builtin_ctzll(mask); }

int cheapest_out(int p, Mask targets) {
    for (int c=0;c<=2;++c) if (outgoing[p][c]&targets) return c;
    return 99;
}

// Starts at p and must visit every vertex in left once, with a free end.
// Costs have had the unavoidable two letters per transition subtracted.
bool find_path(int p, Mask left, int budget) {
    if (!left) return true;
    const Mask key=(left<<6)|p;
    const auto it=failed.find(key);
    if (it!=failed.end() && it->second>=budget) return false;
    int in_sum=0, out_sum=cheapest_out(p,left), max_removed=0;
    const Mask active=left|(Mask(1)<<p);
    bool dead=false;
    for (Mask m=left;m;m&=m-1) {
        const int q=low(m);
        int c=0;
        while (c<=2 && !(incoming[q][c]&active)) ++c;
        if (c>2 || (in_sum+=c)>budget) {
            dead=true;
            break;
        }
        const int d=cheapest_out(q,left);
        out_sum+=d;
        max_removed=max(max_removed,d);
    }
    // Relax the remaining choices separately: every vertex needs an
    // incoming arc, and every vertex except the final one needs an exit.
    if (!dead && out_sum-max_removed<=budget) {
        for (int c=0;c<=min(2,budget);++c)
            for (Mask m=outgoing[p][c]&left;m;m&=m-1) {
                const int q=low(m);
                order.push_back(q);
                if (find_path(q,left^(Mask(1)<<q),budget-c)) return true;
                order.pop_back();
            }
    }
    auto slot=failed.emplace(key,budget);
    if (!slot.second) slot.first->second=max(slot.first->second,budget);
    return false;
}

string spell(int p, const vector<int>& es, bool light) {
    string result=ps[p]+ps[p].substr(0,6);
    for (int e:es) {
        const string& q=ps[e];
        assert(result.substr(result.size()-7)==ps[ie[p]]);
        const int w=wt(ps[ie[p]],q);
        assert(w>=2 && (!light || w<=4));
        const size_t boundary=result.size()-7+w;
        result+=q.substr(7-w)+q.substr(0,6);
        for (int j=0;j<7;++j)
            assert(result.substr(boundary+j,7)==q.substr(j)+q.substr(0,j));
        p=e;
    }
    return result;
}

int main() {
    prep();
    plain(0,1,0,9);
    const vector<pair<int,int>> expect={
        {87,20},{87,20},{107,20},{103,23},{87,20},{103,20}
    };
    vector<pair<int,int>> got;
    for (int h=0;h<4;++h)
        for (const auto& es:dear[h]) {
            const int n=es.size(), budget=(n+h)/6+2;
            assert(n<=52 && 6*((n+h)/6)==n+h);
            const Mask all=(Mask(1)<<n)-1;
            for (int q=0;q<n;++q) {
                used[cls[es[q]]]=true;
                for (int c=0;c<=2;++c) incoming[q][c]=outgoing[q][c]=0;
            }
            for (int p=0;p<n;++p)
                for (int q=0;q<n;++q)
                    if (p!=q) {
                        const int c=wt(ps[ie[es[p]]],ps[es[q]])-2;
                        assert(c>=0);
                        if (c<=2) {
                            outgoing[p][c]|=Mask(1)<<q;
                            incoming[q][c]|=Mask(1)<<p;
                        }
                    }
            int phases=0, replaced=0;
            for (int p=0;p<5040;++p) {
                if (used[cls[p]] || wt(ps[ie[p]],ps[es[0]])!=5) continue;
                ++phases;
                failed.clear();
                for (int q=0;q<n;++q) {
                    const int c=wt(ps[ie[p]],ps[es[q]])-2;
                    if (c>2) continue;
                    assert(c>=0);
                    order={q};
                    if (!find_path(q,all^(Mask(1)<<q),budget-c)) continue;
                    vector<int> substitute;
                    for (int i:order) substitute.push_back(es[i]);
                    auto sorted=substitute, original=es;
                    sort(sorted.begin(),sorted.end());
                    sort(original.begin(),original.end());
                    assert(sorted==original);
                    const auto before=spell(p,es,false), after=spell(p,substitute,true);
                    assert(before.size()==size_t(13+8*n+budget));
                    assert(after.size()==before.size());
                    ++replaced;
                    break;
                }
            }
            for (int e:es) used[cls[e]]=false;
            cout<<ps[ie[es.back()]]<<" "<<phases<<" "<<replaced<<"\n";
            got.emplace_back(phases,replaced);
        }
    assert(got==expect);
    return 0;
}
