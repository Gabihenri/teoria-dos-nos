#include "borromean_stage583cz3ah3_pair_census.hpp"
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>

using namespace ah3;
static void compare(const std::vector<PathRecord>& a,const std::vector<PathRecord>& b) {
    constexpr std::uint32_t far=90,fac=91,fbr=92,fbc=93;
    const auto fast=classify(admissible_pair_states(a,b,far,fac,fbr,fbc),1,0,1,1);
    const auto slow=direct_oracle(a,b,far,fac,fbr,fbc,1,0,1,1);
    for(std::size_t i=0;i<fast.size();++i)
        for(std::size_t j=0;j<2;++j) assert(fast[i][j]==slow[i][j]);
}

static void compare_sorted(const std::vector<PathRecord>& a,
                           const std::vector<PathRecord>& b) {
    constexpr std::uint32_t far=90,fac=91,fbr=92,fbc=93;
    std::vector<std::uint64_t> by_row,by_col;
    for(const auto& x:a) {by_row.push_back(to_ag_packed(x));by_col.push_back(to_ag_packed(x));}
    const std::size_t split=a.size();
    for(const auto& x:b) {by_row.push_back(to_ag_packed(x));by_col.push_back(to_ag_packed(x));}
    auto row_less=[](std::uint64_t x,std::uint64_t y) {
        const auto a=from_ag_packed(x),b=from_ag_packed(y);
        return a.row!=b.row?a.row<b.row:a.col<b.col;
    };
    auto col_less=[](std::uint64_t x,std::uint64_t y) {
        const auto a=from_ag_packed(x),b=from_ag_packed(y);
        return a.col!=b.col?a.col<b.col:a.row<b.row;
    };
    std::sort(by_row.begin(),by_row.begin()+static_cast<std::ptrdiff_t>(split),row_less);
    std::sort(by_row.begin()+static_cast<std::ptrdiff_t>(split),by_row.end(),row_less);
    std::sort(by_col.begin(),by_col.begin()+static_cast<std::ptrdiff_t>(split),col_less);
    std::sort(by_col.begin()+static_cast<std::ptrdiff_t>(split),by_col.end(),col_less);
    const auto fast=classify(packed_pair_state_census_sorted(
        by_row,by_col,0,split,far,fac,split,by_row.size(),fbr,fbc),1,0,1,1);
    const auto reference=classify(admissible_pair_states(a,b,far,fac,fbr,fbc),1,0,1,1);
    const auto oracle=direct_oracle(a,b,far,fac,fbr,fbc,1,0,1,1);
    for(std::size_t i=0;i<fast.size();++i) for(std::size_t j=0;j<2;++j) {
        assert(fast[i][j]==reference[i][j]);
        assert(fast[i][j]==oracle[i][j]);
    }
}

int main() {
    // Round-trip the exact compact AG representation for boundary values.
    for (std::uint32_t row : {0u,1u,1629155u}) {
        for (std::uint32_t col : {0u,1u,791675u}) {
            for (std::uint8_t sig=1;sig<=4;++sig) {
                for (std::uint8_t pat=0;pat<8;++pat) {
                    const PathRecord original{row,col,sig,pat};
                    assert(from_ag_packed(to_ag_packed(original)).row==row);
                    const auto decoded=from_ag_packed(to_ag_packed(original));
                    assert(decoded.col==col && decoded.signature==sig &&
                           decoded.pattern==pat);
                }
            }
        }
    }

    // Integration adapter: exercise real AG-packed slices, endpoint filters,
    // joint-state histograms and the complete 30x2 table against direct oracle.
    {
        std::vector<std::uint64_t> packed;
        const std::vector<PathRecord> va{
            {1,2,1,0},{1,3,2,5},{4,5,3,2},{6,7,4,7},
            {90,8,2,1},{9,91,3,6}};
        const std::vector<PathRecord> vb{
            {1,8,4,6},{4,5,1,3},{9,5,2,2},{10,11,3,5},
            {92,12,1,4},{13,93,4,0}};
        const std::size_t split=va.size();
        for(const auto& x:va) packed.push_back(to_ag_packed(x));
        for(const auto& x:vb) packed.push_back(to_ag_packed(x));
        const auto ah=packed_joint_histogram(packed,0,split,90,91);
        const auto bh=packed_joint_histogram(packed,split,packed.size(),92,93);
        Hist expected_a{},expected_b{};
        for(const auto& x:va) if(x.row!=90&&x.col!=91) ++expected_a[state(x)];
        for(const auto& x:vb) if(x.row!=92&&x.col!=93) ++expected_b[state(x)];
        assert(ah==expected_a && bh==expected_b);
        const auto pairs=packed_pair_state_census(
            packed,0,split,90,91,split,packed.size(),92,93);
        const auto fast=classify(pairs,1,0,1,1);
        const auto slow=direct_oracle(va,vb,90,91,92,93,1,0,1,1);
        for(std::size_t i=0;i<fast.size();++i)
            for(std::size_t j=0;j<2;++j) assert(fast[i][j]==slow[i][j]);
    }

    // Optimized allocation-free path: compare against both reference kernels
    // and the direct oracle, including duplicate coordinates and endpoint filters.
    compare_sorted({{1,2,1,0},{1,3,2,5},{4,5,3,2},{6,7,4,7},
                    {90,8,2,1},{9,91,3,6}},
                   {{1,8,4,6},{4,5,1,3},{9,5,2,2},{10,11,3,5},
                    {92,12,1,4},{13,93,4,0}});
    for(unsigned seed=0;seed<8;++seed) {
        std::vector<PathRecord> ga,gb;
        for(std::uint32_t row=1;row<=3;++row)
            for(std::uint32_t col=1;col<=3;++col)
                for(std::uint8_t sig=1;sig<=4;++sig)
                    for(std::uint8_t pat=0;pat<8;++pat) {
                        const unsigned code=row*17u+col*11u+sig*7u+pat*5u+seed;
                        if(code%3u!=0u) ga.push_back({row,col,sig,pat});
                        if(code%4u!=1u) gb.push_back({row,col,sig,pat});
                    }
        if(!ga.empty()) ga.push_back(ga.front());
        if(!gb.empty()) gb.push_back(gb.back());
        compare_sorted(ga,gb);
    }

    // No shared internal row or column.
    compare({{1,2,1,0},{3,4,2,5}},{{5,6,3,2},{7,8,4,7}});

    // Shared row only.
    compare({{1,2,1,0},{3,4,2,5}},{{1,6,3,2},{7,8,4,7}});

    // Shared column only.
    compare({{1,2,1,0},{3,4,2,5}},{{5,2,3,2},{7,8,4,7}});

    // Shared exact internal pair: inclusion-exclusion must add it back once.
    compare({{1,2,1,0},{3,4,2,5}},{{1,2,3,2},{7,8,4,7}});

    // Mixed overlaps and endpoint exclusions, with multiple records per state.
    compare({{1,2,1,0},{1,3,1,0},{4,5,2,7},{90,6,3,4},{7,91,4,1}},
            {{1,8,2,6},{4,5,4,3},{9,5,1,2},{92,3,2,4},{10,93,3,5}});

    // Explicit 32-state support test: same provenance, different signatures
    // must remain distinguishable until the holonomy classification.
    std::vector<PathRecord> a{{1,2,1,3},{3,4,2,3},{5,6,3,3},{7,8,4,3}};
    std::vector<PathRecord> b{{9,10,1,4},{11,12,2,4},{13,14,3,4},{15,16,4,4}};
    compare(a,b);

    // Deterministic grid sweeps over all 32 states and overlapping coordinates.
    for (unsigned seed=0;seed<8;++seed) {
        std::vector<PathRecord> ga,gb;
        for (std::uint32_t row=1;row<=3;++row) {
            for (std::uint32_t col=1;col<=3;++col) {
                for (std::uint8_t sig=1;sig<=4;++sig) {
                    for (std::uint8_t pat=0;pat<8;++pat) {
                        const unsigned code=row*17u+col*11u+sig*7u+pat*5u+seed;
                        if ((code%3u)!=0u) ga.push_back({row,col,sig,pat});
                        if ((code%4u)!=1u) gb.push_back({row,col,sig,pat});
                    }
                }
            }
        }
        if (!ga.empty()) ga.push_back(ga.front());
        if (!gb.empty()) gb.push_back(gb.back());
        compare(ga,gb);
    }

    std::cout << "AH.3 joint pair-census tests passed\n";
}
