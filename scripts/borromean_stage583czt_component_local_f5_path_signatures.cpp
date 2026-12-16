#include <bits/stdc++.h>
#include <sys/resource.h>
using namespace std; using u64=uint64_t;
static constexpr uint32_t R=1629156,C=791676,N=R+C;
static constexpr u64 E=2984225,PATHS=188735227,PAIRS=41436748;
static constexpr uint8_t INV5[5]={0,1,3,2,4};
static constexpr uint32_t CMASK=(1u<<20)-1;
struct DSU{vector<uint32_t>p,s;DSU():p(N),s(N,1){iota(p.begin(),p.end(),0);}
 uint32_t find(uint32_t x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}
 void join(uint32_t a,uint32_t b){a=find(a);b=find(b);if(a==b)return;if(s[a]<s[b])swap(a,b);p[b]=a;s[a]+=s[b];}};
int main(int argc,char**argv){
 if(argc!=2)return 2;
 vector<vector<pair<uint32_t,uint8_t>>>rn(R),cn(C);DSU d;ifstream in(argv[1]);if(!in)return 3;
 string line;uint32_t row=0;u64 edges=0;
 while(getline(in,line)){auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;
   u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C)return 5;
   while(p<line.size()&&line[p]!=',')++p;++p;u64 val=0;while(p<line.size()&&isdigit((unsigned char)line[p]))val=val*10+(line[p++]-'0');if(val<1||val>4)return 16;while(p<line.size()&&line[p]!=']')++p;++p;
   rn[row].push_back({(uint32_t)c,(uint8_t)val});cn[c].push_back({row,(uint8_t)val});d.join(row,R+(uint32_t)c);++edges;
  }else ++p;}++row;
 }
 if(row!=R||edges!=E){cerr<<"input mismatch rows="<<row<<" edges="<<edges<<"\n";return 6;}
 vector<vector<uint32_t>> component_cols(N);
 for(uint32_t c=0;c<C;++c)if(!cn[c].empty())component_cols[d.find(R+c)].push_back(c);
 vector<uint16_t> count(R,0);vector<uint32_t> touched;touched.reserve(200000);
 vector<int32_t> pair_index(R,-1);
 u64 total_paths=0,total_pairs=0,components_with_paths=0,checksum=1469598103934665603ULL;
 u64 max_comp_paths=0,max_comp_pairs=0,max_payload=0,sum_payload=0;uint32_t global_max_mult=0;u64 signature_hist[5]={0,0,0,0,0};
 for(uint32_t root=0;root<N;++root){
  auto &cols=component_cols[root];if(cols.empty())continue;
  vector<uint64_t> col_pair_offsets(cols.size()+1,0);
  vector<uint32_t> endpoint_rows;vector<uint16_t> multiplicity;
  u64 comp_paths=0;uint32_t comp_max_mult=0;
  for(size_t ci=0;ci<cols.size();++ci){
   uint32_t c0=cols[ci];touched.clear();
   for(auto [rm,a]:cn[c0])for(auto [cm,b]:rn[rm])if(cm!=c0)for(auto [r0,z]:cn[cm])if(r0!=rm){
    if(count[r0]==0)touched.push_back(r0);if(count[r0]==UINT16_MAX){cerr<<"multiplicity overflow\n";return 7;}++count[r0];
   }
   sort(touched.begin(),touched.end());
   for(uint32_t r0:touched){uint16_t m=count[r0];comp_paths+=m;comp_max_mult=max<uint32_t>(comp_max_mult,m);
    endpoint_rows.push_back(r0);multiplicity.push_back(m);count[r0]=0;}
   col_pair_offsets[ci+1]=endpoint_rows.size();
  }
  uint64_t comp_pairs=endpoint_rows.size();
  if(comp_paths==0&&comp_pairs==0)continue;
  if(comp_paths==0||comp_pairs==0){cerr<<"path/pair zero mismatch\n";return 8;}
  vector<uint64_t> path_offsets(comp_pairs+1,0);
  for(uint64_t i=0;i<comp_pairs;++i)path_offsets[i+1]=path_offsets[i]+multiplicity[i];
  if(path_offsets.back()!=comp_paths){cerr<<"path prefix mismatch\n";return 9;}
  vector<u64> packed_paths(comp_paths);vector<uint32_t> cursor(comp_pairs);
  for(uint32_t i=0;i<comp_pairs;++i)cursor[i]=(uint32_t)path_offsets[i];
  for(size_t ci=0;ci<cols.size();++ci){
   uint32_t c0=cols[ci];
   for(uint64_t i=col_pair_offsets[ci];i<col_pair_offsets[ci+1];++i)pair_index[endpoint_rows[i]]=(int32_t)i;
   for(auto [rm,a]:cn[c0])for(auto [cm,b]:rn[rm])if(cm!=c0)for(auto [r0,z]:cn[cm])if(r0!=rm){
    int32_t idx=pair_index[r0];if(idx<0){cerr<<"missing endpoint pair c="<<c0<<" r="<<r0<<"\n";return 10;}
    uint32_t pos=cursor[(uint32_t)idx]++;
    if(pos>=path_offsets[(uint32_t)idx+1]){cerr<<"CSR overflow\n";return 11;}
    uint8_t sig=(uint8_t)((a*z*INV5[b])%5);u64 code=(u64(rm)<<23)|(u64(cm)<<3)|sig;packed_paths[pos]=code;++signature_hist[sig];checksum^=code;checksum*=1099511628211ULL;
   }
   for(uint64_t i=col_pair_offsets[ci];i<col_pair_offsets[ci+1];++i){
    uint32_t idx=(uint32_t)i;if(cursor[idx]!=path_offsets[idx]+multiplicity[idx]){cerr<<"CSR underfill\n";return 12;}
    pair_index[endpoint_rows[idx]]=-1;
   }
  }
  for(u64 code:packed_paths)if((code>>23)>=R||((code>>3)&CMASK)>=C||(code&7)<1||(code&7)>4){cerr<<"packed signature record out of range\n";return 13;}
  u64 payload=comp_paths*sizeof(u64)+comp_pairs*sizeof(uint32_t)+comp_pairs*sizeof(uint16_t)
   +(cols.size()+1)*sizeof(uint64_t)+(comp_pairs+1)*sizeof(uint64_t)+comp_pairs*sizeof(uint32_t);
  ++components_with_paths;max_comp_paths=max(max_comp_paths,comp_paths);max_comp_pairs=max(max_comp_pairs,comp_pairs);
  max_payload=max(max_payload,payload);sum_payload+=payload;total_paths+=comp_paths;total_pairs+=comp_pairs;
  global_max_mult=max(global_max_mult,comp_max_mult);
 }
 if(signature_hist[1]+signature_hist[2]+signature_hist[3]+signature_hist[4]!=total_paths){cerr<<"signature histogram mismatch\n";return 17;}
 if(total_paths!=PATHS||total_pairs!=PAIRS||global_max_mult!=355){
  cerr<<"global mismatch paths="<<total_paths<<" pairs="<<total_pairs<<" max="<<global_max_mult<<"\n";return 14;}
 struct rusage usage{};getrusage(RUSAGE_SELF,&usage);
 cout<<"{\"stage\":\"583-CZ.3-T-component-local-packed-F5-path-signatures\","
  <<"\"status\":\"passed\",\"rows\":"<<R<<",\"columns\":"<<C<<",\"edges\":"<<edges<<","
  <<"\"components_with_paths\":"<<components_with_paths<<",\"simple_length3_paths\":"<<total_paths
  <<",\"distinct_endpoint_pairs\":"<<total_pairs<<",\"maximum_paths_per_endpoint_pair\":"<<global_max_mult
  <<",\"maximum_component_paths\":"<<max_comp_paths<<",\"maximum_component_endpoint_pairs\":"<<max_comp_pairs
  <<",\"maximum_component_csr_payload_bytes\":"<<max_payload
  <<",\"maximum_component_csr_payload_GiB\":"<<setprecision(9)<<(double)max_payload/(1024.0*1024*1024)
  <<",\"sum_of_component_csr_payload_bytes\":"<<sum_payload<<",\"peak_rss_KiB\":"<<usage.ru_maxrss
  <<",\"packed_path_signature_checksum_fnv1a\":\""<<hex<<checksum<<"\","<<dec
  <<"\"path_signature_histogram_F5\":{\"1\":"<<signature_hist[1]<<",\"2\":"<<signature_hist[2]<<",\"3\":"<<signature_hist[3]<<",\"4\":"<<signature_hist[4]<<"},"
  <<"\"method\":\"Two-pass component-local CSR; each uint64 stores both internal vertices and the F5 path signature.\","
  <<"\"scope\":\"Full-input path-signature materialization only; weighted joins and the global C8 holonomy distribution remain uncomputed.\"}\n";
}
