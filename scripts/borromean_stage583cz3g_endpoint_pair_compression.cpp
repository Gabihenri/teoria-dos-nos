#include <bits/stdc++.h>
using namespace std;
using u64=uint64_t;
int main(int argc,char**argv){
 if(argc!=2)return 2;
 constexpr uint32_t R=1629156,C=791676;
 constexpr u64 EXPECTED_EDGES=2984225,EXPECTED_PATHS=188735227;
 vector<vector<uint32_t>> rn(R),cn(C);
 ifstream in(argv[1]);if(!in)return 3;
 string line;uint32_t row=0;u64 edges=0;
 while(getline(in,line)){
  auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){
   if(line[p]=='['){
    ++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;
    u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');
    if(c>=C)return 5;
    while(p<line.size()&&line[p]!=',')++p;++p;
    while(p<line.size()&&isdigit((unsigned char)line[p]))++p;
    while(p<line.size()&&line[p]!=']')++p;++p;
    rn[row].push_back((uint32_t)c);cn[c].push_back(row);++edges;
   }else ++p;
  }
  ++row;
 }
 if(row!=R||edges!=EXPECTED_EDGES)return 6;
 vector<uint32_t> count(R,0),touched;touched.reserve(200000);
 map<uint32_t,u64> multiplicity;
 u64 total_paths=0,distinct_pairs=0,max_multiplicity=0,columns_with_pairs=0;
 for(uint32_t c0=0;c0<C;++c0){
  touched.clear();
  for(uint32_t rm:cn[c0]){
   for(uint32_t cm:rn[rm]){
    if(cm==c0)continue;
    for(uint32_t r0:cn[cm]){
     if(r0==rm)continue;
     if(count[r0]++==0)touched.push_back(r0);
    }
   }
  }
  if(!touched.empty())++columns_with_pairs;
  for(uint32_t r0:touched){
   uint32_t m=count[r0];
   total_paths+=m;++distinct_pairs;
   ++multiplicity[m];
   max_multiplicity=max<u64>(max_multiplicity,m);
   count[r0]=0;
  }
 }
 if(total_paths!=EXPECTED_PATHS)return 7;
 cout<<"{\"stage\":\"583-CZ.3-G-endpoint-pair-compression\","
     <<"\"status\":\"passed\","
     <<"\"rows\":"<<R<<",\"columns\":"<<C<<",\"edges\":"<<edges<<","
     <<"\"simple_length3_paths\":"<<total_paths<<","
     <<"\"distinct_endpoint_pairs\":"<<distinct_pairs<<","
     <<"\"path_to_pair_compression_ratio\":"<<setprecision(12)<<(double)total_paths/(double)distinct_pairs<<","
     <<"\"columns_with_pairs\":"<<columns_with_pairs<<","
     <<"\"maximum_paths_per_endpoint_pair\":"<<max_multiplicity<<","
     <<"\"multiplicity_histogram\":{";
 bool first=true;for(auto [m,n]:multiplicity){if(!first)cout<<",";first=false;cout<<"\""<<m<<"\":"<<n;}
 cout<<"},\"method\":\"For each column endpoint c0, enumerate all length-three paths c0-rm-cm-r0; use a row counter array and touched list to aggregate multiplicity by endpoint pair (c0,r0) without storing paths.\","
     <<"\"scope\":\"Unlabelled bipartite incidence graph; no 8-cycle count computed.\"}\n";
}
