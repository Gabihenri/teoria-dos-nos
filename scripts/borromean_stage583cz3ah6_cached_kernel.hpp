#pragma once
// Experimental AH.6 cache: sparse per-slice row/column/exact histograms.
// Reference implementation remains ah3::packed_pair_state_census_sorted.
#include "borromean_stage583cz3ah3_pair_census.hpp"
#include <algorithm>
#include <array>
#include <cstdint>
#include <stdexcept>
#include <vector>
#include <list>
#include <memory>
#include <unordered_map>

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
                            const std::vector<std::uint64_t>& col_sorted,
                            std::size_t begin,std::size_t end) {
        if(begin>end||end>row_sorted.size()||end>col_sorted.size())
            throw std::out_of_range("AH.6 cache slice");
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
        std::size_t i=begin;
        while(i<end) {
            const auto first=from_ag_packed(col_sorted[i]); const auto key=first.col;
            std::array<std::uint64_t,32> h{};
            while(i<end&&from_ag_packed(col_sorted[i]).col==key)
                add_record(h,col_sorted[i++]);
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
    std::size_t estimated_bytes() const {
        std::size_t n=total.capacity()*sizeof(Entry);
        auto add=[&](const std::vector<Group>& v) {
            n+=v.capacity()*sizeof(Group);
            for(const auto& g:v) n+=g.hist.capacity()*sizeof(Entry);
        };
        add(rows);add(cols);add(exact);
        n+=exact_coords.capacity()*sizeof(std::pair<std::uint32_t,std::uint32_t>);
        return n;
    }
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
        const auto* r=p.find(p.rows,fr); const auto* c=p.find(p.cols,fc);
        const auto* e=p.find_exact(fr,fc);
        static const SparseHist empty;
        const auto& rh=r?*r:empty;
        const auto& ch=c?*c:empty;
        const auto& eh=e?*e:empty;
        std::array<std::uint64_t,32> tmp{};
        for(const auto& x:p.total) tmp[x.state]=x.count;
        for(std::uint8_t state=0;state<32;++state) {
            const u128 excluded=static_cast<u128>(get(rh,state))+
                                get(ch,state)-get(eh,state);
            if(excluded>tmp[state])
                throw std::underflow_error("AH.6 cached endpoint exclusion exceeds total");
            tmp[state]-=static_cast<std::uint64_t>(excluded);
        }
        return compress(tmp);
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

class ComponentCache {
    struct Node {
        std::shared_ptr<const CachedPath> value;
        std::size_t bytes=0;
        std::list<std::uint64_t>::iterator lru;
    };
    std::size_t budget_,retained_=0,peak_=0;
    std::unordered_map<std::uint64_t,Node> items_;
    std::list<std::uint64_t> lru_;
    std::uint64_t hits_=0,misses_=0,builds_=0,evictions_=0,fallbacks_=0;
    void evict_to_budget(std::size_t incoming) {
        while(retained_+incoming>budget_) {
            bool removed=false;
            for(auto it=lru_.rbegin();it!=lru_.rend();++it) {
                auto found=items_.find(*it);
                if(found!=items_.end()&&found->second.value.use_count()==1) {
                    retained_-=found->second.bytes;
                    auto erase_it=std::next(it).base();
                    items_.erase(found);
                    lru_.erase(erase_it);
                    ++evictions_;removed=true;break;
                }
            }
            if(!removed) break;
        }
    }
public:
    explicit ComponentCache(std::size_t byte_budget):budget_(byte_budget){}
    template<class Factory>
    std::shared_ptr<const CachedPath> get_or_build(std::uint64_t key,Factory&& factory) {
        auto found=items_.find(key);
        if(found!=items_.end()) {
            ++hits_;lru_.splice(lru_.begin(),lru_,found->second.lru);
            return found->second.value;
        }
        ++misses_;++builds_;
        auto value=std::make_shared<CachedPath>(factory());
        const auto bytes=value->estimated_bytes();
        if(bytes>budget_) return value;
        evict_to_budget(bytes);
        if(retained_+bytes>budget_) return value;
        lru_.push_front(key);
        items_.emplace(key,Node{value,bytes,lru_.begin()});
        retained_+=bytes;peak_=std::max(peak_,retained_);
        return value;
    }
    void note_fallback(){++fallbacks_;}
    std::uint64_t fallbacks() const{return fallbacks_;}
    std::size_t budget_bytes() const{return budget_;}
    std::size_t retained_bytes() const{return retained_;}
    std::size_t peak_bytes() const{return peak_;}
    std::size_t size() const{return items_.size();}
    std::uint64_t hits() const{return hits_;}
    std::uint64_t misses() const{return misses_;}
    std::uint64_t builds() const{return builds_;}
    std::uint64_t evictions() const{return evictions_;}
};

inline PairStates census_slices(
        ComponentCache& cache,
        std::uint64_t a_id,std::size_t a_begin,std::size_t a_end,
        std::uint32_t a_forbidden_row,std::uint32_t a_forbidden_col,
        std::uint64_t b_id,std::size_t b_begin,std::size_t b_end,
        std::uint32_t b_forbidden_row,std::uint32_t b_forbidden_col,
        const std::vector<std::uint64_t>& row_sorted,
        const std::vector<std::uint64_t>& col_sorted,
        std::size_t min_records_for_cache=64) {
    if((a_end-a_begin)+(b_end-b_begin)<min_records_for_cache) {
        cache.note_fallback();
        return packed_pair_state_census_sorted(row_sorted,col_sorted,
            a_begin,a_end,a_forbidden_row,a_forbidden_col,
            b_begin,b_end,b_forbidden_row,b_forbidden_col);
    }
    const auto a=cache.get_or_build(a_id,[&]{
        return CachedPath::build(row_sorted,col_sorted,a_begin,a_end);
    });
    const auto b=cache.get_or_build(b_id,[&]{
        return CachedPath::build(row_sorted,col_sorted,b_begin,b_end);
    });
    return census(*a,*b,a_forbidden_row,a_forbidden_col,
                  b_forbidden_row,b_forbidden_col);
}
} // namespace ah6cache
