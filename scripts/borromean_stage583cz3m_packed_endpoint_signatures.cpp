#include <bits/stdc++.h>
#include <sys/resource.h>
using namespace std; using u64=uint64_t;
static constexpr uint32_t R=1629156,C=791676,N=R+C;
static constexpr u64 E=2984225,PATHS=188735227,PAIRS=41436748;
static constexpr uint32_t CMASK=(1u<<20)-1;
struct DSU{
 vector<uint32_t> p,s;
 DSU():p(N),s(N,1){iota(p.begin(),p.end(),0);}
 uint32_t find(uint32_t x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}
 void join(uint32_t a,uint32_t b){a=find(a);b=find(b);if(a==b)return;if(s[a]<s[b])swap(a,b);p[b]=a;s[a]+=s[b];}
};
int main(int argc,char**argv){
 if(argc!=2)return 2;
 vector<vector<uint32_t>> rn(R),cn(C); DSU d;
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
    rn[row].push_back((uint32_t)c);cn[c].push_back(row);d.join(row,R+(uint32_t)c);++edges;
   }else ++p;
  }++row;
 }
 if(row!=R||edges!=E){cerr<<"input mismatch rows="<<row<<" edges="<<edges<<"\n";return 6;}

 // Group non-isolated column vertices by connected component.
 vector<vector<uint32_t>> component_cols(N);
 for(uint32_t c=0;c<C;++c)if(!cn[c].empty())component_cols[d.find(R+c)].push_back(c);
 vector<uint16_t> count(R,0);vector<uint32_t> touched;touched.reserve(200000);
 vector<int32_t> pair_index(R,-1);
 u64 total_paths=0,total_pairs=0,component_count=0,checksum=1469598103934665603ULL;
 u64 max_component_paths=0,max_component_pairs=0,max_component_payload=0;
 uint32_t global_max_mult=0;u64 sum_component_payload=0;
 for(uint32_t root=0;root<N;++root){
  auto &cols=component_cols[root];if(cols.empty())continue;
  ++component_count;
  vector<uint64_t> offsets(cols.size()+1,0);
  vector<uint32_t> endpoint_rows;vector<uint16_t> multiplicity;
  u64 comp_paths=0;uint32_t comp_max_mult=0;
  // Pass 1: CSR endpoint-pair index and multiplicities for this component only.
  for(size_t ci=0;ci<cols.size();++ci){
   uint32_t c0=cols[ci];touched.clear();
   for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)
    for(uint32_t r0:cn[cm])if(r0!=rm){
     if(count[r0]==0)touched.push_back(r0);
     if(count[r0]==UINT16_MAX){cerr<<"multiplicity overflow\n";return 7;}
     ++count[r0];
    }
   sort(touched.begin(),touched.end());
   for(uint32_t r0:touched){
    uint16_t m=count[r0];comp_paths+=m;comp_max_mult=max<uint32_t>(comp_max_mult,m);
    endpoint_rows.push_back(r0);multiplicity.push_back(m);count[r0]=0;
   }
   offsets[ci+1]=endpoint_rows.size();
  }
  u64 comp_pairs=endpoint_rows.size();
  if(comp_paths==0||comp_pairs==0){cerr<<"nonisolated component without paths?\n";return 8;}
  // Pass 2: materialize only this component's packed internal-vertex pairs.
  vector<u64> packed_paths(comp_paths);
  vector<uint32_t> cursor(comp_pairs);
  for(uint32_t i=0;i<comp_pairs;++i)cursor[i]=(uint32_t)offsets[i];
  for(size_t ci=0;ci<cols.size();++ci){
   uint32_t c0=cols[ci];
   for(uint64_t i=offsets[ci];i<offsets[ci+1];++i)pair_index[endpoint_rows[i]]=(int32_t)i;
   for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)
    for(uint32_t r0:cn[cm])if(r0!=rm){
     int32_t idx=pair_index[r0];if(idx<0){cerr<<"missing endpoint pair\n";return 9;}
     uint32_t pos=cursor[(uint32_t)idx]++;
     if(pos>=offsets[ci+1] && ci+1==cols.size()){cerr<<"bad CSR write\n";return 10;}
     u64 code=(u64(rm)<<20)|u64(cm);packed_paths[pos]=code;
     checksum^=code;checksum*=1099511628211ULL;
    }
   for(uint64_t i=offsets[ci];i<offsets[ci+1];++i){
    uint32_t idx=(uint32_t)i;
    if(cursor[idx]!=offsets[idx]+multiplicity[idx]){cerr<<"CSR underfill\n";return 11;}
    pair_index[endpoint_rows[idx]]=-1;
   }
  }
  for(u64 code:packed_paths)if((code>>20)>=R||(code&CMASK)>=C){cerr<<"packed index out of range\n";return 12;}
  u64 payload=comp_paths*sizeof(u64)+comp_pairs*sizeof(uint32_t)
   +comp_pairs*sizeof(uint16_t)+(cols.size()+1)*sizeof(uint64_t)
   +comp_pairs*sizeof(uint32_t);
  max_component_paths=max(max_component_paths,comp_paths);
  max_component_pairs=max(max_component_pairs,comp_pairs);
  max_component_payload=max(max_component_payload,payload);
  sum_component_payload+=payload;
  total_paths+=comp_paths;total_pairs+=comp_pairs;
  global_max_mult=max(global_max_mult,comp_max_mult);
 }
 if(total_paths!=PATHS||total_pairs!=PAIRS||global_max_mult!=355){
  cerr<<"global mismatch paths="<<total_paths<<" pairs="<<total_pairs<<" max_mult="<<global_max_mult<<"\n";return 13;
 }
 struct rusage usage{};getrusage(RUSAGE_SELF,&usage);
 cout<<"{\"stage\":\"583-CZ.3-M-component-local-packed-endpoint-signatures\","
  <<"\"status\":\"passed\",\"rows\":"<<R<<",\"columns\":"<<C<<",\"edges\":"<<edges<<","
  <<"\"nonisolated_components\":"<<component_count<<","
  <<"\"simple_length3_paths\":"<<total_paths<<",\"distinct_endpoint_pairs\":"<<total_pairs<<","
  <<"\"maximum_paths_per_endpoint_pair\":"<<global_max_mult<<","
  <<"\"maximum_component_paths\":"<<max_component_paths<<","
  <<"\"maximum_component_endpoint_pairs\":"<<max_component_pairs<<","
  <<"\"maximum_component_csr_payload_bytes\":"<<max_component_payload<<","
  <<"\"maximum_component_csr_payload_GiB\":"<<setprecision(9)<<(double)max_component_payload/(1024.0*1024*1024)<<","
  <<"\"sum_of_component_csr_payload_bytes\":"<<sum_component_payload<<","
  <<"\"peak_rss_KiB\":"<<usage.ru_maxrss<<","
  <<"\"packed_internal_pair_checksum_fnv1a\":\""<<hex<<checksum<<"\","
  <<"\"method\":\"Two-pass exact CSR materialization, one connected component at a time; each length-three path stores its two internal vertices in one uint64. Component buffers are released before the next component.\","
  <<"\"scope\":\"Full-input signature materialization and memory profile only; no endpoint-pair joins, disjoint path-pair total, or C8 count.\"}\n";
}
