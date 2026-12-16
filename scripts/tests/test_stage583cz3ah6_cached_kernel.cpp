#include "../borromean_stage583cz3ah6_cached_kernel.hpp"
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <random>
#include <vector>
using namespace std;
static uint64_t pack(uint32_t r,uint32_t c,uint8_t s,uint8_t p){
 return (uint64_t(r)<<26)|(uint64_t(c)<<6)|(uint64_t(s)<<3)|p;
}
static bool rowcmp(uint64_t a,uint64_t b){auto x=ah3::from_ag_packed(a),y=ah3::from_ag_packed(b);return x.row!=y.row?x.row<y.row:x.col<y.col;}
static bool colcmp(uint64_t a,uint64_t b){auto x=ah3::from_ag_packed(a),y=ah3::from_ag_packed(b);return x.col!=y.col?x.col<y.col:x.row<y.row;}
static void check(vector<uint64_t> a,vector<uint64_t> b,uint32_t afr,uint32_t afc,uint32_t bfr,uint32_t bfc){
 sort(a.begin(),a.end(),rowcmp);sort(b.begin(),b.end(),rowcmp);
 vector<uint64_t> ac=a,bc=b;sort(ac.begin(),ac.end(),colcmp);sort(bc.begin(),bc.end(),colcmp);
 vector<uint64_t> rows=a,cols=ac;
 const size_t ab=0,ae=a.size(),bb=rows.size(),be=bb+b.size();
 rows.insert(rows.end(),b.begin(),b.end()); cols.insert(cols.end(),bc.begin(),bc.end());
 const auto ref=ah3::packed_pair_state_census_sorted(rows,cols,ab,ae,afr,afc,bb,be,bfr,bfc);
 const auto general=ah3::packed_pair_state_census_sorted_general(rows,cols,ab,ae,afr,afc,bb,be,bfr,bfc);
 if(ref!=general){cerr<<"small-slice direct/general 32x32 mismatch\\n";abort();}
 const auto ca=ah6cache::CachedPath::build(rows,cols,ab,ae);
 const auto cb=ah6cache::CachedPath::build(rows,cols,bb,be);
 const auto got=ah6cache::census(ca,cb,afr,afc,bfr,bfc);
 if(ref!=got){
   for(int x=0;x<32;++x)for(int y=0;y<32;++y)if(ref[x][y]!=got[x][y]){
     cerr<<"32x32 mismatch state="<<x<<","<<y<<" ref="<<ref[x][y]<<" got="<<got[x][y]
         <<" slices="<<a.size()<<","<<b.size()<<" forbidden="<<afr<<","<<afc<<";"<<bfr<<","<<bfc<<"\\n";
     abort();
   }
 }
 const auto e12=uint8_t(1),e21=uint8_t(2),bit12=uint8_t(1),bit21=uint8_t(0);
 if(ah3::classify(ref,e12,bit12,e21,bit21)!=ah3::classify(got,e12,bit12,e21,bit21)){cerr<<"30x2 mismatch\\n";abort();}
}

static void check_component_cache(){
 vector<uint64_t> rows={
  pack(1,1,1,0),pack(1,2,2,1),pack(2,1,3,2),pack(2,2,4,3),
  pack(3,3,1,4),pack(3,4,2,5),pack(4,3,3,6),pack(4,4,4,7),
  pack(5,5,1,0),pack(5,6,2,1),pack(6,5,3,2),pack(6,6,4,3)};
 sort(rows.begin(),rows.end(),rowcmp);
 vector<uint64_t> cols=rows;sort(cols.begin(),cols.end(),colcmp);
 ah6cache::ComponentCache cache(1<<20);
 const auto first=ah6cache::census_slices(cache,10,0,4,1,1,20,4,8,2,2,rows,cols,0);
 const auto second=ah6cache::census_slices(cache,10,0,4,1,2,20,4,8,2,1,rows,cols,0);
 const auto ref=ah3::packed_pair_state_census_sorted(rows,cols,0,4,1,2,4,8,2,1);
 if(second!=ref||cache.builds()!=2||cache.hits()!=2||cache.retained_bytes()==0)
   throw runtime_error("AH.6 component cache reuse failed");
 (void)first;
 ah6cache::ComponentCache no_store(1);
 (void)ah6cache::census_slices(no_store,10,0,4,1,1,20,4,8,2,2,rows,cols,0);
 (void)ah6cache::census_slices(no_store,10,0,4,1,2,20,4,8,2,1,rows,cols,0);
 if(no_store.builds()!=4||no_store.retained_bytes()!=0)
   throw runtime_error("AH.6 byte-budget bypass failed");
 ah6cache::ComponentCache small_slice(1<<20);
 (void)ah6cache::census_slices(small_slice,10,0,4,1,1,20,4,8,2,2,rows,cols);
 if(small_slice.builds()!=0||small_slice.fallbacks()!=1)
   throw runtime_error("AH.6 small-slice reference fallback failed");
}
int main(){
 if(!ah3::packed_pair_state_uses_direct(32,32) ||
    !ah3::packed_pair_state_uses_direct(24,64) ||
    ah3::packed_pair_state_uses_direct(16,96) ||
    !ah3::packed_pair_state_uses_direct(32,64) ||
    ah3::packed_pair_state_uses_direct(16,128) ||\n    ah3::packed_pair_state_uses_direct(20,99) ||
    ah3::packed_pair_state_uses_direct(33,64) ||
    !ah3::packed_pair_state_uses_direct(0,128)) {
   cerr<<"AH.6 shape-aware dispatch predicate mismatch\\n"; return 3;
 }

 check_component_cache();
 vector<uint64_t> threshold_a,threshold_b,balanced_a,balanced_b,skinny_a,skinny_b;
 vector<uint64_t> balanced2_a,balanced2_b,skinny2_a,skinny2_b,over_a,over_b,exception_a,exception_b;
 auto fill=[](vector<uint64_t>& v,uint32_t n,uint32_t ro,uint32_t co){
   for(uint32_t k=0;k<n;++k)v.push_back(pack(k+ro,k+co,1+(k%4),k%8));
 };
 fill(threshold_a,32,0,1);fill(threshold_b,32,40,41);
 fill(balanced_a,24,100,101);fill(balanced_b,64,200,201);
 fill(skinny_a,16,300,301);fill(skinny_b,96,400,401);
 fill(balanced2_a,32,500,501);fill(balanced2_b,64,600,601);
 fill(skinny2_a,16,700,701);fill(skinny2_b,128,800,801);
 fill(over_a,33,900,901);fill(over_b,64,1000,1001);\n fill(exception_a,20,1100,1101);fill(exception_b,99,1200,1201);
 check(threshold_a,threshold_b,1900,1901,1902,1903); // 32x32=1024: direct
 check(balanced_a,balanced_b,1900,1901,1902,1903); // 24x64=1536, balanced: direct
 check(skinny_a,skinny_b,1900,1901,1902,1903); // 16x96=1536, skinny: general
 check(balanced2_a,balanced2_b,1900,1901,1902,1903); // 32x64=2048, balanced: direct
 check(skinny2_a,skinny2_b,1900,1901,1902,1903); // 16x128=2048, skinny: general
 check(over_a,over_b,1900,1901,1902,1903); // 33x64=2112: general\n check(exception_a,exception_b,1900,1901,1902,1903); // 20x99=1980: observed real-slice exception, general
 check({pack(1,1,1,0),pack(1,1,2,1),pack(1,2,3,2),pack(2,1,4,3),pack(2,2,1,4),pack(3,3,2,5)},
       {pack(1,1,2,6),pack(1,2,3,7),pack(2,1,4,0),pack(2,2,1,1),pack(3,3,2,2)},1,1,2,2);
 mt19937_64 rng(0x583c3a6);
 for(int t=0;t<500;++t){
   vector<uint64_t>a,b;int na=1+rng()%45,nb=1+rng()%45;
   for(int i=0;i<na;++i)a.push_back(pack(rng()%9,rng()%9,1+rng()%4,rng()%8));
   for(int i=0;i<nb;++i)b.push_back(pack(rng()%9,rng()%9,1+rng()%4,rng()%8));
   uint32_t afr=rng()%9,afc=rng()%9,bfr=rng()%9,bfc=rng()%9;
   check(a,b,afr,afc,bfr,bfc);
 }
 cout<<"AH.6 cached kernel: 501 differential cases passed (32x32 and 30x2); direct/general kernel (including shape-aware 1024/1536/2048/2112 dispatch cases), bounded cache reuse/bypass and small-slice fallback passed.\n";
}