#include "../borromean_stage583cz3ah3_pair_census.hpp"
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <random>
#include <string>
#include <vector>
using namespace std;
using Clock=chrono::steady_clock;
static uint64_t pack(uint32_t r,uint32_t c,uint8_t s,uint8_t p){
 return (uint64_t(r)<<26)|(uint64_t(c)<<6)|(uint64_t(s)<<3)|p;
}
static bool rowcmp(uint64_t a,uint64_t b){auto x=ah3::from_ag_packed(a),y=ah3::from_ag_packed(b);return x.row!=y.row?x.row<y.row:x.col<y.col;}
static bool colcmp(uint64_t a,uint64_t b){auto x=ah3::from_ag_packed(a),y=ah3::from_ag_packed(b);return x.col!=y.col?x.col<y.col:x.row<y.row;}
struct Case{size_t ab,ae,bb,be;size_t na,nb;string pattern;};
int main(){
 mt19937_64 rng(0x583c3a6d15ULL);
 const vector<pair<size_t,size_t>> shapes={{16,16},{20,99},{32,32},{33,32},{48,32},{49,32},{24,64},{16,96},{64,32},{16,128},{32,64},{33,64},{64,64},{128,128}};
 const vector<string> patterns={"disjoint","shared_rows","shared_cols","shared_coordinates"};
 vector<uint64_t> rows,cols;vector<Case> cases;
 for(const auto& pattern:patterns) for(auto [na,nb]:shapes){
  vector<uint64_t>a,b,ac,bc;
  for(size_t i=0;i<na;++i)a.push_back(pack(uint32_t(i),uint32_t(i+1000),uint8_t(1+rng()%4),uint8_t(rng()%8)));
  for(size_t i=0;i<nb;++i){
   uint32_t r=uint32_t(i+10000),c=uint32_t(i+11000);
   if(pattern=="shared_rows"||pattern=="shared_coordinates")r=uint32_t(i%na);
   if(pattern=="shared_cols"||pattern=="shared_coordinates")c=uint32_t((i%nb)+1000);
   b.push_back(pack(r,c,uint8_t(1+rng()%4),uint8_t(rng()%8)));
  }
  ac=a;bc=b;sort(a.begin(),a.end(),rowcmp);sort(b.begin(),b.end(),rowcmp);
  sort(ac.begin(),ac.end(),colcmp);sort(bc.begin(),bc.end(),colcmp);
  Case q{rows.size(),rows.size()+a.size(),rows.size()+a.size(),rows.size()+a.size()+b.size(),na,nb,pattern};
  rows.insert(rows.end(),a.begin(),a.end());rows.insert(rows.end(),b.begin(),b.end());
  cols.insert(cols.end(),ac.begin(),ac.end());cols.insert(cols.end(),bc.begin(),bc.end());
  cases.push_back(q);
 }
 uint64_t checksum=0;
 for(const auto&q:cases){
  const int repeats=max(10,min(1000,int(2000000/(q.na*q.nb))));
  auto d=ah3::packed_pair_state_census_direct_sorted(rows,q.ab,q.ae,999999,999999,q.bb,q.be,999998,999998);
  auto g=ah3::packed_pair_state_census_sorted_general(rows,cols,q.ab,q.ae,999999,999999,q.bb,q.be,999998,999998);
  if(d!=g){cerr<<"differential mismatch pattern="<<q.pattern<<" shape="<<q.na<<"x"<<q.nb<<"\\n";return 2;}
  auto t0=Clock::now();
  for(int k=0;k<repeats;++k){auto x=ah3::packed_pair_state_census_direct_sorted(rows,q.ab,q.ae,999999,999999,q.bb,q.be,999998,999998);checksum+=x[k%32][(k*7)%32];}
  auto t1=Clock::now();
  for(int k=0;k<repeats;++k){auto x=ah3::packed_pair_state_census_sorted_general(rows,cols,q.ab,q.ae,999999,999999,q.bb,q.be,999998,999998);checksum+=x[k%32][(k*7)%32];}
  auto t2=Clock::now();
  const auto direct=chrono::duration<double,milli>(t1-t0).count();
  const auto general=chrono::duration<double,milli>(t2-t1).count();
  cout<<"pattern="<<q.pattern<<" shape="<<q.na<<"x"<<q.nb<<" product="<<q.na*q.nb
      <<" repeats="<<repeats<<" direct_ms="<<direct<<" general_ms="<<general
      <<" general_over_direct="<<(direct?general/direct:0)<<"\\n";
 }
 cout<<"overlap_threshold_checksum="<<checksum<<"\\n";
}
