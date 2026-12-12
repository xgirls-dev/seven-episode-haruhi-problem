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
