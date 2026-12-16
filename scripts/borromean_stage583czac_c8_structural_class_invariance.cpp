#include <bits/stdc++.h>
#include <sys/resource.h>
using namespace std; using u64=uint64_t;
static string u128str(__uint128_t x){if(!x)return "0";string s;while(x){s.push_back(char('0'+x%10));x/=10;}reverse(s.begin(),s.end());return s;}
static constexpr uint32_t R=1629156,C=791676,N=R+C,CMASK=(1u<<20)-1;
static constexpr u64 E=2984225,EXP_PATHS=188735227,EXP_PAIRS=41436748,EXP_JOINS=747421394;
static constexpr uint8_t INV5[5]={0,1,3,2,4};
struct DSU{vector<uint32_t>p,s;DSU():p(N),s(N,1){iota(p.begin(),p.end(),0);}uint32_t f(uint32_t x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}void j(uint32_t a,uint32_t b){a=f(a);b=f(b);if(a==b)return;if(s[a]<s[b])swap(a,b);p[b]=a;s[a]+=s[b];}};
static inline uint32_t rr(u64 z){return uint32_t(z>>23);}
static inline uint32_t cc(u64 z){return uint32_t((z>>3)&CMASK);}
static inline uint32_t ss(u64 z){return uint32_t(z&7);}
static inline void add_conv(u64 out[5],const u64 a[5],const u64 b[5],int sign){
 for(int x=1;x<=4;++x)if(a[x])for(int y=1;y<=4;++y)if(b[y])out[(x*y)%5]+=u64(sign)*a[x]*b[y];
}
static void row_hist(const vector<u64>&a,u64 l,u64 h,uint32_t target,u64 out[5]){
 auto it=lower_bound(a.begin()+l,a.begin()+h,target,[](u64 z,uint32_t x){return rr(z)<x;});
 for(;it!=a.begin()+h&&rr(*it)==target;++it)++out[ss(*it)];
}
static void col_hist(const vector<u64>&a,u64 l,u64 h,uint32_t target,u64 out[5]){
 auto it=lower_bound(a.begin()+l,a.begin()+h,target,[](u64 z,uint32_t x){return cc(z)<x;});
 for(;it!=a.begin()+h&&cc(*it)==target;++it)++out[ss(*it)];
}
static void exact_hist(const vector<u64>&a,u64 l,u64 h,uint32_t r,uint32_t c,u64 out[5]){
 auto it=lower_bound(a.begin()+l,a.begin()+h,pair<uint32_t,uint32_t>{r,c},[](u64 z,const pair<uint32_t,uint32_t>&x){return rr(z)!=x.first?rr(z)<x.first:cc(z)<x.second;});
 if(it!=a.begin()+h&&rr(*it)==r&&cc(*it)==c)++out[ss(*it)];
}
static bool next_row(const vector<u64>&a,u64& i,u64 h,uint32_t ar,uint32_t ac,uint32_t& key,u64 hist[5]){
 fill(hist,hist+5,0);while(i<h&&(rr(a[i])==ar||cc(a[i])==ac))++i;if(i==h)return false;
 key=rr(a[i]);while(i<h&&rr(a[i])==key){if(rr(a[i])!=ar&&cc(a[i])!=ac)++hist[ss(a[i])];++i;}return true;
}
static bool next_col(const vector<u64>&a,u64& i,u64 h,uint32_t ar,uint32_t ac,uint32_t& key,u64 hist[5]){
 fill(hist,hist+5,0);while(i<h&&(rr(a[i])==ar||cc(a[i])==ac))++i;if(i==h)return false;
 key=cc(a[i]);while(i<h&&cc(a[i])==key){if(rr(a[i])!=ar&&cc(a[i])!=ac)++hist[ss(a[i])];++i;}return true;
}
static void shared_rows(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc,u64 out[5]){
 u64 i=al,j=bl,ha[5],hb[5];uint32_t ka=0,kb=0;bool xa=next_row(a,i,ah,ar,ac,ka,ha),xb=next_row(b,j,bh,br,bc,kb,hb);
 while(xa&&xb){if(ka<kb)xa=next_row(a,i,ah,ar,ac,ka,ha);else if(kb<ka)xb=next_row(b,j,bh,br,bc,kb,hb);else{add_conv(out,ha,hb,-1);xa=next_row(a,i,ah,ar,ac,ka,ha);xb=next_row(b,j,bh,br,bc,kb,hb);}}
}
static void shared_cols(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc,u64 out[5]){
 u64 i=al,j=bl,ha[5],hb[5];uint32_t ka=0,kb=0;bool xa=next_col(a,i,ah,ar,ac,ka,ha),xb=next_col(b,j,bh,br,bc,kb,hb);
 while(xa&&xb){if(ka<kb)xa=next_col(a,i,ah,ar,ac,ka,ha);else if(kb<ka)xb=next_col(b,j,bh,br,bc,kb,hb);else{add_conv(out,ha,hb,-1);xa=next_col(a,i,ah,ar,ac,ka,ha);xb=next_col(b,j,bh,br,bc,kb,hb);}}
}
static void shared_exact(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc,u64 out[5]){
 u64 i=al,j=bl;while(i<ah&&j<bh){u64 x=a[i],y=b[j];if(rr(x)==ar||cc(x)==ac){++i;continue;}if(rr(y)==br||cc(y)==bc){++j;continue;}
  if(rr(x)<rr(y)||(rr(x)==rr(y)&&cc(x)<cc(y)))++i;else if(rr(y)<rr(x)||(rr(y)==rr(x)&&cc(y)<cc(x)))++j;else{++out[(ss(x)*ss(y))%5];++i;++j;}}
}
static void direct_hist(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc,u64 out[5]){
 for(u64 i=al;i<ah;++i){if(rr(a[i])==ar||cc(a[i])==ac)continue;for(u64 j=bl;j<bh;++j){if(rr(b[j])==br||cc(b[j])==bc)continue;if(rr(a[i])!=rr(b[j])&&cc(a[i])!=cc(b[j]))++out[(ss(a[i])*ss(b[j]))%5];}}
}
struct Top{u64 value=0,paths=0,pairs=0;uint32_t root=0;};
static void keep(vector<Top>&v,Top t){v.push_back(t);sort(v.begin(),v.end(),[](const Top&a,const Top&b){return a.value>b.value;});if(v.size()>4)v.pop_back();}
struct HolTop{u64 c8=0,c14=0,c23=0,paths=0,pairs=0,joins=0;uint32_t root=0;};
int main(int argc,char**argv){
 if(argc!=2)return 2;vector<vector<pair<uint32_t,uint8_t>>>rn(R),cn(C);DSU d;ifstream in(argv[1]);if(!in)return 3;
 string line;uint32_t row=0;u64 edges=0;
 while(getline(in,line)){auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C)return 5;while(p<line.size()&&line[p]!=',')++p;++p;u64 v=0;while(p<line.size()&&isdigit((unsigned char)line[p]))v=v*10+(line[p++]-'0');if(v<1||v>4)return 6;while(p<line.size()&&line[p]!=']')++p;++p;rn[row].push_back({(uint32_t)c,(uint8_t)v});cn[c].push_back({row,(uint8_t)v});d.j(row,R+c);++edges;}else ++p;}++row;}
 if(row!=R||edges!=E){cerr<<"input mismatch "<<row<<" "<<edges<<"\n";return 7;}
 vector<vector<uint32_t>>comp_cols(N);for(uint32_t c=0;c<C;++c)if(!cn[c].empty())comp_cols[d.f(R+c)].push_back(c);
 vector<uint16_t>cnt(R,0);vector<uint32_t>touched;touched.reserve(200000);vector<int32_t>pair_index(R,-1),local(C,-1);
 u64 sum_paths=0,sum_pairs=0,sum_joins=0,sum_decomp=0,comp_n=0,oracle_n=0;
 map<vector<pair<uint32_t,uint32_t>>,map<pair<u64,u64>,u64>> structural_class_pairs;
 u64 class14=0,class23=0,base_sum=0,row_sum=0,col_sum=0,both_sum=0,max_paths=0,max_pairs=0,max_joins=0;
 vector<Top>top_join;vector<HolTop>top_hol;auto t0=chrono::steady_clock::now();
 for(uint32_t root=0;root<N;++root){const auto&cols=comp_cols[root];if(cols.empty())continue;u64 cp=0,cq=0;
  for(uint32_t c0:cols){touched.clear();for(auto [rm,a]:cn[c0])for(auto [cm,b]:rn[rm])if(cm!=c0)for(auto [r0,z]:cn[cm])if(r0!=rm){if(!cnt[r0])touched.push_back(r0);if(cnt[r0]==UINT16_MAX)return 8;++cnt[r0];}for(uint32_t r0:touched){cp+=cnt[r0];++cq;cnt[r0]=0;}}
  if(cp==0){if(cq)return 9;continue;}if(!cq)return 10;
  vector<u64>co(cols.size()+1);vector<uint32_t>er;vector<uint16_t>mult;er.reserve(cq);mult.reserve(cq);
  for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];touched.clear();for(auto [rm,a]:cn[c0])for(auto [cm,b]:rn[rm])if(cm!=c0)for(auto [r0,z]:cn[cm])if(r0!=rm){if(!cnt[r0])touched.push_back(r0);++cnt[r0];}sort(touched.begin(),touched.end());for(uint32_t r0:touched){er.push_back(r0);mult.push_back(cnt[r0]);cnt[r0]=0;}co[ci+1]=er.size();}
  vector<u64>po(er.size()+1);for(size_t i=0;i<er.size();++i)po[i+1]=po[i]+mult[i];if(po.back()!=cp||er.size()!=cq)return 11;
  vector<u64>packed(cp);vector<array<uint16_t,5>>ph(cq);vector<uint32_t>cur(cq);for(size_t i=0;i<cq;++i)cur[i]=po[i];
  for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];for(u64 i=co[ci];i<co[ci+1];++i)pair_index[er[i]]=i;
   for(auto [rm,a]:cn[c0])for(auto [cm,b]:rn[rm])if(cm!=c0)for(auto [r0,z]:cn[cm])if(r0!=rm){int32_t ix=pair_index[r0];if(ix<0)return 12;uint8_t sig=(uint8_t)((a*z*INV5[b])%5);u64 code=(u64(rm)<<23)|(u64(cm)<<3)|sig;packed[cur[ix]++]=code;++ph[ix][sig];}
   for(u64 i=co[ci];i<co[ci+1];++i){if(cur[i]!=po[i+1])return 13;pair_index[er[i]]=-1;}}
  vector<u64>rs=packed,cs=packed;auto rowcmp=[](u64 a,u64 b){return rr(a)!=rr(b)?rr(a)<rr(b):cc(a)<cc(b);};auto colcmp=[](u64 a,u64 b){return cc(a)!=cc(b)?cc(a)<cc(b):rr(a)<rr(b);};
  for(size_t i=0;i<cq;++i){sort(rs.begin()+po[i],rs.begin()+po[i+1],rowcmp);sort(cs.begin()+po[i],cs.begin()+po[i+1],colcmp);}
  for(uint32_t i=0;i<cols.size();++i)local[cols[i]]=i;
  u64 joins=0,decomp=0,cb=0,cr=0,ccol=0,cboth=0,cl14=0,cl23=0;
  for(size_t ci=0;ci<cols.size();++ci){uint32_t c1=cols[ci];for(u64 pi=co[ci];pi<co[ci+1];++pi){uint32_t r1=er[pi];for(auto [c2,edge12]:rn[r1]){if(c2<=c1||local[c2]<0)continue;uint32_t cj=local[c2];for(auto [r2,edge21]:cn[c1]){if(r2==r1)continue;auto it=lower_bound(er.begin()+co[cj],er.begin()+co[cj+1],r2);if(it==er.begin()+co[cj+1]||*it!=r2)continue;u64 qi=it-er.begin();++joins;
    u64 ha[5]={},hb[5]={},hr[5]={},hc[5]={},he[5]={};
    for(int k=1;k<=4;++k){ha[k]=ph[pi][k];hb[k]=ph[qi][k];}
    row_hist(rs,po[pi],po[pi+1],r2,hr);col_hist(cs,po[pi],po[pi+1],c2,hc);exact_hist(rs,po[pi],po[pi+1],r2,c2,he);
    for(int k=1;k<=4;++k)ha[k]=ha[k]-hr[k]-hc[k]+he[k];
    fill(hr,hr+5,0);fill(hc,hc+5,0);fill(he,he+5,0);
    row_hist(rs,po[qi],po[qi+1],r1,hr);col_hist(cs,po[qi],po[qi+1],c1,hc);exact_hist(rs,po[qi],po[qi+1],r1,c1,he);
    for(int k=1;k<=4;++k)hb[k]=hb[k]-hr[k]-hc[k]+he[k];
    u64 bins[5]={};add_conv(bins,ha,hb,1);
    shared_rows(rs,po[pi],po[pi+1],r2,c2,rs,po[qi],po[qi+1],r1,c1,bins);
    shared_cols(cs,po[pi],po[pi+1],r2,c2,cs,po[qi],po[qi+1],r1,c1,bins);
    shared_exact(rs,po[pi],po[pi+1],r2,c2,rs,po[qi],po[qi+1],r1,c1,bins);
    u64 direct[5]={};if(oracle_n<10000){direct_hist(packed,po[pi],po[pi+1],r2,c2,packed,po[qi],po[qi+1],r1,c1,direct);for(int k=1;k<=4;++k)if(direct[k]!=bins[k]){cerr<<"oracle mismatch join="<<joins<<" bin="<<k<<" got="<<bins[k]<<" direct="<<direct[k]<<"\n";return 14;}++oracle_n;}
    for(int k=1;k<=4;++k)if(bins[k]){if(bins[k]>u64(1)<<60)return 15;u64 hol=(u64(k)*INV5[(edge12*edge21)%5])%5;if(hol==1||hol==4)cl14+=bins[k];else cl23+=bins[k];decomp+=bins[k];}
    cb+=accumulate(ha+1,ha+5,u64(0))*accumulate(hb+1,hb+5,u64(0));
  }}}}
  for(uint32_t c:cols)local[c]=-1;
  if(decomp%4||cl14%4||cl23%4)return 16;
  {map<uint32_t,uint32_t> degree_hist;for(uint32_t c:cols)++degree_hist[(uint32_t)cn[c].size()];vector<pair<uint32_t,uint32_t>> key(degree_hist.begin(),degree_hist.end());structural_class_pairs[key][{cl14/4,cl23/4}]++;}
  ++comp_n;sum_paths+=cp;sum_pairs+=cq;sum_joins+=joins;sum_decomp+=decomp;class14+=cl14/4;class23+=cl23/4;
  max_paths=max(max_paths,cp);max_pairs=max(max_pairs,cq);max_joins=max(max_joins,joins);keep(top_join,{joins,cp,cq,root});top_hol.push_back({(cl14+cl23)/4,cl14/4,cl23/4,cp,cq,joins,root});
 }
 if(sum_paths!=EXP_PATHS||sum_pairs!=EXP_PAIRS||sum_joins!=EXP_JOINS||comp_n!=35294||sum_decomp!=629743355272ULL||class14+class23!=157435838818ULL){cerr<<"global count mismatch paths="<<sum_paths<<" pairs="<<sum_pairs<<" joins="<<sum_joins<<" comps="<<comp_n<<" decompositions="<<sum_decomp<<" classes="<<class14<<","<<class23<<"\n";return 17;}
 sort(top_hol.begin(),top_hol.end(),[](const HolTop&a,const HolTop&b){return a.c8>b.c8;});
 vector<u64> dist;dist.reserve(top_hol.size());u64 zero_components=0;for(const auto&t:top_hol){dist.push_back(t.c8);if(t.c8==0)++zero_components;}
 auto sum_top=[&](size_t n){u64 s=0;for(size_t i=0;i<min(n,dist.size());++i)s+=dist[i];return s;};
 auto bp=[&](u64 x){return (u64)(((__uint128_t)x*10000)/(sum_decomp/4));};
 size_t ncomp=dist.size(),top1pct=(ncomp+99)/100,top5pct=(ncomp+19)/20,top10pct=(ncomp+9)/10;
 u64 top1=sum_top(1),top4=sum_top(4),top10=sum_top(10),top1p=sum_top(top1pct),top5p=sum_top(top5pct),top10p=sum_top(top10pct);
 auto qdesc=[&](size_t rank){return dist[min(rank,ncomp)-1];};
 u64 q50=qdesc((ncomp+1)/2),q90=qdesc((ncomp+9)/10),q95=qdesc((ncomp+19)/20),q99=qdesc((ncomp+99)/100);

 map<u64,u64> histogram,hist14,hist23; __uint128_t sumsq=0, weighted=0,sq14=0,sq23=0,w14=0,w23=0; u64 total_c8=0,total14=0,total23=0,rank=0,rank14=0,rank23=0;
 for(const auto&t:top_hol){histogram[t.c8]++;total_c8+=t.c8;sumsq+=(__uint128_t)t.c8*t.c8;hist14[t.c14]++;hist23[t.c23]++;total14+=t.c14;total23+=t.c23;sq14+=(__uint128_t)t.c14*t.c14;sq23+=(__uint128_t)t.c23*t.c23;}
 for(const auto&kv:histogram)for(u64 k=0;k<kv.second;++k){++rank;weighted+=(__uint128_t)rank*kv.first;}
 for(const auto&kv:hist14)for(u64 k=0;k<kv.second;++k){++rank14;w14+=(__uint128_t)rank14*kv.first;}
 for(const auto&kv:hist23)for(u64 k=0;k<kv.second;++k){++rank23;w23+=(__uint128_t)rank23*kv.first;}
 __uint128_t gnum=2*weighted-(__uint128_t)(ncomp+1)*total_c8, gden=(__uint128_t)ncomp*total_c8;
 __uint128_t g14=2*w14-(__uint128_t)(ncomp+1)*total14,g23=2*w23-(__uint128_t)(ncomp+1)*total23,d14=(__uint128_t)ncomp*total14,d23=(__uint128_t)ncomp*total23;
 u64 hhi_1e8=(u64)(sumsq*100000000ULL/((__uint128_t)total_c8*total_c8)),h14=(u64)(sq14*100000000ULL/((__uint128_t)total14*total14)),h23=(u64)(sq23*100000000ULL/((__uint128_t)total23*total23));
 if(total_c8!=157435838818ULL || total14!=98306121241ULL || total23!=59129717577ULL || gnum>gden || g14>d14 || g23>d23)return 18;
 map<pair<u64,u64>,u64> joint; map<pair<u64,u64>,vector<uint32_t>> joint_roots; map<int64_t,u64> difference_hist;
 u64 dominant14=0,dominant23=0,tied=0; __uint128_t sumxy=0;

 for(const auto&t:top_hol){joint[{t.c14,t.c23}]++;joint_roots[{t.c14,t.c23}].push_back(t.root);difference_hist[(int64_t)t.c14-(int64_t)t.c23]++;sumxy+=(__uint128_t)t.c14*t.c23;if(t.c14>t.c23)++dominant14;else if(t.c23>t.c14)++dominant23;else ++tied;}
 long double cov=(long double)sumxy/ncomp-((long double)total14/ncomp)*((long double)total23/ncomp);
 long double var14=(long double)sq14/ncomp-((long double)total14/ncomp)*((long double)total14/ncomp);
 long double var23=(long double)sq23/ncomp-((long double)total23/ncomp)*((long double)total23/ncomp);
 long double corr=(var14>0&&var23>0)?cov/sqrtl(var14*var23):0;
 if(dominant14+dominant23+tied!=ncomp || joint.empty() || difference_hist.empty())return 19;
 if(top_hol.size()>10)top_hol.resize(10);
 struct rusage ru{};getrusage(RUSAGE_SELF,&ru);auto ms=chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now()-t0).count();
 cout<<"{\"stage\":\"583-CZ.3-AC-C8-invariance-by-structural-class\",\"status\":\"passed\",\"components_with_paths\":"<<comp_n
 <<",\"simple_length3_paths\":"<<sum_paths<<",\"distinct_endpoint_pairs\":"<<sum_pairs<<",\"candidate_endpoint_pair_joins\":"<<sum_joins
 <<",\"direct_oracle_checks\":"<<oracle_n<<",\"valid_decompositions\":"<<sum_decomp<<",\"C8_total\":"<<(sum_decomp/4)
 <<",\"C8_class_{1,4}\":"<<class14<<",\"C8_class_{2,3}\":"<<class23
 <<",\"maximum_component_paths\":"<<max_paths<<",\"maximum_component_endpoint_pairs\":"<<max_pairs<<",\"maximum_component_candidate_joins\":"<<max_joins;
 cout<<",\"top_components_by_C8\":[";
 for(size_t i=0;i<top_hol.size();++i){const auto&t=top_hol[i];if(i)cout<<",";cout<<"{\"component_root\":"<<t.root<<",\"C8_total\":"<<t.c8<<",\"class_{1,4}\":"<<t.c14<<",\"class_{2,3}\":"<<t.c23<<",\"paths\":"<<t.paths<<",\"endpoint_pairs\":"<<t.pairs<<",\"candidate_joins\":"<<t.joins<<"}";}
 cout<<"],\"joint_class_distribution\":{\"distinct_pairs\":"<<joint.size()<<",\"class_1_4_dominant_components\":"<<dominant14<<",\"class_2_3_dominant_components\":"<<dominant23<<",\"ties\":"<<tied<<",\"sum_product\":\""<<u128str(sumxy)<<"\",\"covariance\":"<<(double)cov<<",\"pearson_correlation\":"<<(double)corr<<",\"pairs\":[";

 {bool first=true;for(const auto&kv:joint){if(!first)cout<<",";first=false;cout<<"{\"class_1_4\":"<<kv.first.first<<",\"class_2_3\":"<<kv.first.second<<",\"component_count\":"<<kv.second<<",\"gcd\":"<<std::gcd(kv.first.first,kv.first.second)<<",\"component_roots\":[";const auto& roots=joint_roots.at(kv.first);for(size_t j=0;j<roots.size();++j){if(j)cout<<",";cout<<roots[j];}cout<<"]}";}}

 cout<<"]},\"difference_distribution\":[";

 {bool first=true;for(const auto&kv:difference_hist){if(!first)cout<<",";first=false;cout<<"{\"difference_1_4_minus_2_3\":"<<kv.first<<",\"component_count\":"<<kv.second<<"}";}}

  cout<<"],\"distribution_summary\":{\"components\":"<<ncomp<<",\"zero_C8_components\":"<<zero_components<<",\"top1_share_bp\":"<<bp(top1)<<",\"top4_share_bp\":"<<bp(top4)<<",\"top10_share_bp\":"<<bp(top10)<<",\"top1pct_share_bp\":"<<bp(top1p)<<",\"top5pct_share_bp\":"<<bp(top5p)<<",\"top10pct_share_bp\":"<<bp(top10p)<<",\"descending_q50\":"<<q50<<",\"descending_q90\":"<<q90<<",\"descending_q95\":"<<q95<<",\"descending_q99\":"<<q99<<"},\"full_distribution\":{\"distinct_C8_values\":"<<histogram.size()<<",\"histogram\":[";
 {bool first=true;for(const auto&kv:histogram){if(!first)cout<<",";first=false;cout<<"{\"C8_per_component\":"<<kv.first<<",\"component_count\":"<<kv.second<<"}";}}
 cout<<"],\"herfindahl_index_scaled_1e8\":"<<hhi_1e8<<",\"herfindahl_numerator\":\""<<u128str(sumsq)<<"\",\"herfindahl_denominator\":\""<<u128str((__uint128_t)total_c8*total_c8)<<"\",\"gini_numerator\":\""<<u128str(gnum)<<"\",\"gini_denominator\":\""<<u128str(gden)<<"\"},\"elapsed_ms\":"<<ms; cout<<",\"class_distributions\":{\"class_1_4\":{\"total\":"<<total14<<",\"distinct_values\":"<<hist14.size()<<",\"histogram\":[";
 {bool first=true;for(const auto&kv:hist14){if(!first)cout<<",";first=false;cout<<"{\"value\":"<<kv.first<<",\"component_count\":"<<kv.second<<"}";}}
 cout<<"],\"hhi_scaled_1e8\":"<<h14<<",\"hhi_numerator\":\""<<u128str(sq14)<<"\",\"hhi_denominator\":\""<<u128str((__uint128_t)total14*total14)<<"\",\"gini_numerator\":\""<<u128str(g14)<<"\",\"gini_denominator\":\""<<u128str(d14)<<"\"},\"class_2_3\":{\"total\":"<<total23<<",\"distinct_values\":"<<hist23.size()<<",\"histogram\":[";
 {bool first=true;for(const auto&kv:hist23){if(!first)cout<<",";first=false;cout<<"{\"value\":"<<kv.first<<",\"component_count\":"<<kv.second<<"}";}}
 cout<<"],\"hhi_scaled_1e8\":"<<h23<<",\"hhi_numerator\":\""<<u128str(sq23)<<"\",\"hhi_denominator\":\""<<u128str((__uint128_t)total23*total23)<<"\",\"gini_numerator\":\""<<u128str(g23)<<"\",\"gini_denominator\":\""<<u128str(d23)<<"\"}}"; cout<<",\"structural_class_c8_consistency\":{\"class_count\":"<<structural_class_pairs.size()<<",\"classes\":[";
 {bool fc=true;for(const auto&kv:structural_class_pairs){if(!fc)cout<<",";fc=false;cout<<"{\"column_degree_histogram\":[";bool fd=true;for(auto [deg,count]:kv.first){if(!fd)cout<<",";fd=false;cout<<"["<<deg<<","<<count<<"]";}cout<<"],\"component_count\":";u64 total=0;for(auto p:kv.second)total+=p.second;cout<<total<<",\"distinct_C8_pairs\":"<<kv.second.size()<<",\"pairs\":[";bool fp=true;for(auto [p,count]:kv.second){if(!fp)cout<<",";fp=false;cout<<"{\"class_1_4\":"<<p.first<<",\"class_2_3\":"<<p.second<<",\"component_count\":"<<count<<"}";}cout<<"]}";}}
 cout<<"]},\"peak_rss_KiB\":"<<ru.ru_maxrss<<",\"method\":\"Signature convolution over F5* with exact row, column and pair inclusion-exclusion; opposite endpoints removed before aggregation; first 10000 joins checked against direct enumeration.\",\"scope\":\"Exact componentwise weighted C8 holonomy census of the supplied labelled matrix; component concentration and quantiles for the supplied labelled matrix; not a topological invariant claim for the Borromean link.\"}\n";
}

// Stage 583-CZ.3-Z: paired joint distribution, dominance counts, differences and covariance.





// CI trigger: full component histogram, exact HHI and Gini certificate.

// Independent reproduction trigger: no algorithmic change; Stage 583-CZ.3-Z independent certificate rerun.

// CI trigger: paired class distribution and exact componentwise dominance census.

// Re-run after correcting JSON escaping in the certificate serializer.

// Trigger CI for Etapa 583-CZ.3-AA component provenance certificate.

// Independent reproduction trigger: provenance certificate root partition and pair multiplicities.

// Independent reproduction trigger: AC certificate re-execution on a separate GitHub Actions runner.
