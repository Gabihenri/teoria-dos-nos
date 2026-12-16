#pragma once
// AH.3: exact joint-state pair census with endpoint exclusions and
// row/column inclusion-exclusion, retaining all 32 (signature, provenance) states.
#include "borromean_stage583cz3ah2_joint_kernel.hpp"
#include <array>
#include <cstdint>
#include <map>
#include <stdexcept>
#include <vector>

namespace ah3 {
using namespace ah_joint;
constexpr int STATES=32;
using PairStates=std::array<std::array<u64,STATES>,STATES>;
struct PathRecord { std::uint32_t row, col; std::uint8_t signature, pattern; };

// Exact decoder for the compact AG record:
// (row << 26) | (col << 6) | (signature << 3) | pattern.
// The coordinate widths and masks are those used by the AG enumerator.
inline PathRecord from_ag_packed(std::uint64_t packed) {
    constexpr std::uint32_t coordinate_mask=(1u<<20)-1;
    const auto row=static_cast<std::uint32_t>(packed>>26);
    const auto col=static_cast<std::uint32_t>((packed>>6)&coordinate_mask);
    const auto signature=static_cast<std::uint8_t>((packed>>3)&7u);
    const auto pattern=static_cast<std::uint8_t>(packed&7u);
    if(signature<1||signature>4)
        throw std::invalid_argument("invalid AG packed signature");
    return {row,col,signature,pattern};
}
inline std::uint64_t to_ag_packed(const PathRecord& x) {
    if(x.row>0x3ffffffu || x.col>((1u<<20)-1) ||
       x.signature<1 || x.signature>4 || x.pattern>7)
        throw std::invalid_argument("PathRecord outside AG packed format");
    return (static_cast<std::uint64_t>(x.row)<<26) |
           (static_cast<std::uint64_t>(x.col)<<6) |
           (static_cast<std::uint64_t>(x.signature)<<3) |
           static_cast<std::uint64_t>(x.pattern);
}
inline int state(const PathRecord& x) {
    if(x.signature<1||x.signature>4||x.pattern>7) throw std::invalid_argument("invalid path state");
    return (x.signature-1)*8+x.pattern;
}
inline void checked_add(u64& a,u64 b) {
    if(b>UINT64_MAX-a) throw std::overflow_error("AH.3 count overflow");
    a+=b;
}
inline void checked_sub(u64& a,u64 b) {
    if(b>a) throw std::underflow_error("AH.3 inclusion-exclusion underflow");
    a-=b;
}
inline u64 checked_product(u64 a,u64 b) {
    const u128 v=static_cast<u128>(a)*b;
    if(v>UINT64_MAX) throw std::overflow_error("AH.3 product overflow");
    return static_cast<u64>(v);
}
using Hist=std::array<u64,STATES>;

// Build the joint (signature, pattern) histogram directly from one AG slice.
// The slice is [begin,end) in the component's packed path array. It deliberately
// filters both forbidden internal endpoints before aggregation.
inline Hist packed_joint_histogram(const std::vector<std::uint64_t>& packed,
                                   std::size_t begin,std::size_t end,
                                   std::uint32_t forbidden_row,
                                   std::uint32_t forbidden_col) {
    if(begin>end || end>packed.size())
        throw std::out_of_range("invalid AG packed slice");
    Hist out{};
    for(std::size_t i=begin;i<end;++i) {
        const auto x=from_ag_packed(packed[i]);
        if(x.row==forbidden_row || x.col==forbidden_col) continue;
        checked_add(out[state(x)],1);
    }
    return out;
}

inline std::map<std::uint32_t,Hist> group_by(const std::vector<PathRecord>& v,
                                             bool by_row,
                                             std::uint32_t forbidden_row,
                                             std::uint32_t forbidden_col) {
    std::map<std::uint32_t,Hist> out;
    for(const auto& x:v) {
        if(x.row==forbidden_row||x.col==forbidden_col) continue;
        checked_add(out[by_row?x.row:x.col][state(x)],1);
    }
    return out;
}
inline PairStates admissible_pair_states(const std::vector<PathRecord>& a,
                                          const std::vector<PathRecord>& b,
                                          std::uint32_t forbidden_a_row,
                                          std::uint32_t forbidden_a_col,
                                          std::uint32_t forbidden_b_row,
                                          std::uint32_t forbidden_b_col) {
    PairStates total{};
    PairStates shared_row{}, shared_col{}, shared_both{};
    Hist ha{},hb{};
    for(const auto& x:a) if(x.row!=forbidden_a_row&&x.col!=forbidden_a_col)
        checked_add(ha[state(x)],1);
    for(const auto& y:b) if(y.row!=forbidden_b_row&&y.col!=forbidden_b_col)
        checked_add(hb[state(y)],1);
    for(int i=0;i<STATES;++i) if(ha[i])
        for(int j=0;j<STATES;++j) if(hb[j])
            total[i][j]=checked_product(ha[i],hb[j]);

    auto accumulate_shared=[&](bool by_row, PairStates& dst) {
        auto ga=group_by(a,by_row,forbidden_a_row,forbidden_a_col);
        auto gb=group_by(b,by_row,forbidden_b_row,forbidden_b_col);
        for(const auto& [key,x]:ga) {
            auto it=gb.find(key); if(it==gb.end()) continue;
            for(int i=0;i<STATES;++i) if(x[i])
                for(int j=0;j<STATES;++j) if(it->second[j])
                    checked_add(dst[i][j],checked_product(x[i],it->second[j]));
        }
    };
    accumulate_shared(true,shared_row);
    accumulate_shared(false,shared_col);

    std::map<std::pair<std::uint32_t,std::uint32_t>,Hist> ga,gb;
    for(const auto& x:a) if(x.row!=forbidden_a_row&&x.col!=forbidden_a_col)
        checked_add(ga[{x.row,x.col}][state(x)],1);
    for(const auto& y:b) if(y.row!=forbidden_b_row&&y.col!=forbidden_b_col)
        checked_add(gb[{y.row,y.col}][state(y)],1);
    for(const auto& [key,x]:ga) {
        auto it=gb.find(key); if(it==gb.end()) continue;
        for(int i=0;i<STATES;++i) if(x[i])
            for(int j=0;j<STATES;++j) if(it->second[j])
                checked_add(shared_both[i][j],checked_product(x[i],it->second[j]));
    }

    // Compute the union cardinality first, avoiding a negative intermediate
    // when row and column exclusions overlap in the same state-pair cell.
    for(int i=0;i<STATES;++i) for(int j=0;j<STATES;++j) {
        if(shared_both[i][j]>shared_row[i][j] ||
           shared_both[i][j]>shared_col[i][j])
            throw std::logic_error("AH.3 intersection exceeds a marginal overlap");
        const u128 excluded=static_cast<u128>(shared_row[i][j])+shared_col[i][j]-shared_both[i][j];
        if(excluded>total[i][j])
            throw std::underflow_error("AH.3 union exclusion exceeds total");
        total[i][j]-=static_cast<u64>(excluded);
    }
    return total;
}
inline PairStates packed_pair_state_census(
        const std::vector<std::uint64_t>& packed,
        std::size_t a_begin,std::size_t a_end,
        std::uint32_t a_forbidden_row,std::uint32_t a_forbidden_col,
        std::size_t b_begin,std::size_t b_end,
        std::uint32_t b_forbidden_row,std::uint32_t b_forbidden_col) {
    if(a_begin>a_end || b_begin>b_end ||
       a_end>packed.size() || b_end>packed.size())
        throw std::out_of_range("invalid AG packed pair slices");
    std::vector<PathRecord> a,b;
    a.reserve(a_end-a_begin); b.reserve(b_end-b_begin);
    for(std::size_t i=a_begin;i<a_end;++i) a.push_back(from_ag_packed(packed[i]));
    for(std::size_t i=b_begin;i<b_end;++i) b.push_back(from_ag_packed(packed[i]));
    return admissible_pair_states(a,b,a_forbidden_row,a_forbidden_col,
                                   b_forbidden_row,b_forbidden_col);
}


using PackedPairStates=PairStates;

// Allocation-free census for two slices already sorted by (row,col) and
// (col,row), as the AG production loop keeps both orderings. No PathRecord
// vectors or associative containers are constructed per join.
inline PairStates packed_pair_state_census_sorted_general(
        const std::vector<std::uint64_t>& row_sorted,
        const std::vector<std::uint64_t>& col_sorted,
        std::size_t a_begin,std::size_t a_end,
        std::uint32_t a_forbidden_row,std::uint32_t a_forbidden_col,
        std::size_t b_begin,std::size_t b_end,
        std::uint32_t b_forbidden_row,std::uint32_t b_forbidden_col) {
    if(a_begin>a_end || b_begin>b_end || a_end>row_sorted.size() ||
       b_end>row_sorted.size() || a_end>col_sorted.size() ||
       b_end>col_sorted.size())
        throw std::out_of_range("invalid sorted AG slices");
    PairStates total{},shared_row{},shared_col{},shared_both{};
    Hist ha{},hb{};
    auto accumulate_total=[](const std::vector<std::uint64_t>& v,
                             std::size_t lo,std::size_t hi,
                             std::uint32_t fr,std::uint32_t fc,Hist& h) {
        for(std::size_t i=lo;i<hi;++i) {
            const auto x=from_ag_packed(v[i]);
            if(x.row!=fr && x.col!=fc) checked_add(h[state(x)],1);
        }
    };
    accumulate_total(row_sorted,a_begin,a_end,a_forbidden_row,a_forbidden_col,ha);
    accumulate_total(row_sorted,b_begin,b_end,b_forbidden_row,b_forbidden_col,hb);
    for(int i=0;i<STATES;++i) if(ha[i])
        for(int j=0;j<STATES;++j) if(hb[j])
            total[i][j]=checked_product(ha[i],hb[j]);

    auto subtract_group_intersection=[&](
            const std::vector<std::uint64_t>& va,
            std::size_t al,std::size_t ah,std::uint32_t afr,std::uint32_t afc,
            const std::vector<std::uint64_t>& vb,
            std::size_t bl,std::size_t bh,std::uint32_t bfr,std::uint32_t bfc,
            bool by_col,PairStates& dst) {
        auto key_of=[&](std::uint64_t z) {
            const auto x=from_ag_packed(z); return by_col?x.col:x.row;
        };
        auto advance=[&](const std::vector<std::uint64_t>& v,std::size_t& pos,
                         std::size_t hi,std::uint32_t fr,std::uint32_t fc,
                         std::uint32_t& key,Hist& hist) {
            hist.fill(0);
            while(pos<hi) {
                const auto x=from_ag_packed(v[pos]);
                if(x.row!=fr && x.col!=fc) break;
                ++pos;
            }
            if(pos==hi) return false;
            key=key_of(v[pos]);
            while(pos<hi && key_of(v[pos])==key) {
                const auto x=from_ag_packed(v[pos++]);
                if(x.row!=fr && x.col!=fc) checked_add(hist[state(x)],1);
            }
            return true;
        };
        std::size_t i=al,j=bl; std::uint32_t ki=0,kj=0; Hist x{},y{};
        bool xi=advance(va,i,ah,afr,afc,ki,x);
        bool yj=advance(vb,j,bh,bfr,bfc,kj,y);
        while(xi && yj) {
            if(ki<kj) xi=advance(va,i,ah,afr,afc,ki,x);
            else if(kj<ki) yj=advance(vb,j,bh,bfr,bfc,kj,y);
            else {
                for(int u=0;u<STATES;++u) if(x[u])
                    for(int w=0;w<STATES;++w) if(y[w])
                        checked_add(dst[u][w],checked_product(x[u],y[w]));
                xi=advance(va,i,ah,afr,afc,ki,x);
                yj=advance(vb,j,bh,bfr,bfc,kj,y);
            }
        }
    };
    subtract_group_intersection(row_sorted,a_begin,a_end,a_forbidden_row,a_forbidden_col,
        row_sorted,b_begin,b_end,b_forbidden_row,b_forbidden_col,false,shared_row);
    subtract_group_intersection(col_sorted,a_begin,a_end,a_forbidden_row,a_forbidden_col,
        col_sorted,b_begin,b_end,b_forbidden_row,b_forbidden_col,true,shared_col);

    // Exact shared (row,col) pairs are contiguous in row_sorted.
    std::size_t i=a_begin,j=b_begin;
    while(i<a_end && j<b_end) {
        const auto x=from_ag_packed(row_sorted[i]);
        const auto y=from_ag_packed(row_sorted[j]);
        if(x.row==a_forbidden_row || x.col==a_forbidden_col) {++i;continue;}
        if(y.row==b_forbidden_row || y.col==b_forbidden_col) {++j;continue;}
        if(x.row<y.row || (x.row==y.row && x.col<y.col)) ++i;
        else if(y.row<x.row || (y.row==x.row && y.col<x.col)) ++j;
        else {
            Hist gx{},gy{};
            const auto rr=x.row,cc=x.col;
            while(i<a_end) {
                const auto z=from_ag_packed(row_sorted[i]);
                if(z.row!=rr || z.col!=cc) break;
                if(z.row!=a_forbidden_row && z.col!=a_forbidden_col)
                    checked_add(gx[state(z)],1);
                ++i;
            }
            while(j<b_end) {
                const auto z=from_ag_packed(row_sorted[j]);
                if(z.row!=rr || z.col!=cc) break;
                if(z.row!=b_forbidden_row && z.col!=b_forbidden_col)
                    checked_add(gy[state(z)],1);
                ++j;
            }
            for(int u=0;u<STATES;++u) if(gx[u])
                for(int w=0;w<STATES;++w) if(gy[w])
                    checked_add(shared_both[u][w],checked_product(gx[u],gy[w]));
        }
    }
    for(int u=0;u<STATES;++u) for(int w=0;w<STATES;++w) {
        if(shared_both[u][w]>shared_row[u][w] ||
           shared_both[u][w]>shared_col[u][w])
            throw std::logic_error("AH.4 intersection exceeds a marginal overlap");
        const u128 excluded=static_cast<u128>(shared_row[u][w])+
                            shared_col[u][w]-shared_both[u][w];
        if(excluded>total[u][w])
            throw std::underflow_error("AH.4 union exclusion exceeds total");
        total[u][w]-=static_cast<u64>(excluded);
    }
    return total;
}


 // Exact quadratic kernel for tiny path-pair products. For small slices the
 // direct admissibility predicate avoids four 32-state histograms and repeated
 // sorted group scans. The general inclusion-exclusion kernel remains the
 // reference fallback for larger products.
inline PairStates packed_pair_state_census_direct_sorted(
        const std::vector<std::uint64_t>& row_sorted,
        std::size_t a_begin,std::size_t a_end,
        std::uint32_t a_forbidden_row,std::uint32_t a_forbidden_col,
        std::size_t b_begin,std::size_t b_end,
        std::uint32_t b_forbidden_row,std::uint32_t b_forbidden_col) {
    if(a_begin>a_end || b_begin>b_end || a_end>row_sorted.size() ||
       b_end>row_sorted.size())
        throw std::out_of_range("invalid direct AG slices");
    PairStates out{};
    for(std::size_t i=a_begin;i<a_end;++i) {
        const auto x=from_ag_packed(row_sorted[i]);
        if(x.row==a_forbidden_row || x.col==a_forbidden_col) continue;
        for(std::size_t j=b_begin;j<b_end;++j) {
            const auto y=from_ag_packed(row_sorted[j]);
            if(y.row==b_forbidden_row || y.col==b_forbidden_col) continue;
            if(x.row==y.row || x.col==y.col) continue;
            checked_add(out[state(x)][state(y)],1);
        }
    }
    return out;
}

inline bool packed_pair_state_uses_direct(std::size_t na,std::size_t nb) {
    constexpr std::size_t DIRECT_PRODUCT_LIMIT=1024;
    constexpr std::size_t DIRECT_BALANCED_PRODUCT_LIMIT=2048;
    constexpr std::size_t DIRECT_MIN_SLICE=24;
    const auto min_slice=na<nb?na:nb;
    const bool direct_small=(na==0 || nb==0 || na<=DIRECT_PRODUCT_LIMIT/nb);
    const bool direct_balanced=(nb!=0 && min_slice>=DIRECT_MIN_SLICE &&
                                na<=DIRECT_BALANCED_PRODUCT_LIMIT/nb);
    return direct_small || direct_balanced;
}
inline PairStates packed_pair_state_census_sorted(
        const std::vector<std::uint64_t>& row_sorted,
        const std::vector<std::uint64_t>& col_sorted,
        std::size_t a_begin,std::size_t a_end,
        std::uint32_t a_forbidden_row,std::uint32_t a_forbidden_col,
        std::size_t b_begin,std::size_t b_end,
        std::uint32_t b_forbidden_row,std::uint32_t b_forbidden_col) {
    if(a_begin>a_end || b_begin>b_end || a_end>row_sorted.size() ||
       b_end>row_sorted.size() || a_end>col_sorted.size() ||
       b_end>col_sorted.size())
        throw std::out_of_range("invalid sorted AG slices");
    const auto na=a_end-a_begin,nb=b_end-b_begin;
    if(packed_pair_state_uses_direct(na,nb))
        return packed_pair_state_census_direct_sorted(row_sorted,
            a_begin,a_end,a_forbidden_row,a_forbidden_col,
            b_begin,b_end,b_forbidden_row,b_forbidden_col);
    return packed_pair_state_census_sorted_general(row_sorted,col_sorted,
        a_begin,a_end,a_forbidden_row,a_forbidden_col,
        b_begin,b_end,b_forbidden_row,b_forbidden_col);
}

inline Table classify(const PairStates& pairs,
                      std::uint8_t edge12_sig,std::uint8_t edge12_bit,
                      std::uint8_t edge21_sig,std::uint8_t edge21_bit) {
    if(edge12_sig<1||edge12_sig>4||edge21_sig<1||edge21_sig>4||
       edge12_bit>1||edge21_bit>1) throw std::invalid_argument("invalid joining edge");
    constexpr std::uint8_t inv5[5]={0,1,3,2,4};
    Table out{};
    const auto einv=inv5[(edge12_sig*edge21_sig)%5];
    for(int i=0;i<STATES;++i) for(int j=0;j<STATES;++j) {
        const u64 n=pairs[i][j]; if(!n) continue;
        const int s1=i/8+1,p1=i%8,s2=j/8+1,p2=j%8;
        const auto h=static_cast<std::uint8_t>((s1*s2*einv)%5);
        const int hc=(h==1||h==4)?0:1;
        const auto word=static_cast<std::uint8_t>(p1|(edge12_bit<<3)|(p2<<4)|(edge21_bit<<7));
        checked_add(out[canonical_d8(word)][hc],n);
    }
    return out;
}
inline Table direct_oracle(const std::vector<PathRecord>& a,
                           const std::vector<PathRecord>& b,
                           std::uint32_t far,std::uint32_t fac,
                           std::uint32_t fbr,std::uint32_t fbc,
                           std::uint8_t e12,std::uint8_t b12,
                           std::uint8_t e21,std::uint8_t b21) {
    constexpr std::uint8_t inv5[5]={0,1,3,2,4};
    Table out{};
    for(const auto& x:a) {
        if(x.row==far||x.col==fac) continue;
        for(const auto& y:b) {
            if(y.row==fbr||y.col==fbc) continue;
            if(x.row==y.row||x.col==y.col) continue;
            const int s1=x.signature,s2=y.signature;
            const auto h=static_cast<std::uint8_t>((s1*s2*inv5[(e12*e21)%5])%5);
            const int hc=(h==1||h==4)?0:1;
            const auto word=static_cast<std::uint8_t>(x.pattern|(b12<<3)|(y.pattern<<4)|(b21<<7));
            checked_add(out[canonical_d8(word)][hc],1);
        }
    }
    return out;
}
} // namespace ah3
