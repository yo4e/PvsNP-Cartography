// Expedition 062. Complete pinned Boolean a=s=2, b=7 spectrum at cap seven.
// Compile as C++20. The five field coefficients below use T^7+T+1.
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

static void check(bool ok) {
    if (!ok) throw std::logic_error("finite scalar audit failed");
}
static int mul(int a, int b) {
    int v = 0;
    while (b) {
        if (b & 1) v ^= a;
        a <<= 1;
        if (a & 128) a ^= 131;
        b >>= 1;
    }
    return v;
}
static int power(int x, int n) {
    int y = 1;
    while (n--) y = mul(x,y);
    return y;
}
static int trace(int x) {
    int y = 0;
    for (int i=0; i<7; ++i) {
        y ^= x;
        x = mul(x,x);
    }
    check(y == 0 || y == 1);
    return y;
}
struct Word {
    std::uint64_t lo, hi;
    Word operator^(Word rhs) const { return {lo ^ rhs.lo, hi ^ rhs.hi}; }
    int wt() const { return std::popcount(lo) + std::popcount(hi); }
};
using Count = std::uint64_t;
static std::array<Word,128> tab[5];
static std::array<Count,129> exact{}, reduced{};
static std::array<std::array<int,5>,129> examples{};
static std::array<int,5> coef{};
static void count(int pos, Word w, Count multiplicity) {
    if (pos == 5) {
        int k = w.wt();
        if (!reduced[k]) examples[k] = coef;
        reduced[k]++;
        exact[k] += multiplicity;
        return;
    }
    for (int c=0; c<128; ++c) {
        coef[pos] = c;
        count(pos+1, w ^ tab[pos][c], multiplicity);
    }
}
int main() {
    constexpr int exp[5] = {19,21,5,9,1};
    std::array<bool,128> seen{}, allowed{};
    for (int i=0; i<127; ++i) {
        int x = power(2,i);
        check(x != 0 && !seen[x]);
        seen[x] = true;
    }
    check(power(2,127) == 1);
    for (int j=0; j<5; ++j) {
        int e = exp[j];
        for (int i=0; i<7; ++i) {
            check(!allowed[e]);
            allowed[e] = true;
            e = (e*2)%127;
        }
        for (int c=0; c<128; ++c)
            for (int x=0; x<128; ++x) {
                if (!trace(mul(c,power(x,exp[j])))) continue;
                Word &w = tab[j][c];
                (x<64 ? w.lo : w.hi) |= std::uint64_t(1) << (x%64);
            }
    }
    for (unsigned e=1; e<128; ++e) {
        bool ok = true;
        for (int i=0; i<7; ++i) {
            unsigned r = (e*(1u<<i)-1)%127+1;
            if (2*std::popcount(r) + std::countr_zero(r) > 8) ok = false;
        }
        check(ok == allowed[e]);
    }
    constexpr Word ones{UINT64_MAX, UINT64_MAX};
    count(5,ones,1);
    for (int i=0; i<5; ++i) {
        coef.fill(0);
        coef[i] = 1;
        count(i+1,ones ^ tab[i][1],127);
    }
    Count total=0, reps=0, good=0;
    int best=0;
    while (!exact[best]) ++best;
    std::cout << "{\n  \"field_modulus\": 131,\n  \"trace_exponents\": [19, 21, 5, 9, 1],\n"
                 "  \"pinned_support_histogram\": {\n";
    for (int k=0; k<=128; ++k) if (exact[k]) {
        std::cout << "    \"" << k << "\": " << exact[k] << (k==128 ? "\n" : ",\n");
        total += exact[k];
        reps += reduced[k];
        if (k<=32) good += exact[k];
    }
    check(total == (Count(1)<<35));
    check((reps-1)*127+1 == total);
    std::cout << "  },\n  \"pinned_count\": " << total << ",\n  \"normalized_count\": " << reps
              << ",\n  \"support_at_most_32\": " << good << ",\n  \"minimum\": " << best
              << ",\n  \"minimum_example_coefficients\": [";
    for (int i=0; i<5; ++i) std::cout << (i ? ", " : "") << examples[best][i];
    std::cout << "]\n}\n";
}
