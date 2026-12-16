#pragma once
// AH.2 joint-state kernel: exact local algebra for (F5* signature, L/R pattern).
// This header is deliberately independent of the AG executable. It is not yet
// wired into the full component enumerator; see the AH.2 diary for that status.
#include <array>
#include <cstdint>
#include <limits>
#include <stdexcept>

namespace ah_joint {
using u64 = std::uint64_t;
using u128 = __uint128_t;
using Path = std::array<std::array<u64,8>,5>; // signature 1..4, pattern 0..7
using Table = std::array<std::array<u64,2>,30>; // all binary bracelets of length 8, x holonomy class

inline std::uint8_t canonical_d8_raw(std::uint8_t w) {
    std::uint8_t best = 255;
    for (int rev=0; rev<2; ++rev) {
        std::uint8_t v=w;
        if (rev) {
            v=0;
            for (int i=0;i<8;++i) v = static_cast<std::uint8_t>(v | static_cast<std::uint8_t>(((w>>i)&1u) << (7-i)));
        }
        for (int k=0;k<8;++k) {
            const auto r=static_cast<std::uint8_t>(static_cast<unsigned>(v>>k)|(static_cast<unsigned>(v)<<(8-k)));
            if (r<best) best=r;
        }
    }
    return best;
}

// Dense lexicographic rank of the D8 representative: exactly 30 binary bracelets.
inline std::uint8_t canonical_d8(std::uint8_t w) {
    const auto best=canonical_d8_raw(w);
    std::uint8_t rank=0;
    for (unsigned x=0;x<best;++x) {
        const auto candidate=static_cast<std::uint8_t>(x);
        if (canonical_d8_raw(candidate)==candidate) ++rank;
    }
    return rank;
}

inline void subtract_exact(Path& total, const Path& row, const Path& col,
                           const Path& both) {
    for (int s=1;s<=4;++s) for (int p=0;p<8;++p) {
        if (row[s][p] > total[s][p] ||
            col[s][p] > total[s][p]-row[s][p])
            throw std::underflow_error("AH joint inclusion-exclusion underflow");
        const u64 after_two = total[s][p]-row[s][p]-col[s][p];
        if (both[s][p] > std::numeric_limits<u64>::max()-after_two)
            throw std::overflow_error("AH joint inclusion-exclusion overflow");
        total[s][p] = after_two + both[s][p];
    }
}

inline void add_product(u64& dst, u64 a, u64 b) {
    const u128 v=static_cast<u128>(a)*b+dst;
    if (v>std::numeric_limits<u64>::max())
        throw std::overflow_error("AH joint product accumulation overflow");
    dst=static_cast<u64>(v);
}

// edge12_sig and edge21_sig are the two nonzero F5 labels on the joining
// edges; edge12_bit and edge21_bit are their L/R provenance bits.
inline Table combine(const Path& a, const Path& b,
                     std::uint8_t edge12_sig, std::uint8_t edge12_bit,
                     std::uint8_t edge21_sig, std::uint8_t edge21_bit) {
    constexpr std::uint8_t inv5[5]={0,1,3,2,4};
    if (edge12_sig<1 || edge12_sig>4 || edge21_sig<1 || edge21_sig>4 ||
        edge12_bit>1 || edge21_bit>1)
        throw std::invalid_argument("invalid AH joining-edge label");
    Table out{};
    const auto edge_product=static_cast<std::uint8_t>((edge12_sig*edge21_sig)%5);
    const auto edge_inverse=inv5[edge_product];
    for (int s1=1;s1<=4;++s1) for (int p1=0;p1<8;++p1) {
        if (!a[s1][p1]) continue;
        for (int s2=1;s2<=4;++s2) for (int p2=0;p2<8;++p2) {
            if (!b[s2][p2]) continue;
            const auto h=static_cast<std::uint8_t>((s1*s2*edge_inverse)%5);
            const int hclass=(h==1 || h==4) ? 0 : 1;
            const auto word=static_cast<std::uint8_t>(
                p1 | (edge12_bit<<3) | (p2<<4) | (edge21_bit<<7));
            const auto wclass=canonical_d8(word);
            add_product(out[wclass][hclass],a[s1][p1],b[s2][p2]);
        }
    }
    return out;
}

inline u64 total(const Table& t) {
    u64 n=0;
    for (const auto& row:t) for (u64 x:row) {
        if (x>std::numeric_limits<u64>::max()-n)
            throw std::overflow_error("AH table total overflow");
        n+=x;
    }
    return n;
}
} // namespace ah_joint
