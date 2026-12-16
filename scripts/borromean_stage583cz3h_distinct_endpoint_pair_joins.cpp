#include <bits/stdc++.h>
using namespace std; using u64=uint64_t;
int main(int argc,char**argv){
 if(argc!=2)return 2;
 constexpr uint32_t R=1629156,C=791676;
 constexpr u64 EXPECTED_EDGES=2984225,EXPECTED_PATHS=188735227,EXPECTED_ENDPOINT_PAIRS=41436748;
 vector<vector<uint32_t>> rn(R),cn(C);
 ifstream in(argv[1]);if(!in)return 3;string line;uint32_t row=0;u64 edges=0;
 while(getline(in,line)){
  auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){
   if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C)return 5;while(p<line.size()&&line[p]!=',')++p;++p;while(p<line.size()&&isdigit((unsigned char)line[p]))++p;while(p<line.size()&&line[p]!=']')++p;++p;rn[row].push_back((uint32_t)c);cn[c].push_back(row);++edges;}else ++p;
  }++row;
 }
 if(row!=R||edges!=EXPECTED_EDGES)return 6;
 vector<vector<uint32_t>> endpoints(C);
 vector<uint32_t> mark(R,0),touched;touched.reserve(200000);
 u64 paths=0,pairs=0;
 for(uint32_t c0=0;c0<C;++c0){
  touched.clear();
  for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){++paths;if(mark[r0]!=c0+1){mark[r0]=c0+1;touched.push_back(r0);}}
  sort(touched.begin(),touched.end());endpoints[c0]=move(touched);touched.clear();pairs+=endpoints[c0].size();
 }
 if(paths!=EXPECTED_PATHS||pairs!=EXPECTED_ENDPOINT_PAIRS)return 7;
 u64 candidate_pairs=0,endpoint_pairs_with_candidate=0;
 for(uint32_t c1=0;c1<C;++c1){
  for(uint32_t r1:endpoints[c1]){
   bool any=false;
   for(uint32_t c2:rn[r1]){
    if(c2<=c1)continue;
    const auto &v=endpoints[c2];
    for(uint32_t r2:cn[c1]){
     if(r2==r1)continue;
     if(binary_search(v.begin(),v.end(),r2)){++candidate_pairs;any=true;}
    }
   }
   if(any)++endpoint_pairs_with_candidate;
  }
 }
 cout<<"{\"stage\":\"583-CZ.3-H-distinct-endpoint-pair-joins\",\"status\":\"passed\","
     <<"\"rows\":"<<R<<",\"columns\":"<<C<<",\"edges\":"<<edges<<","
     <<"\"simple_length3_paths\":"<<paths<<",\"distinct_endpoint_pairs\":"<<pairs<<","
     <<"\"unordered_distinct_endpoint_pair_joins_with_cross_edges\":"<<candidate_pairs<<","
     <<"\"endpoint_pairs_participating_in_at_least_one_join\":"<<endpoint_pairs_with_candidate<<","
     <<"\"interpretation\":\"Counts unordered pairs of distinct endpoint pairs (c1,r1),(c2,r2), with c1<c2, both represented by at least one simple 3-path, and both cross edges (r1,c2),(r2,c1) present. Internal path disjointness is not yet enforced.\","
     <<"\"scope\":\"Structural candidate census only; not a simple 8-cycle count.\"}\n";
}
