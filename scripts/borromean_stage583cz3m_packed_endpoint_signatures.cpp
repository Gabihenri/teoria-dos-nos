#include <bits/stdc++.h>
#include <sys/resource.h>
using namespace std;
using u64=uint64_t;
static constexpr uint32_t R=1629156,C=791676;
static constexpr u64 E=2984225,PATHS=188735227,PAIRS=41436748;
static constexpr uint32_t CMASK=(1u<<20)-1;
int main(int argc,char**argv){
 if(argc!=2)return 2;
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
 if(row!=R||edges!=E){cerr<<"input mismatch rows="<<row<<" edges="<<edges<<"\\n";return 6;}

 // Pass 1: build compact CSR of endpoint pairs and their path multiplicities.
 vector<uint64_t> offsets(C+1,0);
 vector<uint32_t> endpoint_rows;endpoint_rows.reserve(PAIRS);
 vector<uint16_t> multiplicity;multiplicity.reserve(PAIRS);
 vector<uint16_t> count(R,0);vector<uint32_t> touched;touched.reserve(200000);
 u64 paths=0;uint32_t max_mult=0;
 for(uint32_t c0=0;c0<C;++c0){
  touched.clear();
  for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)
   for(uint32_t r0:cn[cm])if(r0!=rm){
    if(count[r0]==0)touched.push_back(r0);
    if(count[r0]==UINT16_MAX){cerr<<"multiplicity overflow\\n";return 7;}
    ++count[r0];
   }
  sort(touched.begin(),touched.end());
  for(uint32_t r0:touched){
   uint16_t m=count[r0];paths+=m;max_mult=max<uint32_t>(max_mult,m);
   endpoint_rows.push_back(r0);multiplicity.push_back(m);count[r0]=0;
  }
  offsets[c0+1]=endpoint_rows.size();
 }
 if(paths!=PATHS||endpoint_rows.size()!=PAIRS||max_mult!=355){cerr<<"pass1 mismatch paths="<<paths<<" pairs="<<endpoint_rows.size()<<" max="<<max_mult<<"\\n";return 8;}

 // Pass 2: place each internal (row,column) pair in its endpoint-pair CSR slice.
 // 21 bits encode an internal row and 20 bits encode an internal column.
 vector<u64> packed_paths(paths);
 vector<uint32_t> cursor(PAIRS);
 for(uint32_t i=0;i<PAIRS;++i)cursor[i]=(uint32_t)offsets[i];
 vector<int32_t> pair_index(R,-1);
 u64 checksum=1469598103934665603ULL;
 for(uint32_t c0=0;c0<C;++c0){
  for(uint64_t i=offsets[c0];i<offsets[c0+1];++i)pair_index[endpoint_rows[i]]=(int32_t)i;
  for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)
   for(uint32_t r0:cn[cm])if(r0!=rm){
    int32_t idx=pair_index[r0];if(idx<0){cerr<<"missing endpoint pair c="<<c0<<" r="<<r0<<"\\n";return 9;}
    uint32_t pos=cursor[(uint32_t)idx]++;
    if(pos>=offsets[(uint32_t)idx+1]){cerr<<"CSR overflow idx="<<idx<<" pos="<<pos<<" end="<<offsets[(uint32_t)idx+1]<<"\\n";return 10;}
    u64 code=(u64(rm)<<20)|u64(cm);
    packed_paths[pos]=code;
    checksum^=code;checksum*=1099511628211ULL;
   }
  for(uint64_t i=offsets[c0];i<offsets[c0+1];++i){
   uint32_t idx=(uint32_t)i;
   if(cursor[idx]!=offsets[idx]+multiplicity[idx]){cerr<<"CSR underfill idx="<<idx<<" cursor="<<cursor[idx]<<" expected="<<offsets[idx]+multiplicity[idx]<<"\\n";return 11;}
   pair_index[endpoint_rows[idx]]=-1;
  }
 }
 // Check each packed internal pair decodes into the graph's valid index ranges.
 for(u64 code:packed_paths)if((code>>20)>=R||(code&CMASK)>=C){cerr<<"packed decode out of range\\n";return 12;}

 struct rusage usage{};getrusage(RUSAGE_SELF,&usage);
 u64 payload=paths*sizeof(u64)+u64(PAIRS)*sizeof(uint32_t)
   +u64(PAIRS)*sizeof(uint16_t)+u64(C+1)*sizeof(uint64_t)
   +u64(PAIRS)*sizeof(uint32_t);
 cout<<"{\"stage\":\"583-CZ.3-M-packed-endpoint-path-signatures\","
     <<"\"status\":\"passed\","
     <<"\"rows\":"<<R<<",\"columns\":"<<C<<",\"edges\":"<<edges<<","
     <<"\"simple_length3_paths\":"<<paths<<","
     <<"\"distinct_endpoint_pairs\":"<<endpoint_rows.size()<<","
     <<"\"maximum_paths_per_endpoint_pair\":"<<max_mult<<","
     <<"\"packed_path_records_bytes\":"<<paths*sizeof(u64)<<","
     <<"\"endpoint_csr_payload_bytes\":"<<payload<<","
     <<"\"endpoint_csr_payload_GiB\":"<<setprecision(9)<<(double)payload/(1024.0*1024*1024)<<","
     <<"\"peak_rss_KiB\":"<<usage.ru_maxrss<<","
     <<"\"packed_internal_pair_checksum_fnv1a\":\""<<hex<<checksum<<"\","
     <<"\"encoding\":\"one uint64 per path: 21-bit internal row followed by 20-bit internal column; CSR groups by ordered (column endpoint,row endpoint)\","
     <<"\"scope\":\"Exact sparse signature materialization and memory profile only; no endpoint-pair joins, disjoint path-pair total, or C8 count.\"}\n";
}
