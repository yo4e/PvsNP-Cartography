// Independent exhaustive replay of the GF(32), a=2, D=4 exclusion.
// C++17; binary expansion of field equations, no prefix/tree aggregation.
// Every candidate 15-point success set is tested explicitly.  Flags use
// additive-order truth tables and additive-order scalar orbit representatives.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <set>
#include <stdexcept>
#include <vector>

static constexpr uint64_t RHS = uint64_t(1) << 55;
static constexpr uint64_t VARIABLES = RHS - 1;
static constexpr int exponents[11] = {1,2,3,4,5,6,8,9,10,17,18};
static uint64_t equations[32][5];
static int products[32][32];

static void require(bool ok, const char* what) {
    if (!ok) throw std::runtime_error(what);
}

// Polynomial convolution followed by long division, independent of the
// shift-and-reduce multiplication used in search_covers.cpp.
static int multiply(int x, int y) {
    int polynomial = 0;
    for (int bit = 0; bit < 5; ++bit)
        if ((y >> bit) & 1) polynomial ^= x << bit;
    for (int degree = 8; degree >= 5; --degree)
        if ((polynomial >> degree) & 1) polynomial ^= 0x25 << (degree - 5);
    return polynomial;
}

static int power(int x, int exponent) {
    int result = 1;
    for (int i = 0; i < exponent; ++i) result = products[result][x];
    return result;
}

struct BinarySystem {
    uint64_t basis[55]{};
    bool add(uint64_t row) {
        while (row & VARIABLES) {
            int pivot = 63 - __builtin_clzll(row & VARIABLES);
            if (!basis[pivot]) { basis[pivot] = row; return true; }
            row ^= basis[pivot];
        }
        return row == 0;
    }
};

static bool consistent(const std::vector<int>& points, int target_mode) {
    BinarySystem system;
    for (int point : points) {
        int target = target_mode == 0 ? 1 : point;
        for (int coordinate = 0; coordinate < 5; ++coordinate) {
            uint64_t row = equations[point][coordinate];
            if ((target >> coordinate) & 1) row |= RHS;
            if (!system.add(row)) return false;
        }
    }
    return true;
}

static uint32_t scaled(uint32_t truth, int scalar) {
    uint32_t answer = 0;
    for (int x = 0; x < 32; ++x)
        if ((truth >> products[scalar][x]) & 1u) answer |= uint32_t(1) << x;
    return answer;
}

static uint64_t covers = 0, feasible = 0;
static void all_subsets(const std::vector<int>& zeros, int next,
                        std::vector<int>& chosen) {
    if (chosen.size() == 15) {
        ++covers;
        feasible += consistent(chosen, 0);
        return;
    }
    int need = 15 - int(chosen.size());
    for (int i = next; i <= int(zeros.size()) - need; ++i) {
        chosen.push_back(zeros[i]);
        all_subsets(zeros, i + 1, chosen);
        chosen.pop_back();
    }
}

int main() {
    try {
        for (int x = 0; x < 32; ++x)
            for (int y = 0; y < 32; ++y) products[x][y] = multiply(x, y);
        for (int x = 1; x < 32; ++x) {
            require(power(x, 31) == 1, "field order");
            for (int index = 0; index < 11; ++index) {
                int value = power(x, exponents[index]);
                for (int bit = 0; bit < 5; ++bit) {
                    int coefficient = products[value][1 << bit];
                    for (int out = 0; out < 5; ++out)
                        if ((coefficient >> out) & 1)
                            equations[x][out] |= uint64_t(1) << (5*index + bit);
                }
            }
        }
        std::vector<int> all_points;
        for (int x = 1; x < 32; ++x) all_points.push_back(x);
        require(consistent(all_points, 1), "known positive G(Y)=Y rejected");
        require(consistent(std::vector<int>{1}, 0), "one-point interpolation rejected");
        BinarySystem contradictory;
        require(contradictory.add(equations[1][0]), "first control row rejected");
        require(!contradictory.add(equations[1][0] | RHS), "contradiction accepted");

        std::vector<uint32_t> monomials;
        for (int mask = 1; mask < 32; ++mask) {
            if (__builtin_popcount(unsigned(mask)) > 2) continue;
            uint32_t truth = 0;
            for (int x = 0; x < 32; ++x)
                if ((x & mask) == mask) truth |= uint32_t(1) << x;
            monomials.push_back(truth);
        }
        require(monomials.size() == 15, "wrong flag dimension");
        std::map<int,int> histogram;
        std::map<uint32_t,int> orbits;
        for (uint32_t coefficient = 0; coefficient < (uint32_t(1) << 15); ++coefficient) {
            uint32_t truth = 0xffffffffu;
            for (int j = 0; j < 15; ++j)
                if ((coefficient >> j) & 1u) truth ^= monomials[j];
            int weight = __builtin_popcount(truth);
            require(truth & 1u, "origin not pinned");
            ++histogram[weight];
            if (weight > 16) continue;
            uint32_t representative = truth;
            for (int scalar = 1; scalar < 32; ++scalar)
                representative = std::min(representative, scaled(truth, scalar));
            ++orbits[representative];
        }
        require(histogram == std::map<int,int>{{8,155},{12,5208},{16,18259},
                 {20,8680},{24,465},{32,1}}, "flag weight census");
        std::map<int,uint64_t> count_by_weight;
        for (const auto& item : orbits) {
            require(item.second == 31, "non-full scalar orbit");
            std::vector<int> zeros, chosen;
            for (int x = 1; x < 32; ++x)
                if (!((item.first >> x) & 1u)) zeros.push_back(x);
            uint64_t previous = covers;
            all_subsets(zeros, 0, chosen);
            count_by_weight[__builtin_popcount(item.first)] += covers - previous;
        }
        require(orbits.size() == 762, "wrong orbit count");
        require(covers == 9151616, "wrong explicit subset count");
        require(feasible == 0, "degree-four seed with at least 15 successes found");
        std::cout << "{\n  \"method\":\"independent binary-expanded explicit enumeration\",\n"
                  << "  \"seed_modulus\":37,\n  \"variables\":55,\n  \"success_target\":15,\n"
                  << "  \"scalar_orbits\":" << orbits.size() << ",\n"
                  << "  \"explicit_success_sets\":" << covers << ",\n"
                  << "  \"feasible_sets\":" << feasible << ",\n"
                  << "  \"covers_by_flag_weight\":{\"8\":" << count_by_weight[8]
                  << ",\"12\":" << count_by_weight[12]
                  << ",\"16\":" << count_by_weight[16] << "},\n"
                  << "  \"positive_controls\":2,\n  \"contradiction_controls\":1\n}\n";
    } catch (const std::exception& e) {
        std::cerr << e.what() << "\n"; return 1;
    }
}
