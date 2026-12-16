#include <bits/stdc++.h>
#include <sys/resource.h>
using namespace std;using u64=uint64_t;
static constexpr uint32_t R=1629156,C=791676,N=R+C,CMASK=(1u<<20)-1;
static constexpr u64 E=2984225,EXP_PATHS=188735227,EXP_PAIRS=41436748,EXP_JOINS=747421394;
struct DSU{vector<uint32_t>p,s;DSU():p(N),s(N,1){iota(p.begin(),p.end(),0);}uint32_t f(uint32_t x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}void j(uint32_t a,uint32_t b){a=f(a);b=f(b);if(a==b)return;if(s[a]<s[b])swap(a,b);p[b]=a;s[a]+=s[b];}};
static inline uint32_t rr(u64 z){return uint32_t(z>>20);}static inline uint32_t cc(u64 z){return uint32_t(z&CMASK);}
static u64 filtered(const vector<u64>&a,u64 l,u64 h,uint32_t br,uint32_t bc){u64 n=0;for(u64 i=l;i<h;++i)if(rr(a[i])!=br&&cc(a[i])!=bc)++n;return n;}
static u64 share_rows(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc){
 u64 out=0,i=al,j=bl;while(i<ah&&j<bh){uint32_t x=rr(a[i]),y=rr(b[j]);if(x==ar||cc(a[i])==ac){++i;continue;}if(y==br||cc(b[j])==bc){++j;continue;}if(x<y){++i;continue;}if(y<x){++j;continue;}u64 ca=0,cb=0;while(i<ah&&rr(a[i])==x){if(rr(a[i])!=ar&&cc(a[i])!=ac)++ca;++i;}while(j<bh&&rr(b[j])==y){if(rr(b[j])!=br&&cc(b[j])!=bc)++cb;++j;}out+=ca*cb;}return out;}
static u64 share_cols(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc){
 u64 out=0,i=al,j=bl;while(i<ah&&j<bh){uint32_t x=cc(a[i]),y=cc(b[j]);if(rr(a[i])==ar||x==ac){++i;continue;}if(rr(b[j])==br||y==bc){++j;continue;}if(x<y){++i;continue;}if(y<x){++j;continue;}u64 ca=0,cb=0;while(i<ah&&cc(a[i])==x){if(rr(a[i])!=ar&&cc(a[i])!=ac)++ca;++i;}while(j<bh&&cc(b[j])==y){if(rr(b[j])!=br&&cc(b[j])!=bc)++cb;++j;}out+=ca*cb;}return out;}
static u64 share_both(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc){
 u64 out=0,i=al,j=bl;while(i<ah&&j<bh){u64 x=a[i],y=b[j];if(rr(x)==ar||cc(x)==ac){++i;continue;}if(rr(y)==br||cc(y)==bc){++j;continue;}if(x<y){++i;continue;}if(y<x){++j;continue;}u64 ca=0,cb=0;while(i<ah&&a[i]==x){if(rr(a[i])!=ar&&cc(a[i])!=ac)++ca;++i;}while(j<bh&&b[j]==y){if(rr(b[j])!=br&&cc(b[j])!=bc)++cb;++j;}out+=ca*cb;}return out;}
static u64 oracle(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc){
 u64 n=0;for(u64 i=al;i<ah;++i){uint32_t x=rr(a[i]),y=cc(a[i]);if(x==ar||y==ac)continue;for(u64 j=bl;j<bh;++j){uint32_t u=rr(b[j]),v=cc(b[j]);if(u==br||v==bc)continue;if(x!=u&&y!=v)++n;}}return n;}
struct Top{u64 value=0,paths=0,pairs=0,cycles=0;uint32_t root=0;};
static void keep(vector<Top>&v,Top t,bool byjoins){v.push_back(t);sort(v.begin(),v.end(),[&](const Top&a,const Top&b){return byjoins?a.value>b.value:a.paths>b.paths;});if(v.size()>4)v.pop_back();}
int main(int argc,char**argv){
 if(argc!=2)return 2;vector<vector<uint32_t>>rn(R),cn(C);DSU d;ifstream in(argv[1]);if(!in)return 3;
 string line;uint32_t row=0;u64 edges=0;while(getline(in,line)){auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C)return 5;while(p<line.size()&&line[p]!=',')++p;++p;while(p<line.size()&&isdigit((unsigned char)line[p]))++p;while(p<line.size()&&line[p]!=']')++p;++p;rn[row].push_back(c);cn[c].push_back(row);d.j(row,R+c);++edges;}else ++p;}++row;}
 if(row!=R||edges!=E)return 6;
 vector<vector<uint32_t>>comp_cols(N);for(uint32_t c=0;c<C;++c)if(!cn[c].empty())comp_cols[d.f(R+c)].push_back(c);
 vector<uint16_t>cnt(R,0);vector<uint32_t>touched;touched.reserve(200000);vector<int32_t>pair_index(R,-1),local(C,-1);
 u64 sum_paths=0,sum_pairs=0,sum_joins=0,sum_decomp=0,comp_n=0,oracle_n=0,oracle_compared=0,base_sum=0,sr_sum=0,sc_sum=0,sb_sum=0;
 u64 max_paths=0,max_pairs=0,max_joins=0;vector<Top>top_join,top_paths;
 auto t0=chrono::steady_clock::now();
 for(uint32_t root=0;root<N;++root){const auto&cols=comp_cols[root];if(cols.empty())continue;
  u64 cp=0,cq=0;uint32_t cmult=0;
  for(uint32_t c0:cols){touched.clear();for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){if(!cnt[r0])touched.push_back(r0);if(cnt[r0]==UINT16_MAX)return 7;++cnt[r0];}
   for(uint32_t r0:touched){cp+=cnt[r0];++cq;cmult=max<uint32_t>(cmult,cnt[r0]);cnt[r0]=0;}}
  if(cp==0){if(cq!=0)return 8;continue;}if(cp==0||cq==0)return 9;
  vector<u64>co(cols.size()+1);vector<uint32_t>er;vector<uint16_t>mult;er.reserve(cq);mult.reserve(cq);
  for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];touched.clear();for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){if(!cnt[r0])touched.push_back(r0);++cnt[r0];}
   sort(touched.begin(),touched.end());for(uint32_t r0:touched){er.push_back(r0);mult.push_back(cnt[r0]);cnt[r0]=0;}co[ci+1]=er.size();}
  if(er.size()!=cq)return 10;
  vector<u64>po(er.size()+1);for(size_t i=0;i<er.size();++i)po[i+1]=po[i]+mult[i];if(po.back()!=cp)return 11;
  vector<u64>packed(cp);vector<uint32_t>cur(er.size());for(size_t i=0;i<er.size();++i)cur[i]=po[i];
  for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];for(u64 i=co[ci];i<co[ci+1];++i)pair_index[er[i]]=i;
   for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){int32_t z=pair_index[r0];if(z<0)return 12;packed[cur[z]++]=(u64(rm)<<20)|cm;}
   for(u64 i=co[ci];i<co[ci+1];++i){if(cur[i]!=po[i+1])return 13;pair_index[er[i]]=-1;}}
  vector<u64>rs=packed,cs=packed;auto rowcmp=[](u64 a,u64 b){return rr(a)!=rr(b)?rr(a)<rr(b):cc(a)<cc(b);};auto colcmp=[](u64 a,u64 b){return cc(a)!=cc(b)?cc(a)<cc(b):rr(a)<rr(b);};
  for(size_t i=0;i<er.size();++i){sort(rs.begin()+po[i],rs.begin()+po[i+1],rowcmp);sort(cs.begin()+po[i],cs.begin()+po[i+1],colcmp);}
  for(uint32_t i=0;i<cols.size();++i)local[cols[i]]=i;
  u64 joins=0,decomp=0,comp_base_sum=0,comp_sr_sum=0,comp_sc_sum=0,comp_sb_sum=0;
  for(size_t ci=0;ci<cols.size();++ci){uint32_t c1=cols[ci];for(u64 pi=co[ci];pi<co[ci+1];++pi){uint32_t r1=er[pi];for(uint32_t c2:rn[r1]){if(c2<=c1||local[c2]<0)continue;uint32_t cj=local[c2];for(uint32_t r2:cn[c1]){if(r2==r1)continue;auto it=lower_bound(er.begin()+co[cj],er.begin()+co[cj+1],r2);if(it==er.begin()+co[cj+1]||*it!=r2)continue;u64 qi=it-er.begin();++joins;
    u64 al=po[pi],ah=po[pi+1],bl=po[qi],bh=po[qi+1];u64 na=filtered(rs,al,ah,r2,c2),nb=filtered(rs,bl,bh,r1,c1),base=na*nb;
    u64 sr=share_rows(rs,al,ah,r2,c2,rs,bl,bh,r1,c1),sc=share_cols(cs,al,ah,r2,c2,cs,bl,bh,r1,c1),sb=share_both(rs,al,ah,r2,c2,rs,bl,bh,r1,c1);
    if(sr+sc<sb||base<sr+sc-sb)return 14;u64 valid=base-sr-sc+sb;
    if(oracle_n<10000){u64 direct=oracle(packed,al,ah,r2,c2,packed,bl,bh,r1,c1);if(direct!=valid)return 15;++oracle_n;++oracle_compared;}
    decomp+=valid;comp_base_sum+=base;comp_sr_sum+=sr;comp_sc_sum+=sc;comp_sb_sum+=sb;
  }}}}
  for(uint32_t c:cols)local[c]=-1;
  if(decomp%4)return 16;
  ++comp_n;sum_paths+=cp;sum_pairs+=cq;sum_joins+=joins;sum_decomp+=decomp;
  max_paths=max(max_paths,cp);max_pairs=max(max_pairs,cq);max_joins=max(max_joins,joins);base_sum+=comp_base_sum;sr_sum+=comp_sr_sum;sc_sum+=comp_sc_sum;sb_sum+=comp_sb_sum;
  keep(top_join,{joins,cp,cq,decomp/4,root},true);keep(top_paths,{cp,cp,cq,decomp/4,root},false);
 }
 if(sum_paths!=EXP_PATHS||sum_pairs!=EXP_PAIRS||sum_joins!=EXP_JOINS||comp_n!=35294||sum_decomp%4)return 17;
 struct rusage ru{};getrusage(RUSAGE_SELF,&ru);auto ms=chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now()-t0).count();
 cout<<"{\"stage\":\"583-CZ.3-P-global-componentwise-C8-census\",\"status\":\"passed\",\"components_with_paths\":"<<comp_n
 <<",\"simple_length3_paths_all_components\":"<<sum_paths<<",\"distinct_endpoint_pairs_all_components\":"<<sum_pairs
 <<",\"candidate_endpoint_pair_joins_all_components\":"<<sum_joins<<",\"direct_oracle_checks\":"<<oracle_compared
 <<",\"valid_disjoint_path_pair_decompositions_all_components\":"<<sum_decomp<<",\"simple_8_cycles_all_components\":"<<(sum_decomp/4)
 <<",\"maximum_component_paths\":"<<max_paths<<",\"maximum_component_endpoint_pairs\":"<<max_pairs<<",\"maximum_component_candidate_joins\":"<<max_joins
 <<",\"top_four_components_by_candidate_joins\":[";
 for(size_t i=0;i<top_join.size();++i){if(i)cout<<",";cout<<"{\"candidate_joins\":"<<top_join[i].value<<",\"paths\":"<<top_join[i].paths<<",\"endpoint_pairs\":"<<top_join[i].pairs<<",\"C8\":"<<top_join[i].cycles<<"}";}
 cout<<"],\"top_four_components_by_paths\":[";
 for(size_t i=0;i<top_paths.size();++i){if(i)cout<<",";cout<<"{\"paths\":"<<top_paths[i].paths<<",\"candidate_joins\":"<<top_paths[i].value<<",\"endpoint_pairs\":"<<top_paths[i].pairs<<",\"C8\":"<<top_paths[i].cycles<<"}";}
 cout<<"],\"filtered_products_all_components\":"<<base_sum<<",\"shared_rows_all_components\":"<<sr_sum<<",\"shared_columns_all_components\":"<<sc_sum<<",\"shared_both_all_components\":"<<sb_sum
 <<",\"elapsed_ms\":"<<ms<<",\"peak_rss_KiB\":"<<ru.ru_maxrss
 <<",\"method\":\"Component-local CSR path signatures; two sorted indexes per endpoint pair; exact endpoint filtering and row/column/exact-pair inclusion-exclusion over every candidate join. First 10000 joins checked by direct oracle.\","
 <<"\"scope\":\"Exact C8 census over all nonisolated components of the supplied incidence graph; not a topological invariant claim for the Borromean link.\"}\n";
}
