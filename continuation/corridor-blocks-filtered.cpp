// Exhaustive low-excess census in the O/A/B/q grammar. Digits count O moves.
// A q seam merges the common endpoint slot. All other collisions add one
// repeat, even when a class has occurred more than twice.
// Emit the same rows, in the same order, as filtering the original bank
// for r == 0, q <= seam-limit, and d <= deficit-limit. All three resources
// are nondecreasing along descendants, so rejected subtrees cannot return.
#include "u24-geometry.hpp"
using namespace u24;

namespace {
int Q[N], B[N], cap, qCap, dCap;
uint64_t prefixes, retained, marked, repeating;
int maxDeficit;
ofstream bank;
string trace;

void extend(int start, char connector, Mask m, int d, int e, int q, int b, int r) {
    // e = 5 + 2d - (number of strands) + q + 6r.
    const int limit = cap + 5;
    e -= 1;
    if (connector == 'q') {
        if (q == qCap) return;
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
                break; // a non-seam repeat is permanent
            } else add(m, cls[s]);
        }
        int u = d + 5 - length;
        int x = e + 2*(5-length);
        if (u > dCap) continue;
        if (x > limit) continue;
        ++prefixes;
        require(x >= 0, "negative excess");
        trace += char('0'+length);
        if (x <= cap) {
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
        extend(Q[s], 'q', m, u, x, q, b, r);
        trace.pop_back();
    }
    if (connector) trace.pop_back();
}
}

int main(int argc, char** argv) {
    if (argc != 5) {
        cerr << "usage: blocks excess-limit output.tsv seam-limit deficit-limit\n";
        return 2;
    }
    cap = stoi(argv[1]);
    qCap=stoi(argv[3]); dCap=stoi(argv[4]);
    require(qCap >= 0 && dCap >= 0, "negative resource cap");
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
