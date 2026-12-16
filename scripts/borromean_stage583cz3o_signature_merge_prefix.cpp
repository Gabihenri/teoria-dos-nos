#include <bits/stdc++.h>
#include <sys/resource.h>
using namespace std; using u64=uint64_t;
static constexpr uint32_t R=1629156,C=791676,N=R+C,CMASK=(1u<<20)-1;
static constexpr u64 E=2984225, EXPECT_PATHS=26626772, EXPECT_PAIRS=6689209, EXPECT_JOINS=151431985;
struct DSU{vector<uint32_t>p,s;DSU():p(N),s(N,1){iota(p.begin(),p.end(),0);}uint32_t f(uint32_t x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}void j(uint32_t a,uint32_t b){a=f(a);b=f(b);if(a==b)return;if(s[a]<s[b])swap(a,b);p[b]=a;s[a]+=s[b];}};
static inline uint32_t rowof(u64 z){return uint32_t(z>>20);} static inline uint32_t colof(u64 z){return uint32_t(z&CMASK);}
static u64 filtered_count(const vector<u64>&a,u64 lo,u64 hi,uint32_t badrow,uint32_t badcol){
 u64 n=0;for(u64 i=lo;i<hi;++i)if(rowof(a[i])!=badrow&&colof(a[i])!=badcol)++n;return n;
}
static u64 shared_rows(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,
 const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc){
 u64 out=0,i=al,j=bl;
 while(i<ah&&j<bh){
  uint32_t x=rowof(a[i]),y=rowof(b[j]);
  if(x==ar||colof(a[i])==ac){++i;continue;}
  if(y==br||colof(b[j])==bc){++j;continue;}
  if(x<y){++i;continue;}if(y<x){++j;continue;}
  u64 ca=0,cb=0;while(i<ah&&rowof(a[i])==x){if(rowof(a[i])!=ar&&colof(a[i])!=ac)++ca;++i;}
  while(j<bh&&rowof(b[j])==y){if(rowof(b[j])!=br&&colof(b[j])!=bc)++cb;++j;}
  out+=ca*cb;
 }return out;
}
static u64 shared_cols(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,
 const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc){
 u64 out=0,i=al,j=bl;
 while(i<ah&&j<bh){
  uint32_t x=colof(a[i]),y=colof(b[j]);
  if(rowof(a[i])==ar||x==ac){++i;continue;}
  if(rowof(b[j])==br||y==bc){++j;continue;}
  if(x<y){++i;continue;}if(y<x){++j;continue;}
  u64 ca=0,cb=0;while(i<ah&&colof(a[i])==x){if(rowof(a[i])!=ar&&colof(a[i])!=ac)++ca;++i;}
  while(j<bh&&colof(b[j])==y){if(rowof(b[j])!=br&&colof(b[j])!=bc)++cb;++j;}
  out+=ca*cb;
 }return out;
}
static u64 shared_both(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,
 const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc){
 u64 out=0,i=al,j=bl;
 while(i<ah&&j<bh){
  u64 x=a[i],y=b[j];
  if(rowof(x)==ar||colof(x)==ac){++i;continue;}
  if(rowof(y)==br||colof(y)==bc){++j;continue;}
  if(x<y){++i;continue;}if(y<x){++j;continue;}
  uint64_t ca=0,cb=0;while(i<ah&&a[i]==x){if(rowof(a[i])!=ar&&colof(a[i])!=ac)++ca;++i;}
  while(j<bh&&b[j]==y){if(rowof(b[j])!=br&&colof(b[j])!=bc)++cb;++j;}
  out+=ca*cb;
 }return out;
}
static u64 direct_oracle(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,
 const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc){
 u64 n=0;for(u64 i=al;i<ah;++i){uint32_t x=rowof(a[i]),y=colof(a[i]);if(x==ar||y==ac)continue;
  for(u64 j=bl;j<bh;++j){uint32_t u=rowof(b[j]),v=colof(b[j]);if(u==br||v==bc)continue;if(x!=u&&y!=v)++n;}}
 return n;
}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 vector<vector<uint32_t>>rn(R),cn(C);DSU d;ifstream in(argv[1]);if(!in)return 3;
 string line;uint32_t row=0;u64 edges=0;
 while(getline(in,line)){auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;
   u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C)return 5;
   while(p<line.size()&&line[p]!=',')++p;++p;while(p<line.size()&&isdigit((unsigned char)line[p]))++p;while(p<line.size()&&line[p]!=']')++p;++p;
   rn[row].push_back((uint32_t)c);cn[c].push_back(row);d.j(row,R+(uint32_t)c);++edges;
  }else ++p;}++row;
 }
 if(row!=R||edges!=E)return 6;
 vector<vector<uint32_t>>comp_cols(N);for(uint32_t c=0;c<C;++c)if(!cn[c].empty())comp_cols[d.f(R+c)].push_back(c);
 vector<uint16_t>cnt(R,0);vector<uint32_t>touched;touched.reserve(200000);
 uint32_t target=UINT32_MAX;u64 maxp=0,maxq=0;
 for(uint32_t root=0;root<N;++root){u64 pth=0,pairs=0;for(uint32_t c0:comp_cols[root]){touched.clear();
  for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){if(!cnt[r0])touched.push_back(r0);++cnt[r0];}
  for(uint32_t r0:touched){pth+=cnt[r0];++pairs;cnt[r0]=0;}}
  if(pth>maxp){maxp=pth;maxq=pairs;target=root;}}
 if(maxp!=EXPECT_PATHS||maxq!=EXPECT_PAIRS)return 7;
 const auto&cols=comp_cols[target];vector<int32_t>local(C,-1);for(uint32_t i=0;i<cols.size();++i)local[cols[i]]=i;
 vector<u64>co(cols.size()+1);vector<uint32_t>er;vector<uint16_t>mult;
 for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];touched.clear();
  for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){if(!cnt[r0])touched.push_back(r0);++cnt[r0];}
  sort(touched.begin(),touched.end());for(uint32_t r0:touched){er.push_back(r0);mult.push_back(cnt[r0]);cnt[r0]=0;}co[ci+1]=er.size();}
 if(er.size()!=EXPECT_PAIRS)return 8;
 vector<u64>po(er.size()+1);for(size_t i=0;i<er.size();++i)po[i+1]=po[i]+mult[i];if(po.back()!=EXPECT_PATHS)return 9;
 vector<u64>packed(EXPECT_PATHS);vector<uint32_t>cur(er.size());for(size_t i=0;i<er.size();++i)cur[i]=po[i];
 vector<int32_t>index(R,-1);
 for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];for(u64 i=co[ci];i<co[ci+1];++i)index[er[i]]=i;
  for(uint32_t rm:cn[c0])for(uint32_t cm:rn[rm])if(cm!=c0)for(uint32_t r0:cn[cm])if(r0!=rm){int32_t z=index[r0];if(z<0)return 10;packed[cur[z]++]=(u64(rm)<<20)|cm;}
  for(u64 i=co[ci];i<co[ci+1];++i){if(cur[i]!=po[i+1])return 11;index[er[i]]=-1;}}
 vector<u64>row_sorted=packed,col_sorted=packed;
 auto rowcmp=[](u64 a,u64 b){if(rowof(a)!=rowof(b))return rowof(a)<rowof(b);return colof(a)<colof(b);};
 auto colcmp=[](u64 a,u64 b){if(colof(a)!=colof(b))return colof(a)<colof(b);return rowof(a)<rowof(b);};
 for(size_t k=0;k<er.size();++k){sort(row_sorted.begin()+po[k],row_sorted.begin()+po[k+1],rowcmp);sort(col_sorted.begin()+po[k],col_sorted.begin()+po[k+1],colcmp);}
 constexpr u64 LIMIT=EXPECT_JOINS,ORACLE=10000;u64 joins=0,validsum=0,basesum=0,rowsum=0,colsum=0,bothsum=0,oraclechecks=0;
 auto start=chrono::steady_clock::now();
 for(size_t ci=0;ci<cols.size()&&joins<LIMIT;++ci){uint32_t c1=cols[ci];
  for(u64 pi=co[ci];pi<co[ci+1]&&joins<LIMIT;++pi){uint32_t r1=er[pi];
   for(uint32_t c2:rn[r1]){if(c2<=c1||local[c2]<0)continue;uint32_t cj=local[c2];
    for(uint32_t r2:cn[c1]){if(joins>=LIMIT)break;if(r2==r1)continue;auto it=lower_bound(er.begin()+co[cj],er.begin()+co[cj+1],r2);if(it==er.begin()+co[cj+1]||*it!=r2)continue;
     u64 qi=it-er.begin();++joins;
     u64 al=po[pi],ah=po[pi+1],bl=po[qi],bh=po[qi+1];
     u64 na=filtered_count(row_sorted,al,ah,r2,c2),nb=filtered_count(row_sorted,bl,bh,r1,c1);
     u64 base=na*nb;
     u64 sr=shared_rows(row_sorted,al,ah,r2,c2,row_sorted,bl,bh,r1,c1);
     u64 sc=shared_cols(col_sorted,al,ah,r2,c2,col_sorted,bl,bh,r1,c1);
     u64 sb=shared_both(row_sorted,al,ah,r2,c2,row_sorted,bl,bh,r1,c1);
     if(sr+sc<sb||base<sr+sc-sb)return 12;
     u64 valid=base-sr-sc+sb;
     if(joins<=ORACLE){u64 direct=direct_oracle(packed,al,ah,r2,c2,packed,bl,bh,r1,c1);if(direct!=valid){cerr<<"oracle mismatch at "<<joins<<"\n";return 13;}++oraclechecks;}
     validsum+=valid;basesum+=base;rowsum+=sr;colsum+=sc;bothsum+=sb;
    }
   }
  }
 }
 auto ms=chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now()-start).count();
 struct rusage ru{};getrusage(RUSAGE_SELF,&ru);
 if(joins!=LIMIT){cerr<<"processed joins="<<joins<<" expected="<<LIMIT<<"\\n";return 14;}\n if(validsum%4){cerr<<"decomposition total not divisible by four: "<<validsum<<"\\n";return 15;}
 cout<<"{\"stage\":\"583-CZ.3-O-full-signature-merge-largest-component-benchmark\",\"status\":\"passed\",\"component_paths\":"<<maxp
 <<",\"component_endpoint_pairs\":"<<maxq<<",\"component_candidate_joins_total\":"<<EXPECT_JOINS
 <<",\"processed_join_prefix\":"<<joins<<",\"direct_oracle_checks\":"<<oraclechecks
 <<",\"valid_disjoint_path_pair_decompositions_component\":"<<validsum\n <<",\"simple_8_cycles_component\":"<<(validsum/4)<<",\"filtered_products_component\":"<<basesum
 <<",\"shared_rows_component\":"<<rowsum<<",\"shared_columns_component\":"<<colsum<<",\"shared_both_component\":"<<bothsum
 <<",\"elapsed_ms_prefix\":"<<ms<<",\"peak_rss_KiB\":"<<ru.ru_maxrss
 <<",\"method\":\"Two sorted signature indexes per endpoint pair; merge row, column and exact-pair intersections after opposite-endpoint filtering.\","
 <<"\"scope\":\"Deterministic first one million joins of the largest component; exact per-join inclusion-exclusion and direct oracle for first ten thousand only; no full component or global C8 count.\"}\n";
}
