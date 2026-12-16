#pragma once
// Experimental AH.6 cache: sparse per-slice row/column/exact histograms.
// Reference implementation remains ah3::packed_pair_state_census_sorted.
#include "borromean_stage583cz3ah3_pair_census.hpp"
#include <algorithm>
#include <array>
#include <cstdint>
#include <stdexcept>
#include <vector>

namespace ah6cache {
using namespace ah3;
struct Entry { std::uint8_t state; std::uint64_t count; };
using SparseHist = std::vector<Entry>;
struct Group { std::uint32_t key; SparseHist hist; };

inline SparseHist compress(const std::array<std::uint64_t,32>& h) {
    SparseHist out;
    for (std::uint8_t i=0;i<32;++i) if(h[i]) out.push_back({i,h[i]});
    return out;
}
inline void add_record(std::array<std::uint64_t,32>& h,std::uint64_t z) {
    const auto x=from_ag_packed(z);
    checked_add(h[state(x)],1);
}
inline std::uint64_t get(const SparseHist& h,std::uint8_t s) {
    auto it=std::lower_bound(h.begin(),h.end(),s,
        [](const Entry& e,std::uint8_t v){return e.state<v;});
    return it!=h.end()&&it->state==s?it->count:0;
}
inline SparseHist subtract_exact(const SparseHist& base,const SparseHist* remove) {
    if(!remove) return base;
    SparseHist out; out.reserve(base.size());
    for(const auto& e:base) {
        const auto n=e.count-get(*remove,e.state);
        if(n) out.push_back({e.state,n});
    }
    for(const auto& e:*remove) if(e.count>get(base,e.state))
        throw std::logic_error("AH.6 cached histogram subtraction underflow");
    return out;
}
inline void add_outer(PairStates& dst,const SparseHist& a,const SparseHist& b,int sign) {
    for(const auto& x:a) for(const auto& y:b) {
        const auto n=checked_product(x.count,y.count);
        if(sign>0) checked_add(dst[x.state][y.state],n);
        else checked_sub(dst[x.state][y.state],n);
    }
}
struct CachedPath {
    SparseHist total;
    std::vector<Group> rows,cols,exact;

    static CachedPath build(const std::vector<std::uint64_t>& row_sorted,
                            std::size_t begin,std::size_t end) {
        if(begin>end||end>row_sorted.size()) throw std::out_of_range("AH.6 cache slice");
        CachedPath out;
        std::array<std::uint64_t,32> all{};
        for(std::size_t i=begin;i<end;++i) add_record(all,row_sorted[i]);
        out.total=compress(all);
        auto build_groups=[&](bool by_row) {
            std::vector<Group> groups;
            std::size_t i=begin;
            while(i<end) {
                const auto first=from_ag_packed(row_sorted[i]);
                const auto key=by_row?first.row:first.col;
                std::array<std::uint64_t,32> h{};
                while(i<end) {
                    const auto x=from_ag_packed(row_sorted[i]);
                    const auto k=by_row?x.row:x.col;
                    if(k!=key) break;
                    add_record(h,row_sorted[i++]);
                }
                groups.push_back({key,compress(h)});
            }
            return groups;
        };
        out.rows=build_groups(true);
        // Column groups must be built from column-sorted input; this overload
        // receives row-sorted only, so sort a local copy once at cache creation.
        std::vector<std::uint64_t> by_col(row_sorted.begin()+begin,row_sorted.begin()+end);
        std::sort(by_col.begin(),by_col.end(),[](auto a,auto b){
            const auto x=from_ag_packed(a),y=from_ag_packed(b);
            return x.col!=y.col?x.col<y.col:x.row<y.row;
        });
        auto old_begin=begin; (void)old_begin;
        std::size_t i=0;
        while(i<by_col.size()) {
            const auto first=from_ag_packed(by_col[i]); const auto key=first.col;
            std::array<std::uint64_t,32> h{};
            while(i<by_col.size()&&from_ag_packed(by_col[i]).col==key)
                add_record(h,by_col[i++]);
            out.cols.push_back({key,compress(h)});
        }
        i=begin;
        while(i<end) {
            const auto first=from_ag_packed(row_sorted[i]);
            const auto r=first.row,c=first.col;
            std::array<std::uint64_t,32> h{};
            while(i<end) {
                const auto x=from_ag_packed(row_sorted[i]);
                if(x.row!=r||x.col!=c) break;
                add_record(h,row_sorted[i++]);
            }
            out.exact.push_back({static_cast<std::uint32_t>(0),{}});
            out.exact.back().key=0; // exact key is represented by parallel coordinates below
            out.exact.back().hist=compress(h);
            out.exact_coords.push_back({r,c});
        }
        return out;
    }
    std::vector<std::pair<std::uint32_t,std::uint32_t>> exact_coords;
    const SparseHist* find(const std::vector<Group>& v,std::uint32_t key) const {
        auto it=std::lower_bound(v.begin(),v.end(),key,
            [](const Group& g,std::uint32_t k){return g.key<k;});
        return it!=v.end()&&it->key==key?&it->hist:nullptr;
    }
    const SparseHist* find_exact(std::uint32_t r,std::uint32_t c) const {
        const auto key=std::pair{r,c};
        auto it=std::lower_bound(exact_coords.begin(),exact_coords.end(),key);
        if(it==exact_coords.end()||*it!=key) return nullptr;
        return &exact[static_cast<std::size_t>(it-exact_coords.begin())].hist;
    }
};
inline PairStates census(const CachedPath& a,const CachedPath& b,
                         std::uint32_t afr,std::uint32_t afc,
                         std::uint32_t bfr,std::uint32_t bfc) {
    auto admissible=[&](const CachedPath& p,std::uint32_t fr,std::uint32_t fc) {
        auto h=p.total;
        const auto* r=p.find(p.rows,fr); const auto* c=p.find(p.cols,fc);
        const auto* e=p.find_exact(fr,fc);
        h=subtract_exact(h,r); h=subtract_exact(h,c);
        if(e) {
            // Add back the row/column intersection removed twice.
            std::array<std::uint64_t,32> tmp{};
            for(const auto& x:h) tmp[x.state]=x.count;
            for(const auto& x:*e) checked_add(tmp[x.state],x.count);
            h=compress(tmp);
        }
        return h;
    };
    const auto ha=admissible(a,afr,afc),hb=admissible(b,bfr,bfc);
    PairStates out{},shared_row{},shared_col{},shared_both{};
    add_outer(out,ha,hb,+1);
    auto shared=[&](const std::vector<Group>& ga,const std::vector<Group>& gb,
                    bool rows,PairStates& dst) {
        std::size_t i=0,j=0;
        while(i<ga.size()&&j<gb.size()) {
            if(ga[i].key<gb[j].key){++i;continue;}
            if(gb[j].key<ga[i].key){++j;continue;}
            const auto key=ga[i].key;
            if(rows ? (key!=afr&&key!=bfr) : (key!=afc&&key!=bfc)) {
                const auto* xa=rows?a.find_exact(key,afc):a.find_exact(afr,key);
                const auto* xb=rows?b.find_exact(key,bfc):b.find_exact(bfr,key);
                const auto x=subtract_exact(ga[i].hist,xa);
                const auto y=subtract_exact(gb[j].hist,xb);
                add_outer(dst,x,y,+1);
            }
            ++i;++j;
        }
    };
    shared(a.rows,b.rows,true,shared_row);
    shared(a.cols,b.cols,false,shared_col);
    std::size_t i=0,j=0;
    while(i<a.exact_coords.size()&&j<b.exact_coords.size()) {
        if(a.exact_coords[i]<b.exact_coords[j]){++i;continue;}
        if(b.exact_coords[j]<a.exact_coords[i]){++j;continue;}
        const auto [r,c]=a.exact_coords[i];
        if(r!=afr&&r!=bfr&&c!=afc&&c!=bfc)
            add_outer(shared_both,a.exact[i].hist,b.exact[j].hist,+1);
        ++i;++j;
    }
    for(int x=0;x<32;++x) for(int y=0;y<32;++y) {
        if(shared_both[x][y]>shared_row[x][y] ||
           shared_both[x][y]>shared_col[x][y])
            throw std::logic_error("AH.6 cached intersection exceeds row/column overlap");
        const u128 excluded=static_cast<u128>(shared_row[x][y])+shared_col[x][y]-shared_both[x][y];
        if(excluded>out[x][y])
            throw std::underflow_error("AH.6 cached union exclusion exceeds total");
        out[x][y]-=static_cast<u64>(excluded);
    }
    return out;
}
} // namespace ah6cache
