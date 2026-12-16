#include <bits/stdc++.h>
#include <sys/resource.h>
using namespace std; using u64=uint64_t;
static constexpr uint32_t R=1629156,C=791676,N=R+C;
static constexpr u64 E=2984225,PATHS=188735227,PAIRS=41436748;
static constexpr uint32_t CMASK=(1u<<20)-1;
struct DSU{vector<uint32_t>p,s;DSU():p(N),s(N,1){iota(p.begin(),p.end(),0);}
 uint32_t find(uint32_t x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}
 void join(uint32_t a,uint32_t b){a=find(a);b=find(b);if(a==b)return;if(s[a]<s[b])swap(a,b);p[b]=a;s[a]+=s[b];}};
int main(int argc,char**argv){
 if(argc!=2)return 2;
 vector<vector<uint32_t>>rn(R),cn(C);DSU d;ifstream in(argv[1]);if(!in)return 3;
 string line;uint32_t row=0;u64 edges=0;
 while(getline(in,line)){auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;
   u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C)return 5;
   while(p<line.size()&&line[p]!=',')++p;++p;while(p<line.size()&&isdigit((unsigned char)line[p]))++p;while(p<line.size()&&line[p]!=']')++p;++p;
   rn[row].push_back((uint32_t)c);cn[c].push_back(row);d.join(row,R+(uint32_t)c);++edges;
  }else ++p;}++row;
 }
 if(row!=R||edges!=E){cerr<<"input mismatch "<<row<<" "<<edges<<"\n";return 6;}
 vector<vector<uint32_t>> comp_cols(N);
 for(uint32_t c=0;c<C;++c)if(!cn[c].empty())comp_cols[d.find(R+c)].push_back(c);
 vector<uint16_t> count(R,0);vector<uint32_t> touched;touched.reserve(200000);
 uint32_t target=UINT32_MAX;u64 target_paths=0,target_pairs=0;
 // First pass: locate the component with the largest number of simple 3-paths.
 for(uint32_t root=0;root<N;++root){auto &cols=comp_cols[root];if(cols.empty())continue;
  u64 cp=0,cq=0;
  for(uint32_t c0:cols){touched.clear();
   for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){
    if(count[r0]==0)touched.push_back(r0);if(count[r0]==UINT16_MAX)return 7;++count[r0];
   }
   for(uint32_t r0:touched){cp+=count[r0];++cq;count[r0]=0;}
  }
  if(cp>target_paths){target=root;target_paths=cp;target_pairs=cq;}
 }
 if(target==UINT32_MAX||target_paths!=26626772||target_pairs!=6689209){
  cerr<<"largest-component census mismatch paths="<<target_paths<<" pairs="<<target_pairs<<"\n";return 8;
 }
 const auto &cols=comp_cols[target];
 vector<int32_t> local_col(C,-1);
 for(uint32_t i=0;i<cols.size();++i)local_col[cols[i]]=i;
 // Build endpoint-pair CSR for the target component.
 vector<uint64_t> col_pair_offsets(cols.size()+1,0);
 vector<uint32_t> endpoint_rows;endpoint_rows.reserve(target_pairs);
 vector<uint16_t> multiplicity;multiplicity.reserve(target_pairs);
 for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];touched.clear();
  for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){
   if(count[r0]==0)touched.push_back(r0);if(count[r0]==UINT16_MAX)return 9;++count[r0];
  }
  sort(touched.begin(),touched.end());
  for(uint32_t r0:touched){endpoint_rows.push_back(r0);multiplicity.push_back(count[r0]);count[r0]=0;}
  col_pair_offsets[ci+1]=endpoint_rows.size();
 }
 if(endpoint_rows.size()!=target_pairs)return 10;
 vector<uint64_t> path_offsets(target_pairs+1,0);
 for(u64 i=0;i<target_pairs;++i)path_offsets[i+1]=path_offsets[i]+multiplicity[i];
 if(path_offsets.back()!=target_paths)return 11;
 vector<u64> packed(target_paths);vector<uint32_t> cursor(target_pairs);
 for(uint32_t i=0;i<target_pairs;++i)cursor[i]=(uint32_t)path_offsets[i];
 vector<int32_t> pair_index(R,-1);
 for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];
  for(u64 i=col_pair_offsets[ci];i<col_pair_offsets[ci+1];++i)pair_index[endpoint_rows[i]]=i;
  for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){
   int32_t idx=pair_index[r0];if(idx<0)return 12;
   uint32_t pos=cursor[(uint32_t)idx]++;if(pos>=path_offsets[(uint32_t)idx+1])return 13;
   packed[pos]=(u64(rm)<<20)|u64(cm);
  }
  for(u64 i=col_pair_offsets[ci];i<col_pair_offsets[ci+1];++i){
   uint32_t idx=(uint32_t)i;if(cursor[idx]!=path_offsets[idx]+multiplicity[idx])return 14;
   pair_index[endpoint_rows[i]]=-1;
  }
 }
 for(u64 z:packed)if((z>>20)>=R||(z&CMASK)>=C)return 15;

 // Enumerate every candidate endpoint-pair join in this component and take
 // a deterministic reservoir sample for exact inclusion-exclusion/oracle checks.
 constexpr u64 SAMPLE=100000;
 vector<pair<uint32_t,uint32_t>> sample;sample.reserve(SAMPLE);
 mt19937_64 rng(5830313);u64 joins=0;
 for(size_t ci=0;ci<cols.size();++ci){uint32_t c1=cols[ci];
  for(u64 pi=col_pair_offsets[ci];pi<col_pair_offsets[ci+1];++pi){
   uint32_t r1=endpoint_rows[pi];
   for(uint32_t c2:rn[r1]){
    if(c2<=c1||local_col[c2]<0)continue;
    uint32_t cj=(uint32_t)local_col[c2];
    for(uint32_t r2:cn[c1]){
     if(r2==r1)continue;
     auto first=endpoint_rows.begin()+col_pair_offsets[cj];
     auto last=endpoint_rows.begin()+col_pair_offsets[cj+1];
     auto it=lower_bound(first,last,r2);if(it==last||*it!=r2)continue;
     uint32_t qi=(uint32_t)(it-endpoint_rows.begin());
     ++joins;
     if(sample.size()<SAMPLE)sample.emplace_back((uint32_t)pi,qi);
     else {u64 j=rng()%joins;if(j<SAMPLE)sample[(size_t)j]={(uint32_t)pi,qi};}
    }
   }
  }
 }
 if(joins!=151431985||sample.size()!=SAMPLE){cerr<<"join/sample mismatch "<<joins<<" "<<sample.size()<<"\n";return 16;}
 u64 ie_total=0,brute_total=0,path_pair_tests=0,base_total=0,row_total=0,col_total=0,both_total=0;
 u64 max_mult_pair=0;
 for(auto [pi,qi]:sample){
  uint32_t c1=cols[upper_bound(col_pair_offsets.begin(),col_pair_offsets.end(),pi)-col_pair_offsets.begin()-1];
  uint32_t c2=cols[upper_bound(col_pair_offsets.begin(),col_pair_offsets.end(),qi)-col_pair_offsets.begin()-1];
  uint32_t r1=endpoint_rows[pi],r2=endpoint_rows[qi];
  u64 base=0,shared_r=0,shared_c=0,shared_b=0,direct=0;
  for(u64 a=path_offsets[pi];a<path_offsets[pi+1];++a){
   uint32_t x=packed[a]>>20,y=packed[a]&CMASK;
   if(x==r2||y==c2)continue;
   for(u64 b=path_offsets[qi];b<path_offsets[qi+1];++b){
    uint32_t u=packed[b]>>20,v=packed[b]&CMASK;
    if(u==r1||v==c1)continue;
    ++base;++path_pair_tests;
    bool sr=x==u,sc=y==v;
    if(sr)++shared_r;if(sc)++shared_c;if(sr&&sc)++shared_b;
    if(!sr&&!sc)++direct;
   }
  }
  u64 ie=base-shared_r-shared_c+shared_b;
  if(ie!=direct){cerr<<"oracle mismatch for sampled join\n";return 17;}
  ie_total+=ie;brute_total+=direct;base_total+=base;row_total+=shared_r;col_total+=shared_c;both_total+=shared_b;
  max_mult_pair=max<u64>(max_mult_pair,(path_offsets[pi+1]-path_offsets[pi])*(path_offsets[qi+1]-path_offsets[qi]));
 }
 struct rusage usage{};getrusage(RUSAGE_SELF,&usage);
 cout<<"{\"stage\":\"583-CZ.3-N-largest-component-disjoint-join-sample\","
  <<"\"status\":\"passed\",\"largest_component_simple_3paths\":"<<target_paths
  <<",\"largest_component_endpoint_pairs\":"<<target_pairs
  <<",\"largest_component_candidate_joins\":"<<joins
  <<",\"reservoir_sample_size\":"<<sample.size()
  <<",\"sample_seed\":5830313,\"sample_endpoint_filtered_path_pair_products\":"<<base_total
  <<",\"sample_shared_internal_row_pairs\":"<<row_total
  <<",\"sample_shared_internal_column_pairs\":"<<col_total
  <<",\"sample_shared_both_pairs\":"<<both_total
  <<",\"sample_valid_disjoint_path_pairs\":"<<ie_total
  <<",\"sample_direct_oracle_valid_pairs\":"<<brute_total
  <<",\"path_pair_comparisons\":"<<path_pair_tests
  <<",\"maximum_raw_path_pair_product_in_sample\":"<<max_mult_pair
  <<",\"peak_rss_KiB\":"<<usage.ru_maxrss
  <<",\"method\":\"Exact endpoint filtering plus row/column/both inclusion-exclusion, checked against direct nested path-pair oracle on a deterministic reservoir sample of candidate joins.\","
  <<"\"scope\":\"One largest component, 100000 sampled candidate joins; no global disjoint-pair total and no C8 count.\"}\n";
}
