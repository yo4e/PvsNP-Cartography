// Odd-top support check for a quadratic of weight 28 on six bits.
// g++ -std=c++20 -O3 -Wall -Wextra -Werror -pedantic flag28.cpp -o flag28
// ./flag28
//
// No random choices. No assertions disabled by NDEBUG. The input is the
// family of all 15-bit masks of cross terms. No files or arguments needed.
//
// Use GF(128) in the polynomial basis modulo t^7+t+1. A field element is
// the integer whose bit i gives its coefficient of t^i. Multiplication
// tables, nonzero inverses, trace and the six-space are checked below.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using F = std::uint8_t;
using Mask = std::uint64_t;
template<std::size_t n> using Vec = std::array<F,n>;
template<std::size_t n> using Basis = std::array<Vec<n>,n>;

static void check(bool ok, const char* detail) {
    if (!ok) throw std::runtime_error(detail);
}

static F mul[128][128], inv[128];
static F power(F a, int e) {
    F r = 1;  // includes 0^0 = 1
    for (; e; e >>= 1, a = mul[a][a])
        if (e & 1) r = mul[a][r];
    return r;
}

static void make_field() {
    for (int x = 0; x < 128; ++x) for (int y = 0; y < 128; ++y) {
        int a = x, r = 0;
        for (int b = y; b; b >>= 1) {
            if (b & 1) r ^= a;
            a = (a << 1) ^ ((a & 64) ? 131 : 0);
        }
        mul[x][y] = r;
    }
    for (int x = 1; x < 128; ++x) {
        inv[x] = power(x,126);
        check(mul[x][inv[x]] == 1, "nonunit");
    }
    for (int x = 0; x < 128; ++x) {
        F trace = 0;
        for (int e = 1; e < 128; e *= 2) trace ^= power(x,e);
        check(trace == (x & 1), "trace");
    }
}

// Row echelon form, with pivot i normalized and stored at index i.
template<std::size_t n>
static bool insert(Basis<n>& b, Vec<n> v) {
    for (std::size_t i = 0; i < n; ++i) if (v[i]) {
        if (!b[i][i]) {
            const auto& tab = mul[inv[v[i]]];
            for (std::size_t j = i; j < n; ++j) b[i][j] = tab[v[j]];
            return true;
        }
        const auto& tab = mul[v[i]];
        for (std::size_t j = i; j < n; ++j) v[j] ^= tab[b[i][j]];
    }
    return false;
}

// V=ker Tr consists of the elements 2*x (integer notation), 0<=x<64.
// For R extended by zero to seven bits, the two degree-four conditions
// on R and YR are orthogonality to the degree <=2 checks and their
// multiples by Y. These are exactly the following 44 distinct powers.
// Retain an independent set of rows on V once, before any flag choice.
static Vec<32> column[64];
static void make_checks() {
    Basis<64> b{};
    int tests = 0, rank = 0;
    for (unsigned e = 0; e < 128; ++e)
        if (std::popcount(e) <= 2 || ((e & 1) && std::popcount(e) == 3)) {
            ++tests;
            Vec<64> row{};
            for (int x = 0; x < 64; ++x) row[x] = power(2*x,e);
            if (insert(b,row)) {
                check(rank < 32, "too many independent rows");
                for (int x = 0; x < 64; ++x) column[x][rank] = row[x];
                ++rank;
            }
        }
    check(tests == 44 && rank == 32, "odd-top rank");
}

// Return the 36 off-flag columns modulo the span of the 28 on-flag
// columns, in coordinates whose first two entries are 1 and Y.
// They exist because (1+Q) and Y(1+Q) are checks on V that vanish
// on the flag. The restricted quotient has full rank since the original
// matrix had rank 32. Check the chart by adjoining both rows.
static std::array<Vec<6>,36> quotient(Mask flag) {
    Basis<32> b{};
    Vec<32> sum{}, weighted{};
    int rank = 0;
    for (Mask s = flag; s; s &= s-1) {
        int x = std::countr_zero(s);
        rank += insert(b,column[x]);
        for (int j = 0; j < 32; ++j) {
            sum[j] ^= column[x][j];
            weighted[j] ^= mul[2*x][column[x][j]];
        }
    }
    check(rank == 26 && sum == Vec<32>{} && weighted == Vec<32>{},
          "on-flag kernel differs from span of Q,YQ");

    Vec<36> rows[8]{};
    int index = 0;
    for (Mask s = ~flag; s; s &= s-1) {
        int x = std::countr_zero(s);
        rows[0][index] = 1;
        rows[1][index] = 2*x;
        Vec<32> v = column[x];
        int d = 2;
        for (int i = 0; i < 32; ++i) {
            if (!b[i][i]) rows[d++][index] = v[i];
            else if (v[i]) {
                const auto& tab = mul[v[i]];
                for (int j = i; j < 32; ++j) v[j] ^= tab[b[i][j]];
            }
        }
        check(d == 8, "quotient dimension");
        ++index;
    }
    check(index == 36, "complement size");
    Basis<36> row_basis{};
    std::array<Vec<6>,36> z{};
    int axes = 0;
    for (const auto& v : rows) if (insert(row_basis,v)) {
        check(axes < 6, "chart changes quotient row space");
        for (int i = 0; i < 36; ++i) z[i][axes] = v[i];
        ++axes;
    }
    check(axes == 6, "chart rank");
    return z;
}

// First two entries 1,Y make each pair independent. For a fixed a<b,
// eliminate those two coordinates of every later c. A zero image gives
// a dependent triple. Equal projective images for c,d give a dependent
// quadruple. Each increasing triple and quadruple has one first pair.
static std::uint64_t triples = 0, quads = 0;
static void test_extras(const std::array<Vec<6>,36>& z) {
    // Four possible first nonzero positions, then <=3 seven-bit entries.
    // A different stamp for every pair avoids resetting the 32 MiB table.
    static std::vector<std::uint32_t> seen(1U << 23);
    static std::uint32_t stamp = 0;
    for (int a = 0; a < 34; ++a) for (int b = a+1; b < 35; ++b) {
        check(++stamp != 0, "stamp overflow");
        check(z[a][1] != z[b][1], "duplicate point");
        const auto& scale = mul[inv[z[a][1]^z[b][1]]];
        Vec<4> slope{};
        for (int i = 0; i < 4; ++i) slope[i] = scale[z[a][i+2]^z[b][i+2]];
        for (int c = b+1; c < 36; ++c) {
            Vec<4> v{};
            const auto& t = mul[z[a][1]^z[c][1]];
            for (int i = 0; i < 4; ++i)
                v[i] = z[c][i+2]^z[a][i+2]^t[slope[i]];
            ++triples;
            int j = 0;
            while (j < 4 && !v[j]) ++j;
            check(j != 4, "dependent triple");
            const auto& w = mul[inv[v[j]]];
            unsigned key = (j<<21) | (w[v[1]]<<14) | (w[v[2]]<<7) | w[v[3]];
            quads += c-b-1;
            check(seen[key] != stamp, "dependent quadruple");
            seen[key] = stamp;
        }
    }
}

int main() {
    make_field();
    make_checks();
    // One representative per alternating form. Translate to any linear
    // part via the polar map, then choose the sign giving weight 28.
    // A balanced, degenerate or non-28 form has no weight-28 translate
    // with any affine term (quadratic character-sum identity).
    Mask cross[15]{};
    int t = 0;
    for (int i = 0; i < 6; ++i) for (int j = i+1; j < 6; ++j) {
        for (int x = 0; x < 64; ++x)
            if ((x>>i)&(x>>j)&1) cross[t] |= Mask(1)<<x;
        ++t;
    }
    int forms = 0;
    for (unsigned p = 0; p < (1U<<15); ++p) {
        Mask q = 0;
        for (unsigned s = p; s; s &= s-1) q ^= cross[std::countr_zero(s)];
        if (std::popcount(q) > 32) q = ~q;
        if (std::popcount(q) != 28) continue;
        ++forms;
        test_extras(quotient(q));
    }
    check(forms == 13888 && triples == 7140ULL*forms && quads == 58905ULL*forms,
          "coverage");
    std::cout << "masks 32768, weight-28 representatives " << forms << '\n'
              << "check rank 32, on-flag rank 26, quotient rank 6\n"
              << "triples " << triples << ", quadruples " << quads << '\n'
              << "dependent off-flag sets of size 1..4: 0\n";
}
