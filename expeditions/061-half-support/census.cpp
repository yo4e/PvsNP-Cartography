// Exact finite census of half-sized supports for binary RM(2,b), b=3,4,5.
// No random choices, external libraries, or removable assertions.
// See census.md for the affine-incidence coverage argument.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <functional>
#include <iostream>
#include <map>
#include <numeric>
#include <stdexcept>
#include <string>
#include <tuple>
#include <unordered_set>
#include <vector>

using Mask = std::uint32_t;
using Count = std::uint64_t;

void require(bool condition, const std::string& message) {
    if (!condition) throw std::runtime_error(message);
}

Count choose(int n, int k) {
    if (k < 0 || k > n) return 0;
    k = std::min(k, n-k);
    Count answer = 1;
    for (int i=1; i<=k; ++i) answer = answer * (n-k+i) / i;
    return answer;
}

int binary_rank(const std::vector<Mask>& words, int width) {
    std::array<Mask, 32> pivots{};
    int rank = 0;
    for (Mask word : words) {
        while (word) {
            int p = std::bit_width(word)-1;
            require(p < width, "rank input exceeds its declared width");
            if (pivots[p]) word ^= pivots[p];
            else { pivots[p] = word; ++rank; break; }
        }
    }
    return rank;
}

std::vector<int> points(Mask support) {
    std::vector<int> out;
    while (support) {
        int p = std::countr_zero(support);
        out.push_back(p);
        support &= support-1;
    }
    return out;
}

int affine_dimension(Mask support, int b) {
    if (!support) return -1;
    int anchor = std::countr_zero(support);
    std::vector<Mask> differences;
    for (int p : points(support)) differences.push_back(p ^ anchor);
    return binary_rank(differences, b);
}

template<class F>
Count supersets(Mask base, int universe_size, int target_size, F&& visit) {
    std::vector<int> available;
    for (int p=0; p<universe_size; ++p)
        if (!(base & (Mask(1)<<p))) available.push_back(p);
    int take = target_size-std::popcount(base);
    require(take >= 0 && take <= int(available.size()), "invalid superset size");
    if (!take) { visit(base); return 1; }
    Count subset = (Count(1)<<take)-1;
    Count limit = Count(1)<<available.size();
    Count seen = 0;
    while (subset < limit) {
        Mask support = base;
        Count current = subset;
        while (current) {
            int p = std::countr_zero(current);
            support |= Mask(1)<<available[p];
            current &= current-1;
        }
        visit(support);
        ++seen;
        Count low = subset & (~subset+1);
        Count next = subset+low;
        subset = next | (((next^subset)/low)>>2);
    }
    require(seen == choose(available.size(), take), "superset enumeration count");
    return seen;
}

struct Key {
    int dimension, support_size, support_affine_dimension, allowed_affine_dimension;
    int minimum_words, middle_words, half_words, affine_words;
    auto tuple() const {
        return std::tie(dimension, support_size, support_affine_dimension,
                        allowed_affine_dimension, minimum_words, middle_words,
                        half_words, affine_words);
    }
    bool operator<(const Key& other) const { return tuple() < other.tuple(); }
    bool operator==(const Key& other) const { return tuple() == other.tuple(); }
};

struct Profile {
    Key key{};
    Mask allowed = 0, support = 0;
    std::vector<Mask> basis_coefficients;
};

struct Entry {
    Count count = 0;
    Profile representative{};
};

struct Model {
    int b, size, coefficient_count;
    Mask full;
    std::vector<int> monomials;
    std::vector<Mask> monomial_truths, evaluations, truth_by_coefficient, linear_truths;
    std::map<int, Count> scalar_weights;

    explicit Model(int variables) : b(variables), size(1<<b),
            coefficient_count(1+b+b*(b-1)/2),
            full(Mask((Count(1)<<size)-1)) {
        monomials.push_back(0);
        for (int i=0; i<b; ++i) monomials.push_back(1<<i);
        for (int i=0; i<b; ++i) for (int j=i+1; j<b; ++j)
            monomials.push_back((1<<i)|(1<<j));
        evaluations.resize(size);
        for (int k=0; k<coefficient_count; ++k) {
            Mask truth = 0;
            for (int x=0; x<size; ++x) if ((x & monomials[k]) == monomials[k]) {
                truth |= Mask(1)<<x;
                evaluations[x] |= Mask(1)<<k;
            }
            monomial_truths.push_back(truth);
        }
        truth_by_coefficient.resize(1<<coefficient_count);
        for (Mask c=1; c<truth_by_coefficient.size(); ++c) {
            Mask low = c & (~c+1);
            truth_by_coefficient[c] = truth_by_coefficient[c^low]
                ^ monomial_truths[std::countr_zero(low)];
        }
        for (Mask truth : truth_by_coefficient) ++scalar_weights[std::popcount(truth)];
        require(std::unordered_set<Mask>(truth_by_coefficient.begin(),
                truth_by_coefficient.end()).size() == truth_by_coefficient.size(),
                "distinct coefficient vectors give distinct functions");
        linear_truths.resize(size);
        for (int a=0; a<size; ++a) for (int x=0; x<size; ++x)
            if (std::popcount(unsigned(a&x)) & 1) linear_truths[a] |= Mask(1)<<x;
        // These are the only nonzero weights at most half in the finite codes.
        for (const auto& [w,n] : scalar_weights) if (w && w <= size/2)
            require(w == size/4 || w == 3*size/8 || w == size/2,
                    "unexpected small quadratic weight");
    }

    Profile analyze(Mask allowed) const {
        require(std::popcount(allowed) == size/2, "allowed support is not half-sized");
        std::array<Mask, 16> rows{};
        int rank = 0;
        for (int x=0; x<size; ++x) if (!(allowed & (Mask(1)<<x))) {
            Mask row = evaluations[x];
            while (row) {
                int p = std::bit_width(row)-1;
                if (rows[p]) row ^= rows[p];
                else { rows[p] = row; ++rank; break; }
            }
        }
        Profile out;
        out.allowed = allowed;
        for (int free=0; free<coefficient_count; ++free) if (!rows[free]) {
            Mask v = Mask(1)<<free;
            for (int p=0; p<coefficient_count; ++p)
                if (rows[p] && (std::popcount(rows[p]&v)&1)) v ^= Mask(1)<<p;
            for (int p=0; p<coefficient_count; ++p)
                require(!(std::popcount(rows[p]&v)&1), "kernel vector violates a row");
            out.basis_coefficients.push_back(v);
            out.support |= truth_by_coefficient[v];
        }
        int d = out.basis_coefficients.size();
        require(d == coefficient_count-rank, "kernel nullity");
        require(binary_rank(out.basis_coefficients, coefficient_count) == d,
                "kernel vectors are not independent");
        require(!(out.support & ~allowed), "computed support escapes allowed set");
        int minimum=0, middle=0, half=0, affine=0;
        Count sum_weights=0;
        std::vector<Mask> words(Count(1)<<d);
        for (Mask z=1; z<words.size(); ++z) {
            Mask low = z & (~z+1);
            words[z] = words[z^low] ^ out.basis_coefficients[std::countr_zero(low)];
            Mask truth = truth_by_coefficient[words[z]];
            int w = std::popcount(truth);
            require(w && !(truth & ~allowed), "nonzero codeword support");
            sum_weights += w;
            if (w == size/4) ++minimum;
            else if (w == 3*size/8) ++middle;
            else if (w == size/2) ++half;
            else require(false, "small supported codeword has unexpected weight");
            if (!(words[z]>>(b+1))) ++affine;
        }
        int support_size = std::popcount(out.support);
        if (d) require(sum_weights == (Count(1)<<(d-1))*support_size,
                       "support/weight-sum identity");
        if (d >= 2) require(minimum > 0, "dimension >=2 without a minimum word");
        out.key = {d, support_size, affine_dimension(out.support,b),
                   affine_dimension(allowed,b), minimum, middle, half, affine};
        return out;
    }
};

void add(std::map<Key,Entry>& counts, const Profile& p, Count multiplicity=1) {
    auto& e = counts[p.key];
    if (!e.count) e.representative = p;
    e.count += multiplicity;
}

// A second finite characterization of the shortened code: filter every actual
// quadratic truth table, without using the outside-evaluation row elimination.
void verify_by_polynomial_filter(const Model& m, const Profile& p) {
    Count count=0;
    Mask support=0;
    for (Mask truth : m.truth_by_coefficient) if (!(truth & ~p.allowed)) {
        ++count;
        support |= truth;
    }
    require(count==(Count(1)<<p.key.dimension), "truth-table filter / kernel dimension");
    require(support==p.support, "truth-table filter / kernel union");
}

struct Orbits {
    Count minimum=0, middle=0, triangle=0, cross=0;
    Count independent_pairs=0, independent_triples=0, independent_quadruples=0;
};

Orbits verify_orbits(const Model& m, const std::map<Key,Entry>& complete) {
    std::unordered_set<Mask> minimum, middle, triangle, cross;
    minimum.reserve(1000); middle.reserve(20000);
    triangle.reserve(10000); cross.reserve(400000);
    Orbits result;
    for (int a=1; a<m.size; ++a) for (int b=1; b<m.size; ++b) if (b!=a) {
        ++result.independent_pairs;
        for (int c=0; c<4; ++c) {
            Mask x = m.linear_truths[a] ^ ((c&1) ? m.full : 0);
            Mask y = m.linear_truths[b] ^ ((c&2) ? m.full : 0);
            minimum.insert(x&y);
        }
        for (int c=1; c<m.size; ++c) if (c!=a && c!=b && c!=(a^b)) {
            ++result.independent_triples;
            for (int t=0; t<8; ++t) {
                Mask x = m.linear_truths[a] ^ ((t&1) ? m.full : 0);
                Mask y = m.linear_truths[b] ^ ((t&2) ? m.full : 0);
                Mask z = m.linear_truths[c] ^ ((t&4) ? m.full : 0);
                triangle.insert((x&y)|(x&z)|(y&z));
            }
            for (int d=1; d<m.size; ++d)
                if (d!=a && d!=b && d!=(a^b) && d!=c && d!=(a^c)
                    && d!=(b^c) && d!=(a^b^c)) {
                    ++result.independent_quadruples;
                    for (int t=0; t<16; ++t) {
                        Mask x = m.linear_truths[a] ^ ((t&1) ? m.full : 0);
                        Mask y = m.linear_truths[b] ^ ((t&2) ? m.full : 0);
                        Mask z = m.linear_truths[c] ^ ((t&4) ? m.full : 0);
                        Mask w = m.linear_truths[d] ^ ((t&8) ? m.full : 0);
                        middle.insert((x&y)^(z&w));
                        cross.insert((x&y)|(z&w)|(x&z));
                    }
                }
        }
    }
    result.minimum=minimum.size(); result.middle=middle.size();
    result.triangle=triangle.size(); result.cross=cross.size();
    Count minimum_count=0, middle_count=0;
    for (Mask truth : m.truth_by_coefficient) {
        int w=std::popcount(truth);
        if (w==m.size/4) { ++minimum_count; require(minimum.contains(truth), "minimum orbit coverage"); }
        if (w==3*m.size/8) { ++middle_count; require(middle.contains(truth), "middle orbit coverage"); }
    }
    require(result.minimum==minimum_count, "minimum orbit cardinality");
    require(result.middle==middle_count, "middle orbit cardinality");
    Key triangle_key{3,m.size/2,m.b,m.b,6,0,1,0};
    Key cross_key{3,m.size/2,m.b,m.b,5,2,0,0};
    for (Mask u : triangle) require(m.analyze(u).key==triangle_key, "triangle orbit profile");
    for (Mask u : cross) require(m.analyze(u).key==cross_key, "cross orbit profile");
    auto count_for = [&](const Key& key) {
        auto it=complete.find(key);
        return it==complete.end() ? Count(0) : it->second.count;
    };
    require(count_for(triangle_key)==result.triangle, "triangle orbit exhausts its census stratum");
    require(count_for(cross_key)==result.cross, "cross orbit exhausts its census stratum");
    for (const auto& [key,entry] : complete) if (key.dimension>=3 && key.support_affine_dimension==m.b)
        require(key==triangle_key || key==cross_key, "additional nonhyperplane high-rank type");
    return result;
}

struct Census {
    int b;
    std::vector<int> monomials;
    std::map<int,Count> scalar_weights;
    Count total_half_sets=0, minimum_scan=0, middle_scan=0, balanced_scan=0, direct_scan=0;
    Count polynomial_filter_checks=0;
    Count minimum_covered=0, middle_only=0, balanced_only=0, zero_code=0;
    Count minimum_pinned_words=0;
    std::map<Key,Entry> complete;
    Orbits orbits;
};

Census census(int b) {
    Model m(b);
    Census result;
    result.b=b; result.monomials=m.monomials; result.scalar_weights=m.scalar_weights;
    result.total_half_sets=choose(m.size,m.size/2);
    std::map<Key,Entry> anchored;
    Mask fixed_minimum=Mask((Count(1)<<(m.size/4))-1);
    Count minimum_scan_index=0;
    result.minimum_scan=supersets(fixed_minimum,m.size,m.size/2,[&](Mask u){
        auto p=m.analyze(u);
        require(p.key.minimum_words>0, "anchor minimum word missing");
        add(anchored,p);
        if (b==5 && minimum_scan_index%8192==0) {
            verify_by_polynomial_filter(m,p);
            ++result.polynomial_filter_checks;
        }
        ++minimum_scan_index;
    });
    Count minimum_words=m.scalar_weights.at(m.size/4);
    for (const auto& [key,e] : anchored) {
        Count numerator=e.count*minimum_words;
        require(numerator%key.minimum_words==0, "nonintegral minimum incidence quotient");
        Count full_count=numerator/key.minimum_words;
        add(result.complete,e.representative,full_count);
        result.minimum_covered+=full_count;
    }
    for (Mask truth : m.truth_by_coefficient)
        if (std::popcount(truth)==m.size/4 && (truth&1)) ++result.minimum_pinned_words;
    if (b>=4) {
        Mask middle=m.linear_truths[1]&m.linear_truths[2];
        middle^=m.linear_truths[4]&m.linear_truths[8];
        Count middle_words=m.scalar_weights.at(3*m.size/8);
        result.middle_scan=supersets(middle,m.size,m.size/2,[&](Mask u){
            auto p=m.analyze(u);
            if (!p.key.minimum_words) {
                require(p.key.dimension==1 && p.key.middle_words==1, "middle-only case");
                add(result.complete,p,middle_words);
                result.middle_only+=middle_words;
            }
        });
    }
    for (Mask truth : m.truth_by_coefficient) if (std::popcount(truth)==m.size/2) {
        ++result.balanced_scan;
        auto p=m.analyze(truth);
        if (!p.key.minimum_words) {
            require(p.key.dimension==1 && p.key.half_words==1, "half-only case");
            add(result.complete,p);
            ++result.balanced_only;
        }
    }
    Count nonzero=result.minimum_covered+result.middle_only+result.balanced_only;
    require(nonzero<=result.total_half_sets, "nonzero census overcount");
    result.zero_code=result.total_half_sets-nonzero;
    if (result.zero_code) {
        require(b==5, "unexpected zero-code dimension in this finite census");
        Profile zero=m.analyze(0x92a1935fU);
        require(zero.key.dimension==0, "concrete zero-code control");
        add(result.complete,zero,result.zero_code);
    }
    for (auto& [key,e] : result.complete) {
        require(e.count%2==0, "origin-in-allowed incidence is not integral");
        require((e.count*key.support_size)%m.size==0, "origin-in-union incidence is not integral");
        if (key.dimension && !(e.representative.support&1)) {
            int shift=std::countr_zero(e.representative.support);
            Mask translated=0;
            for (int x : points(e.representative.allowed)) translated |= Mask(1)<<(x^shift);
            e.representative=m.analyze(translated);
            require(e.representative.key==key, "translation changed an invariant stratum");
        }
        if (b==5) {
            verify_by_polynomial_filter(m,e.representative);
            ++result.polynomial_filter_checks;
        }
    }
    if (b<=4) {
        std::map<Key,std::pair<Count,Count>> direct;
        result.direct_scan=supersets(1,m.size,m.size/2,[&](Mask u){
            auto p=m.analyze(u);
            verify_by_polynomial_filter(m,p);
            ++result.polynomial_filter_checks;
            auto& counts=direct[p.key];
            ++counts.first;
            if (p.support&1) ++counts.second;
        });
        require(direct.size()==result.complete.size(), "direct/reduced stratum count");
        for (const auto& [key,e] : result.complete) {
            auto it=direct.find(key);
            require(it!=direct.end(), "missing direct stratum");
            require(it->second.first==e.count/2, "direct/reduced allowed-through-zero count");
            require(it->second.second==e.count*key.support_size/m.size, "direct/reduced pin count");
        }
    }
    result.orbits=verify_orbits(m,result.complete);
    return result;
}

template<class T> void vector_json(const std::vector<T>& values) {
    std::cout << '[';
    for (std::size_t i=0; i<values.size(); ++i) { if (i) std::cout << ','; std::cout << values[i]; }
    std::cout << ']';
}

void census_json(const Census& r) {
    int size=1<<r.b;
    std::cout << "    {\n      \"b\": " << r.b << ",\n      \"monomial_masks_in_coefficient_order\": ";
    vector_json(r.monomials);
    std::cout << ",\n      \"scalar_weight_distribution\": {";
    bool comma=false;
    for (const auto& [w,n] : r.scalar_weights) {
        if (comma) std::cout << ',';
        std::cout << '"' << w << "\":" << n; comma=true;
    }
    std::cout << "},\n      \"total_half_sets\": " << r.total_half_sets
        << ",\n      \"total_half_sets_containing_zero\": " << r.total_half_sets/2
        << ",\n      \"explicit_minimum_anchor_supersets\": " << r.minimum_scan
        << ",\n      \"explicit_middle_anchor_supersets\": " << r.middle_scan
        << ",\n      \"explicit_balanced_scalar_supports\": " << r.balanced_scan
        << ",\n      \"direct_half_sets_containing_zero_checked\": " << r.direct_scan
        << ",\n      \"independent_truth_table_filter_checks\": " << r.polynomial_filter_checks
        << ",\n      \"minimum_words_containing_zero\": " << r.minimum_pinned_words
        << ",\n      \"all_half_sets_with_minimum_word\": " << r.minimum_covered
        << ",\n      \"all_half_sets_middle_word_only\": " << r.middle_only
        << ",\n      \"all_half_sets_balanced_word_only\": " << r.balanced_only
        << ",\n      \"all_half_sets_zero_code\": " << r.zero_code
        << ",\n      \"affine_orbit_checks\": {\"minimum_supports\":" << r.orbits.minimum
        << ",\"middle_supports\":" << r.orbits.middle
        << ",\"triangle_supports\":" << r.orbits.triangle
        << ",\"cross_supports\":" << r.orbits.cross
        << ",\"ordered_independent_pairs\":" << r.orbits.independent_pairs
        << ",\"ordered_independent_triples\":" << r.orbits.independent_triples
        << ",\"ordered_independent_quadruples\":" << r.orbits.independent_quadruples << "},\n"
        << "      \"strata\": [\n";
    bool first=true;
    for (const auto& [key,e] : r.complete) {
        if (!first) std::cout << ",\n";
        first=false;
        Count through_zero=e.count/2;
        Count pin=e.count*key.support_size/size;
        std::string type="other_nonhyperplane";
        if (!key.dimension) type="zero";
        else if (key.support_affine_dimension<r.b) type="common_hyperplane";
        else if (key.dimension==3 && key.minimum_words==6 && key.half_words==1) type="triangle";
        else if (key.dimension==3 && key.minimum_words==5 && key.middle_words==2) type="cross";
        std::cout << "        {\"dimension\":" << key.dimension
            << ",\"support_size\":" << key.support_size
            << ",\"support_affine_dimension\":" << key.support_affine_dimension
            << ",\"allowed_affine_dimension\":" << key.allowed_affine_dimension
            << ",\"minimum_words\":" << key.minimum_words
            << ",\"middle_words\":" << key.middle_words
            << ",\"half_words\":" << key.half_words
            << ",\"nonzero_affine_words\":" << key.affine_words
            << ",\"geometry\":\"" << type << "\""
            << ",\"all_half_sets\":" << e.count
            << ",\"allowed_contains_zero\":" << through_zero
            << ",\"support_contains_zero\":" << pin
            << ",\"allowed_contains_zero_but_support_does_not\":" << through_zero-pin
            << ",\"union_equals_allowed\":" << (key.support_size==size/2 ? "true" : "false");
        if (e.representative.allowed) {
            std::cout << ",\"representative_allowed\":";
            vector_json(points(e.representative.allowed));
            std::cout << ",\"representative_union\":";
            vector_json(points(e.representative.support));
            std::cout << ",\"representative_basis_coefficients\":";
            vector_json(e.representative.basis_coefficients);
        }
        std::cout << '}';
    }
    std::cout << "\n      ]\n    }";
}

int main() {
    try {
        std::vector<Census> results;
        for (int b : {3,4,5}) results.push_back(census(b));
        std::cout << "{\n  \"status\": \"all exact checks passed\",\n"
                  << "  \"scope\": \"Complete half-cube RM(2,b) support-subcode census for b=3,4,5 by finite affine-incidence reduction; b=3,4 also checked by direct enumeration.\",\n"
                  << "  \"rank_convention\": \"dimension over GF(2) of the full supported quadratic subcode\",\n"
                  << "  \"empty_support_affine_dimension\": -1,\n"
                  << "  \"cases\": [\n";
        for (std::size_t i=0; i<results.size(); ++i) {
            if (i) std::cout << ",\n";
            census_json(results[i]);
        }
        std::cout << "\n  ]\n}\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr << "census failed: " << e.what() << '\n';
        return 1;
    }
}
