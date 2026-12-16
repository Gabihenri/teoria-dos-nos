#include "borromean_stage583cz3ah2_joint_kernel.hpp"
#include <cassert>
#include <iostream>

int main() {
    using namespace ah_joint;

    // Exact two-set inclusion-exclusion in every (signature, pattern) cell.
    Path total_path{}, row{}, col{}, both{};
    total_path[1][3]=10;
    row[1][3]=2;
    col[1][3]=3;
    both[1][3]=1;
    subtract_exact(total_path,row,col,both);
    assert(total_path[1][3]==6);

    // Same pattern pair, quadratic-residue holonomy class {1,4}.
    Path a{}, b{};
    a[1][0]=2;
    b[1][0]=3;
    auto t=combine(a,b,1,0,1,0);
    assert(total(t)==6);
    std::uint8_t zero_word_class=canonical_d8(0);
    assert(t[zero_word_class][0]==6);
    assert(t[zero_word_class][1]==0);

    // Signature product 2 gives the non-residue class {2,3}.
    Path c{};
    c[2][0]=5;
    auto u=combine(a,c,1,0,1,0);
    assert(total(u)==10);
    assert(u[zero_word_class][0]==0);
    assert(u[zero_word_class][1]==10);

    // Provenance bits are included in the eight-edge word before D8 quotient.
    auto v=combine(a,b,1,1,1,0);
    assert(total(v)==6);
    assert(v[canonical_d8(8)][0]==6);

    bool caught=false;
    try {
        Path x{},r{},q{},z{};
        x[1][1]=1; r[1][1]=2;
        subtract_exact(x,r,q,z);
    } catch (const std::underflow_error&) { caught=true; }
    assert(caught);

    std::cout << "AH.2 joint-kernel tests passed\n";
}
