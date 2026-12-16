#include "borromean_stage583cz3ah3_pair_census.hpp"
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
int main() {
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

    std::cout << "AH.3 joint pair-census tests passed\n";
}
