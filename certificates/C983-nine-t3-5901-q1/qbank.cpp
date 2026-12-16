// Exhaustive low-excess census in the O/A/B/q grammar. Digits count O moves.
// A q seam merges the common endpoint slot. All other collisions add one
// repeat, even when a class has occurred more than twice.
#include "u24-geometry.hpp"
using namespace u24;

namespace {
int Q[N], B[N], cap;
uint64_t prefixes, retained, marked, repeating;
int maxDeficit, qmax;
set<array<int,3>> eligible;
uint64_t profile[43][21][7];
ofstream bank;
string trace;

void extend(int start, char connector, Mask m, int d, int e, int q, int b, int r) {
    // e = 5 + 2d - (number of strands) + q + 6r.
    if(d>42) return;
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
        if (u > 42) continue;
        int x = e + 2*(5-length);
        if (x > limit) continue;
        ++prefixes;
        require(x >= 0, "negative excess");
        trace += char('0'+length);
        if (x <= cap && u <= 42) {
            require(sizeOf(m) == 30 + 11*u - 6*x + 5*q + 35*r, "class count");
            int closure = A[Right][s] == 0 ? 1 : B[s] == 0 ? 2 : 0;
            ++profile[u][x][q];
            if (eligible.count({u,x,q})) cout<<"B "<<u<<" "<<x<<" "<<q<<" "<<trace<<endl;
            ++retained;
            if (q || b) ++marked;
            if (r) ++repeating;
            maxDeficit = max(maxDeficit, u);
        }
        extend(A[Right][s], 'A', m, u, x, q, b, r);
        extend(B[s], 'B', m, u, x, q, b, r);
        if(q<qmax) extend(Q[s], 'q', m, u, x, q, b, r);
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
    qmax=stoi(argv[2]);
    require(qmax>=0 && qmax<=6,"q limit");

    ifstream filter("eligible.tsv");
    int d,e,q; while(filter>>d>>e>>q) eligible.insert({d,e,q});
    require(filter.eof(),"eligible profile file");
    extend(0, 0, Mask{}, 0, 5, 0, 0, 0);

    for(int u=0;u<=42;++u) for(int e=0;e<=cap;++e) for(int q=0;q<=qmax;++q)
        if(profile[u][e][q]) cout<<"P "<<u<<" "<<e<<" "<<q<<" "<<profile[u][e][q]<<endl;
    cout << "cap prefixes retained marked repeating max-deficit\n"
         << cap << ' ' << prefixes << ' ' << retained << ' '
         << marked << ' ' << repeating << ' ' << maxDeficit << '\n';
}
