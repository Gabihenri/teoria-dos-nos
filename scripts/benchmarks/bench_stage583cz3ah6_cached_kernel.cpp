#include "../borromean_stage583cz3ah6_cached_kernel.hpp"
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
using Clock=chrono::steady_clock;
static uint64_t pack(uint32_t r,uint32_t c,uint8_t s,uint8_t p){return (uint64_t(r)<<26)|(uint64_t(c)<<6)|(uint64_t(s)<<3)|p;}
static bool rowcmp(uint64_t a,uint64_t b){auto x=ah3::from_ag_packed(a),y=ah3::from_ag_packed(b);return x.row!=y.row?x.row<y.row:x.col<y.col;}
static bool colcmp(uint64_t a,uint64_t b){auto x=ah3::from_ag_packed(a),y=ah3::from_ag_packed(b);return x.col!=y.col?x.col<y.col:x.row<y.row;}
static size_t bytes(const ah6cache::CachedPath& p){
 size_t n=p.total.capacity()*sizeof(ah6cache::Entry);
 auto add=[&](const vector<ah6cache::Group>& v){n+=v.capacity()*sizeof(ah6cache::Group);for(const auto&g:v)n+=g.hist.capacity()*sizeof(ah6cache::Entry);};
 add(p.rows);add(p.cols);add(p.exact);n+=p.exact_coords.capacity()*sizeof(pair<uint32_t,uint32_t>);return n;
}
int main(){
 mt19937_64 rng(0x6a6c61636865ULL);vector<uint64_t>a,b;
 for(int i=0;i<2400;++i)a.push_back(pack(rng()%256,rng()%256,1+rng()%4,rng()%8));
 for(int i=0;i<2400;++i)b.push_back(pack(rng()%256,rng()%256,1+rng()%4,rng()%8));
 sort(a.begin(),a.end(),rowcmp);sort(b.begin(),b.end(),rowcmp);
 vector<uint64_t> rows=a,cols=a,bc=b;sort(cols.begin(),cols.end(),colcmp);sort(bc.begin(),bc.end(),colcmp);
 const size_t ab=0,ae=a.size(),bb=rows.size(),be=bb+b.size();
 rows.insert(rows.end(),b.begin(),b.end());cols.insert(cols.end(),bc.begin(),bc.end());
 auto t0=Clock::now();const auto ca=ah6cache::CachedPath::build(rows,cols,ab,ae);const auto cb=ah6cache::CachedPath::build(rows,cols,bb,be);auto t1=Clock::now();
 constexpr int repeats=400;uint64_t checksum=0;
 for(int k=0;k<repeats;++k){uint32_t afr=k%256,afc=(k*7)%256,bfr=(k*11)%256,bfc=(k*13)%256;auto x=ah3::packed_pair_state_census_sorted(rows,cols,ab,ae,afr,afc,bb,be,bfr,bfc);auto y=ah6cache::census(ca,cb,afr,afc,bfr,bfc);if(x!=y){cerr<<"differential mismatch at repeat "<<k<<"\\n";return 3;}}
 auto r0=Clock::now();for(int k=0;k<repeats;++k){uint32_t afr=k%256,afc=(k*7)%256,bfr=(k*11)%256,bfc=(k*13)%256;auto x=ah3::packed_pair_state_census_sorted(rows,cols,ab,ae,afr,afc,bb,be,bfr,bfc);checksum+=x[k%32][(k*3)%32];}auto r1=Clock::now();
 auto c0=Clock::now();for(int k=0;k<repeats;++k){uint32_t afr=k%256,afc=(k*7)%256,bfr=(k*11)%256,bfc=(k*13)%256;auto x=ah6cache::census(ca,cb,afr,afc,bfr,bfc);checksum+=x[k%32][(k*3)%32];}auto c1=Clock::now();
 const auto build_ms=chrono::duration<double,milli>(t1-t0).count();
 const auto ref_ms=chrono::duration<double,milli>(r1-r0).count();
 const auto cache_ms=chrono::duration<double,milli>(c1-c0).count();

 struct TinyQuery{size_t ab,ae,bb,be;};
 vector<uint64_t> tiny_rows,tiny_cols;vector<TinyQuery> queries;queries.reserve(512);
 for(int q=0;q<512;++q){
   vector<uint64_t> aa,bbv;const int na=1+(q%2),nb=1+(q%40);
   for(int k=0;k<na;++k)aa.push_back(pack(rng()%256,rng()%256,1+rng()%4,rng()%8));
   for(int k=0;k<nb;++k)bbv.push_back(pack(rng()%256,rng()%256,1+rng()%4,rng()%8));
   auto ar=aa,br=bbv,ac=aa,bcv=bbv;
   sort(ar.begin(),ar.end(),rowcmp);sort(br.begin(),br.end(),rowcmp);
   sort(ac.begin(),ac.end(),colcmp);sort(bcv.begin(),bcv.end(),colcmp);
   TinyQuery z;z.ab=tiny_rows.size();tiny_rows.insert(tiny_rows.end(),ar.begin(),ar.end());
   z.ae=tiny_rows.size();z.bb=tiny_rows.size();tiny_rows.insert(tiny_rows.end(),br.begin(),br.end());z.be=tiny_rows.size();
   tiny_cols.insert(tiny_cols.end(),ac.begin(),ac.end());tiny_cols.insert(tiny_cols.end(),bcv.begin(),bcv.end());queries.push_back(z);
 }
 uint64_t tiny_checksum=0;
 for(const auto& q:queries){
   const auto fast=ah3::packed_pair_state_census_sorted(tiny_rows,tiny_cols,q.ab,q.ae,1000,1000,q.bb,q.be,1001,1001);
   const auto general=ah3::packed_pair_state_census_sorted_general(tiny_rows,tiny_cols,q.ab,q.ae,1000,1000,q.bb,q.be,1001,1001);
   if(fast!=general){cerr<<"tiny direct/general mismatch\\n";return 4;}
 }
 constexpr int tiny_repeats=200;
 auto tg0=Clock::now();
 for(int rep=0;rep<tiny_repeats;++rep)for(const auto&q:queries){
   const auto x=ah3::packed_pair_state_census_sorted_general(tiny_rows,tiny_cols,q.ab,q.ae,1000,1000,q.bb,q.be,1001,1001);
   tiny_checksum+=x[(rep+3)%32][(rep*7+1)%32];
 }
 auto tg1=Clock::now();
 auto td0=Clock::now();
 for(int rep=0;rep<tiny_repeats;++rep)for(const auto&q:queries){
   const auto x=ah3::packed_pair_state_census_sorted(tiny_rows,tiny_cols,q.ab,q.ae,1000,1000,q.bb,q.be,1001,1001);
   tiny_checksum+=x[(rep+3)%32][(rep*7+1)%32];
 }
 auto td1=Clock::now();
 const auto tiny_general_ms=chrono::duration<double,milli>(tg1-tg0).count();
 const auto tiny_direct_ms=chrono::duration<double,milli>(td1-td0).count();
 cout<<"tiny_real_shape_queries="<<queries.size()<<"\\ntiny_repeats="<<tiny_repeats
     <<"\\ntiny_general_ms="<<tiny_general_ms<<"\\ntiny_direct_ms="<<tiny_direct_ms
     <<"\\ntiny_direct_speedup="<<(tiny_general_ms/tiny_direct_ms)
     <<"\\ntiny_checksum="<<tiny_checksum<<"\\n";

 cout<<"synthetic_join_benchmark_v1\\n"<<"path_records_per_side=2400\\nrepeats="<<repeats
     <<"\\ncache_build_ms="<<build_ms<<"\\nreference_queries_ms="<<ref_ms
     <<"\\ncached_queries_ms="<<cache_ms<<"\\ncache_total_bytes="<<bytes(ca)+bytes(cb)
     <<"\\nquery_speedup="<<(ref_ms/cache_ms)<<"\\namortized_cached_ms="<<(build_ms+cache_ms)
     <<"\\nchecksum="<<checksum<<"\\n";
}