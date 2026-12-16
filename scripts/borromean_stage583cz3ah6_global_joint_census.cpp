#include <bits/stdc++.h>
#include "borromean_stage583cz3ah3_pair_census.hpp"
#include "borromean_stage583cz3ah6_cached_kernel.hpp"
#include <sys/resource.h>
using namespace std; using u64=uint64_t;
static string u128str(__uint128_t x){if(!x)return "0";string s;while(x){s.push_back(char('0'+x%10));x/=10;}reverse(s.begin(),s.end());return s;}
static constexpr uint32_t R=1629156,C=791676,N=R+C,CMASK=(1u<<20)-1;
static constexpr u64 E=2984225,EXP_PATHS=188735227,EXP_PAIRS=41436748,EXP_JOINS=747421394;
static constexpr uint8_t INV5[5]={0,1,3,2,4};
struct DSU{vector<uint32_t>p,s;DSU():p(N),s(N,1){iota(p.begin(),p.end(),0);}uint32_t f(uint32_t x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}void j(uint32_t a,uint32_t b){a=f(a);b=f(b);if(a==b)return;if(s[a]<s[b])swap(a,b);p[b]=a;s[a]+=s[b];}};
static inline uint32_t rr(u64 z){return uint32_t(z>>26);}
static inline uint32_t cc(u64 z){return uint32_t((z>>6)&CMASK);}
static inline uint32_t ss(u64 z){return uint32_t((z>>3)&7);}
static inline uint32_t pp(u64 z){return uint32_t(z&7);}
static uint8_t canon8(uint8_t w){uint8_t best=255;for(int rev=0;rev<2;++rev){uint8_t v=w;if(rev){v=0;for(int i=0;i<8;++i)v|=((w>>i)&1)<<(7-i);}for(int k=0;k<8;++k){uint8_t r=uint8_t((v>>k)|(v<<(8-k)));if(r<best)best=r;}}return best;}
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
static void row_phist(const vector<u64>&a,u64 l,u64 h,uint32_t target,u64 out[8]){auto it=lower_bound(a.begin()+l,a.begin()+h,target,[](u64 z,uint32_t x){return rr(z)<x;});for(;it!=a.begin()+h&&rr(*it)==target;++it)++out[pp(*it)];}
static void col_phist(const vector<u64>&a,u64 l,u64 h,uint32_t target,u64 out[8]){auto it=lower_bound(a.begin()+l,a.begin()+h,target,[](u64 z,uint32_t x){return cc(z)<x;});for(;it!=a.begin()+h&&cc(*it)==target;++it)++out[pp(*it)];}
static void exact_phist(const vector<u64>&a,u64 l,u64 h,uint32_t r,uint32_t c,u64 out[8]){auto it=lower_bound(a.begin()+l,a.begin()+h,pair<uint32_t,uint32_t>{r,c},[](u64 z,const pair<uint32_t,uint32_t>&x){return rr(z)!=x.first?rr(z)<x.first:cc(z)<x.second;});if(it!=a.begin()+h&&rr(*it)==r&&cc(*it)==c)++out[pp(*it)];}
static bool next_row_phist(const vector<u64>&a,u64& i,u64 h,uint32_t ar,uint32_t ac,uint32_t& key,u64 hist[8]){fill(hist,hist+8,0);while(i<h&&(rr(a[i])==ar||cc(a[i])==ac))++i;if(i==h)return false;key=rr(a[i]);while(i<h&&rr(a[i])==key){if(rr(a[i])!=ar&&cc(a[i])!=ac)++hist[pp(a[i])];++i;}return true;}
static bool next_col_phist(const vector<u64>&a,u64& i,u64 h,uint32_t ar,uint32_t ac,uint32_t& key,u64 hist[8]){fill(hist,hist+8,0);while(i<h&&(rr(a[i])==ar||cc(a[i])==ac))++i;if(i==h)return false;key=cc(a[i]);while(i<h&&cc(a[i])==key){if(rr(a[i])!=ar&&cc(a[i])!=ac)++hist[pp(a[i])];++i;}return true;}
static void shared_rows_phist(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc,u64 out[8][8]){u64 i=al,j=bl,ha[8],hb[8];uint32_t ka=0,kb=0;bool xa=next_row_phist(a,i,ah,ar,ac,ka,ha),xb=next_row_phist(b,j,bh,br,bc,kb,hb);while(xa&&xb){if(ka<kb)xa=next_row_phist(a,i,ah,ar,ac,ka,ha);else if(kb<ka)xb=next_row_phist(b,j,bh,br,bc,kb,hb);else{for(int x=0;x<8;++x)if(ha[x])for(int y=0;y<8;++y)if(hb[y])out[x][y]-=ha[x]*hb[y];xa=next_row_phist(a,i,ah,ar,ac,ka,ha);xb=next_row_phist(b,j,bh,br,bc,kb,hb);}}}
static void shared_cols_phist(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc,u64 out[8][8]){u64 i=al,j=bl,ha[8],hb[8];uint32_t ka=0,kb=0;bool xa=next_col_phist(a,i,ah,ar,ac,ka,ha),xb=next_col_phist(b,j,bh,br,bc,kb,hb);while(xa&&xb){if(ka<kb)xa=next_col_phist(a,i,ah,ar,ac,ka,ha);else if(kb<ka)xb=next_col_phist(b,j,bh,br,bc,kb,hb);else{for(int x=0;x<8;++x)if(ha[x])for(int y=0;y<8;++y)if(hb[y])out[x][y]-=ha[x]*hb[y];xa=next_col_phist(a,i,ah,ar,ac,ka,ha);xb=next_col_phist(b,j,bh,br,bc,kb,hb);}}}
static void shared_exact_phist(const vector<u64>&a,u64 al,u64 ah,uint32_t ar,uint32_t ac,const vector<u64>&b,u64 bl,u64 bh,uint32_t br,uint32_t bc,u64 out[8][8]){u64 i=al,j=bl;while(i<ah&&j<bh){u64 x=a[i],y=b[j];if(rr(x)==ar||cc(x)==ac){++i;continue;}if(rr(y)==br||cc(y)==bc){++j;continue;}if(rr(x)<rr(y)||(rr(x)==rr(y)&&cc(x)<cc(y)))++i;else if(rr(y)<rr(x)||(rr(y)==rr(x)&&cc(y)<cc(x)))++j;else{++out[pp(x)][pp(y)];++i;++j;}}}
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
 bool profile_real=false;u64 profile_limit=0;u64 profile_component_limit=256;
 if(argc!=3&&argc!=5)return 2;
 if(argc==5){if(string(argv[3])!="--profile-real")return 2;profile_real=true;profile_limit=stoull(argv[4]);if(!profile_limit)return 2;}
 vector<vector<pair<uint32_t,uint8_t>>>rn(R),cn(C);DSU d;ifstream in(argv[1]),prov(argv[2]);if(!in||!prov)return 3;
 string line,pline;uint32_t row=0;u64 edges=0;
 while(getline(in,line)){auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C)return 5;while(p<line.size()&&line[p]!=',')++p;++p;u64 v=0;while(p<line.size()&&isdigit((unsigned char)line[p]))v=v*10+(line[p++]-'0');if(v<1||v>4)return 6;while(p<line.size()&&line[p]!=']')++p;++p;if(!getline(prov,pline))return 18;unsigned pr,pc,lv,rv,pf;if(sscanf(pline.c_str(),"[%u,%u,%u,%u,%u]",&pr,&pc,&lv,&rv,&pf)!=5||pr!=row||pc!=c||pf!=v)return 19;uint8_t side=(lv?0:1);uint8_t encoded=uint8_t((v<<1)|side);rn[row].push_back({(uint32_t)c,encoded});cn[c].push_back({row,encoded});d.j(row,R+c);++edges;}else ++p;}++row;}
 if(row!=R||edges!=E||getline(prov,pline)){cerr<<"input/provenance mismatch "<<row<<" "<<edges<<"\n";return 7;}
 vector<vector<uint32_t>>comp_cols(N);for(uint32_t c=0;c<C;++c)if(!cn[c].empty())comp_cols[d.f(R+c)].push_back(c);
 vector<uint16_t>cnt(R,0);vector<uint32_t>touched;touched.reserve(200000);vector<int32_t>pair_index(R,-1),local(C,-1);
 u64 sum_paths=0,sum_pairs=0,sum_joins=0,sum_decomp=0,comp_n=0,oracle_n=0,ah_real_checks=0,ah_direct_checks=0,ah_kernel_ns=0;
 u64 profile_components=0,profile_joins=0,profile_cache_hits=0,profile_cache_misses=0,profile_cache_evictions=0,profile_fallbacks=0,profile_min_columns=UINT64_MAX,profile_max_columns=0;__uint128_t profile_sum_columns=0;
 u64 profile_reference_ns=0,profile_cached_ns=0,profile_direct_ns=0,profile_general_ns=0,profile_dispatch_direct=0,profile_dispatch_general=0,profile_general_a=0,profile_general_b=0,profile_general_product=0,profile_min_a=UINT64_MAX,profile_max_a=0,profile_min_b=UINT64_MAX,profile_max_b=0;
 __uint128_t profile_sum_a=0,profile_sum_b=0,profile_sum_product=0;u64 profile_cache_peak=0,profile_products_le_256=0,profile_products_gt_256=0,profile_max_product=0;
 u64 class14=0,class23=0,base_sum=0,row_sum=0,col_sum=0,both_sum=0,max_paths=0,max_pairs=0,max_joins=0;map<uint8_t,__uint128_t> word_decompositions; __uint128_t joint_global[30][2]{};
 struct ComponentJoint{uint32_t root;__uint128_t cells[30][2];};vector<ComponentJoint> component_joint;component_joint.reserve(35294);
 vector<Top>top_join;vector<HolTop>top_hol;auto t0=chrono::steady_clock::now();
 vector<uint32_t>profile_order;
 if(profile_real){for(uint32_t r=0;r<N;++r)if(!comp_cols[r].empty())profile_order.push_back(r);
   sort(profile_order.begin(),profile_order.end(),[&](uint32_t a,uint32_t b){return comp_cols[a].size()!=comp_cols[b].size()?comp_cols[a].size()>comp_cols[b].size():a<b;});
   if(profile_order.size()>profile_component_limit){
     vector<uint32_t> stratified;stratified.reserve(profile_component_limit);
     for(u64 k=0;k<profile_component_limit;++k){
       const auto idx=profile_component_limit==1?0:
         static_cast<size_t>((static_cast<__uint128_t>(k)*(profile_order.size()-1))/(profile_component_limit-1));
       stratified.push_back(profile_order[idx]);
     }
     profile_order.swap(stratified);
   }
 }
 for(uint64_t order=0;order<(profile_real?profile_order.size():N);++order){if(profile_real&&profile_components>=profile_component_limit)break;
  const uint32_t root=profile_real?profile_order[order]:static_cast<uint32_t>(order);const auto&cols=comp_cols[root];if(cols.empty())continue;u64 cp=0,cq=0;
  for(uint32_t c0:cols){touched.clear();for(auto [rm,a]:cn[c0])for(auto [cm,b]:rn[rm])if(cm!=c0)for(auto [r0,z]:cn[cm])if(r0!=rm){if(!cnt[r0])touched.push_back(r0);if(cnt[r0]==UINT16_MAX)return 8;++cnt[r0];}for(uint32_t r0:touched){cp+=cnt[r0];++cq;cnt[r0]=0;}}
  if(cp==0){if(cq)return 9;continue;}if(!cq)return 10;
  __uint128_t joint_component[30][2]{};
  vector<u64>co(cols.size()+1);vector<uint32_t>er;vector<uint16_t>mult;er.reserve(cq);mult.reserve(cq);
  for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];touched.clear();for(auto [rm,a]:cn[c0])for(auto [cm,b]:rn[rm])if(cm!=c0)for(auto [r0,z]:cn[cm])if(r0!=rm){if(!cnt[r0])touched.push_back(r0);++cnt[r0];}sort(touched.begin(),touched.end());for(uint32_t r0:touched){er.push_back(r0);mult.push_back(cnt[r0]);cnt[r0]=0;}co[ci+1]=er.size();}
  vector<u64>po(er.size()+1);for(size_t i=0;i<er.size();++i)po[i+1]=po[i]+mult[i];if(po.back()!=cp||er.size()!=cq)return 11;
  vector<u64>packed(cp);vector<array<uint16_t,5>>ph(cq);vector<array<uint16_t,8>>pph(cq);vector<uint32_t>cur(cq);for(size_t i=0;i<cq;++i)cur[i]=po[i];
  for(size_t ci=0;ci<cols.size();++ci){uint32_t c0=cols[ci];for(u64 i=co[ci];i<co[ci+1];++i)pair_index[er[i]]=i;
   for(auto [rm,av]:cn[c0])for(auto [cm,bv]:rn[rm])if(cm!=c0)for(auto [r0,zv]:cn[cm])if(r0!=rm){int32_t ix=pair_index[r0];if(ix<0)return 12;uint8_t a=av>>1,b=bv>>1,z=zv>>1;uint8_t pat=(av&1)|((bv&1)<<1)|((zv&1)<<2);uint8_t sig=(uint8_t)((a*z*INV5[b])%5);u64 code=(u64(rm)<<26)|(u64(cm)<<6)|(u64(sig)<<3)|pat;packed[cur[ix]++]=code;++ph[ix][sig];++pph[ix][pat];}
   for(u64 i=co[ci];i<co[ci+1];++i){if(cur[i]!=po[i+1])return 13;pair_index[er[i]]=-1;}}
  vector<u64>rs=packed,cs=packed;auto rowcmp=[](u64 a,u64 b){return rr(a)!=rr(b)?rr(a)<rr(b):cc(a)<cc(b);};auto colcmp=[](u64 a,u64 b){return cc(a)!=cc(b)?cc(a)<cc(b):rr(a)<rr(b);};
  for(size_t i=0;i<cq;++i){sort(rs.begin()+po[i],rs.begin()+po[i+1],rowcmp);sort(cs.begin()+po[i],cs.begin()+po[i+1],colcmp);}
  for(uint32_t i=0;i<cols.size();++i)local[cols[i]]=i;
  u64 joins=0,decomp=0,cb=0,cr=0,ccol=0,cboth=0,cl14=0,cl23=0,profile_component_joins=0;
  vector<u64> profile_pi_targets;
  if(profile_real){const u64 target_count=min(profile_limit,cq);profile_pi_targets.reserve(target_count);
    for(u64 k=0;k<target_count;++k){const u64 idx=target_count==1?0:
      static_cast<u64>((static_cast<__uint128_t>(k)*(cq-1))/(target_count-1));
      profile_pi_targets.push_back(idx);}
  }
  ah6cache::ComponentCache profile_cache(64u*1024u*1024u);
  for(size_t ci=0;ci<cols.size()&&(!profile_real||profile_component_joins<profile_limit);++ci){uint32_t c1=cols[ci];for(u64 pi=co[ci];pi<co[ci+1]&&(!profile_real||profile_component_joins<profile_limit);++pi){if(profile_real&&!binary_search(profile_pi_targets.begin(),profile_pi_targets.end(),pi))continue;bool profile_pi_sampled=false;uint32_t r1=er[pi];for(auto [c2,e12v]:rn[r1]){if(profile_real&&(profile_component_joins>=profile_limit||profile_pi_sampled))break;if(c2<=c1||local[c2]<0)continue;uint8_t edge12=e12v>>1,edge12p=e12v&1;uint32_t cj=local[c2];for(auto [r2,e21v]:cn[c1]){if(profile_real&&(profile_component_joins>=profile_limit||profile_pi_sampled))break;if(r2==r1)continue;uint8_t edge21=e21v>>1,edge21p=e21v&1;auto it=lower_bound(er.begin()+co[cj],er.begin()+co[cj+1],r2);if(it==er.begin()+co[cj+1]||*it!=r2)continue;u64 qi=it-er.begin();++joins;
    if(profile_real){
      const u64 na=po[pi+1]-po[pi],nb=po[qi+1]-po[qi];
      const auto r0=chrono::steady_clock::now();
      const auto reference=ah3::packed_pair_state_census_sorted(rs,cs,po[pi],po[pi+1],r2,c2,po[qi],po[qi+1],r1,c1);
      const auto r1t=chrono::steady_clock::now();
      const auto direct0=chrono::steady_clock::now();
      const auto direct=ah3::packed_pair_state_census_direct_sorted(rs,po[pi],po[pi+1],r2,c2,po[qi],po[qi+1],r1,c1);
      const auto direct1=chrono::steady_clock::now();
      const auto general0=chrono::steady_clock::now();
      const auto general=ah3::packed_pair_state_census_sorted_general(rs,cs,po[pi],po[pi+1],r2,c2,po[qi],po[qi+1],r1,c1);
      const auto general1=chrono::steady_clock::now();
      const auto cached=ah6cache::census_slices(profile_cache,pi,po[pi],po[pi+1],r2,c2,qi,po[qi],po[qi+1],r1,c1,rs,cs,0);
      const auto c1t=chrono::steady_clock::now();
      if(direct!=general || reference!=direct){cerr<<"AH.6 real direct/general mismatch root="<<root<<" join="<<joins<<"\\n";return 42;}
      if(reference!=cached){cerr<<"AH.6 real cache mismatch root="<<root<<" join="<<joins<<"\\n";return 40;}
      if(ah3::packed_pair_state_uses_direct(na,nb))++profile_dispatch_direct;else {++profile_dispatch_general;profile_general_a=na;profile_general_b=nb;profile_general_product=na*nb;}
      profile_direct_ns+=chrono::duration_cast<chrono::nanoseconds>(direct1-direct0).count();
      profile_general_ns+=chrono::duration_cast<chrono::nanoseconds>(general1-general0).count();
      const auto ref_table=ah3::classify(reference,edge12,edge12p,edge21,edge21p);
      const auto cache_table=ah3::classify(cached,edge12,edge12p,edge21,edge21p);
      if(ref_table!=cache_table){cerr<<"AH.6 real cache classification mismatch root="<<root<<" join="<<joins<<"\\n";return 41;}
      profile_reference_ns+=chrono::duration_cast<chrono::nanoseconds>(r1t-r0).count();
      profile_cached_ns+=chrono::duration_cast<chrono::nanoseconds>(c1t-r1t).count();
      profile_min_a=min(profile_min_a,na);profile_max_a=max(profile_max_a,na);
      profile_min_b=min(profile_min_b,nb);profile_max_b=max(profile_max_b,nb);
      profile_sum_a+=na;profile_sum_b+=nb;
      const u64 product=na*nb;profile_sum_product+=product;profile_max_product=max(profile_max_product,product);if(product<=256)++profile_products_le_256;else ++profile_products_gt_256;
      ++profile_component_joins;++profile_joins;profile_pi_sampled=true;
      continue;
    }
    u64 ha[5]={},hb[5]={},hr[5]={},hc[5]={},he[5]={};u64 pa[8]={},pb[8]={},prh[8]={},pch[8]={},peh[8]={};
    for(int k=1;k<=4;++k){ha[k]=ph[pi][k];hb[k]=ph[qi][k];}for(int k=0;k<8;++k){pa[k]=pph[pi][k];pb[k]=pph[qi][k];}
    row_hist(rs,po[pi],po[pi+1],r2,hr);col_hist(cs,po[pi],po[pi+1],c2,hc);exact_hist(rs,po[pi],po[pi+1],r2,c2,he);
    for(int k=1;k<=4;++k)ha[k]=ha[k]-hr[k]-hc[k]+he[k];row_phist(rs,po[pi],po[pi+1],r2,prh);col_phist(cs,po[pi],po[pi+1],c2,pch);exact_phist(rs,po[pi],po[pi+1],r2,c2,peh);for(int k=0;k<8;++k)pa[k]=pa[k]-prh[k]-pch[k]+peh[k];
    fill(hr,hr+5,0);fill(hc,hc+5,0);fill(he,he+5,0);
    row_hist(rs,po[qi],po[qi+1],r1,hr);col_hist(cs,po[qi],po[qi+1],c1,hc);exact_hist(rs,po[qi],po[qi+1],r1,c1,he);
    for(int k=1;k<=4;++k)hb[k]=hb[k]-hr[k]-hc[k]+he[k];fill(prh,prh+8,0);fill(pch,pch+8,0);fill(peh,peh+8,0);row_phist(rs,po[qi],po[qi+1],r1,prh);col_phist(cs,po[qi],po[qi+1],c1,pch);exact_phist(rs,po[qi],po[qi+1],r1,c1,peh);for(int k=0;k<8;++k)pb[k]=pb[k]-prh[k]-pch[k]+peh[k];
    u64 bins[5]={};add_conv(bins,ha,hb,1);
    shared_rows(rs,po[pi],po[pi+1],r2,c2,rs,po[qi],po[qi+1],r1,c1,bins);
    shared_cols(cs,po[pi],po[pi+1],r2,c2,cs,po[qi],po[qi+1],r1,c1,bins);
    shared_exact(rs,po[pi],po[pi+1],r2,c2,rs,po[qi],po[qi+1],r1,c1,bins);
    u64 wbins[8][8]={};for(int x=0;x<8;++x)if(pa[x])for(int y=0;y<8;++y)if(pb[y])wbins[x][y]=pa[x]*pb[y];shared_rows_phist(rs,po[pi],po[pi+1],r2,c2,rs,po[qi],po[qi+1],r1,c1,wbins);shared_cols_phist(cs,po[pi],po[pi+1],r2,c2,cs,po[qi],po[qi+1],r1,c1,wbins);shared_exact_phist(rs,po[pi],po[pi+1],r2,c2,rs,po[qi],po[qi+1],r1,c1,wbins);
    // AH.6 component-resolved extension: accumulate the joint kernel for every real AG join.
    // Reconcile both marginals against the already-homologated AG calculation.
    {
      const auto joint_states=ah3::packed_pair_state_census_sorted(rs,cs,po[pi],po[pi+1],r2,c2,po[qi],po[qi+1],r1,c1);
      const auto joint=ah3::classify(joint_states,edge12,edge12p,edge21,edge21p);
      for(int w=0;w<30;++w)for(int h=0;h<2;++h){joint_global[w][h]+=joint[w][h];joint_component[w][h]+=joint[w][h];}
      // Fully independent 30x2 direct oracle on small real joins.
      const u64 na=po[pi+1]-po[pi],nb=po[qi+1]-po[qi];
      if(ah_direct_checks<64 && na*nb<=4096){
        ah3::Table direct_joint{};
        constexpr uint8_t inv5_local[5]={0,1,3,2,4};
        for(u64 za=po[pi];za<po[pi+1];++za){
          const auto xa=ah3::from_ag_packed(packed[za]);
          if(xa.row==r2||xa.col==c2)continue;
          for(u64 zb=po[qi];zb<po[qi+1];++zb){
            const auto xb=ah3::from_ag_packed(packed[zb]);
            if(xb.row==r1||xb.col==c1||xa.row==xb.row||xa.col==xb.col)continue;
            const u64 hol=(u64(xa.signature)*xb.signature*inv5_local[(edge12*edge21)%5])%5;
            const int hc=(hol==1||hol==4)?0:1;
            const uint8_t word=uint8_t(xa.pattern|(edge12p<<3)|(xb.pattern<<4)|(edge21p<<7));
            ++direct_joint[ah3::canonical_d8(word)][hc];
          }
        }
        for(int w=0;w<30;++w)for(int h=0;h<2;++h)if(direct_joint[w][h]!=joint[w][h]){
          cerr<<"AH direct 30x2 mismatch join="<<joins<<" cell="<<w<<","<<h<<" got="<<joint[w][h]<<" direct="<<direct_joint[w][h]<<"\\n";return 33;
        }
        ++ah_direct_checks;
      }
      ++ah_real_checks;
    }u64 direct[5]={};if(oracle_n<10000){direct_hist(packed,po[pi],po[pi+1],r2,c2,packed,po[qi],po[qi+1],r1,c1,direct);for(int k=1;k<=4;++k)if(direct[k]!=bins[k]){cerr<<"oracle mismatch join="<<joins<<" bin="<<k<<" got="<<bins[k]<<" direct="<<direct[k]<<"\n";return 14;}u64 dpa[8]={},dpb[8]={};for(u64 z=po[pi];z<po[pi+1];++z)if(rr(packed[z])!=r2&&cc(packed[z])!=c2)++dpa[pp(packed[z])];for(u64 z=po[qi];z<po[qi+1];++z)if(rr(packed[z])!=r1&&cc(packed[z])!=c1)++dpb[pp(packed[z])];for(int k=0;k<8;++k)if(dpa[k]!=pa[k]||dpb[k]!=pb[k]){cerr<<"pattern oracle mismatch join="<<joins<<" pattern="<<k<<"\n";return 24;}if(oracle_n<1000){u64 direct_words[8][8]={};for(u64 za=po[pi];za<po[pi+1];++za){if(rr(packed[za])==r2||cc(packed[za])==c2)continue;for(u64 zb=po[qi];zb<po[qi+1];++zb){if(rr(packed[zb])==r1||cc(packed[zb])==c1)continue;if(rr(packed[za])!=rr(packed[zb])&&cc(packed[za])!=cc(packed[zb]))++direct_words[pp(packed[za])][pp(packed[zb])];}}for(int x=0;x<8;++x)for(int y=0;y<8;++y)if(direct_words[x][y]!=wbins[x][y]){cerr<<"joint-pattern oracle mismatch join="<<joins<<" pair="<<x<<","<<y<<" got="<<wbins[x][y]<<" direct="<<direct_words[x][y]<<"\\n";return 25;}}++oracle_n;}
    for(int k=1;k<=4;++k)if(bins[k]){if(bins[k]>u64(1)<<60)return 15;u64 hol=(u64(k)*INV5[(edge12*edge21)%5])%5;if(hol==1||hol==4)cl14+=bins[k];else cl23+=bins[k];decomp+=bins[k];}for(int x=0;x<8;++x)for(int y=0;y<8;++y)if(wbins[x][y]){uint8_t word=uint8_t(x|(edge12p<<3)|(y<<4)|(edge21p<<7));word_decompositions[canon8(word)]+=wbins[x][y];}
    cb+=accumulate(ha+1,ha+5,u64(0))*accumulate(hb+1,hb+5,u64(0));
  }}}}
  for(uint32_t c:cols)local[c]=-1;
  if(profile_real){
    ++profile_components;profile_cache_hits+=profile_cache.hits();profile_cache_misses+=profile_cache.misses();
    profile_cache_evictions+=profile_cache.evictions();profile_fallbacks+=profile_cache.fallbacks();profile_cache_peak=max<u64>(profile_cache_peak,profile_cache.peak_bytes());profile_min_columns=min<u64>(profile_min_columns,cols.size());profile_max_columns=max<u64>(profile_max_columns,cols.size());profile_sum_columns+=cols.size();
    continue;
  }
  if(decomp%4||cl14%4||cl23%4)return 16;
  ++comp_n;sum_paths+=cp;sum_pairs+=cq;sum_joins+=joins;sum_decomp+=decomp;class14+=cl14/4;class23+=cl23/4;
  ComponentJoint cj{};cj.root=root;bool component_has_joint=false;for(int w=0;w<30;++w)for(int h=0;h<2;++h){if(joint_component[w][h]%4){cerr<<"AH component cell divisibility failure root="<<root<<" cell="<<w<<","<<h<<"\\n";return 38;}cj.cells[w][h]=joint_component[w][h]/4;if(cj.cells[w][h])component_has_joint=true;}if(component_has_joint)component_joint.push_back(cj);
  max_paths=max(max_paths,cp);max_pairs=max(max_pairs,cq);max_joins=max(max_joins,joins);keep(top_join,{joins,cp,cq,root});top_hol.push_back({(cl14+cl23)/4,cl14/4,cl23/4,cp,cq,joins,root});
 }
 if(profile_real){
   cout<<"{\"mode\":\"AH6_real_join_profile\",\"component_limit\":"<<profile_component_limit
       <<",\"components_sampled\":"<<profile_components<<",\"joins_sampled\":"<<profile_joins<<",\"component_columns_min\":"<<(profile_components?profile_min_columns:0)<<",\"component_columns_max\":"<<profile_max_columns<<",\"component_columns_mean\":"<<(profile_components?double(profile_sum_columns)/profile_components:0)
       <<",\"dispatch_direct_joins\":"<<profile_dispatch_direct<<",\"dispatch_general_joins\":"<<profile_dispatch_general
       <<",\"general_dispatch_slice_a\":"<<profile_general_a<<",\"general_dispatch_slice_b\":"<<profile_general_b<<",\"general_dispatch_product\":"<<profile_general_product
       <<",\"direct_kernel_ns\":"<<profile_direct_ns<<",\"general_kernel_ns\":"<<profile_general_ns
       <<",\"reference_ns\":"<<profile_reference_ns<<",\"cached_ns_including_build\":"<<profile_cached_ns
       <<",\"cache_hits\":"<<profile_cache_hits<<",\"cache_misses_builds\":"<<profile_cache_misses
       <<",\"cache_evictions\":"<<profile_cache_evictions<<",\"small_slice_fallbacks\":"<<profile_fallbacks<<",\"max_component_cache_bytes\":"<<profile_cache_peak
       <<",\"slice_a_min\":"<<(profile_joins?profile_min_a:0)<<",\"slice_a_max\":"<<profile_max_a
       <<",\"slice_a_mean\":"<<(profile_joins?double(profile_sum_a)/profile_joins:0)
       <<",\"slice_b_min\":"<<(profile_joins?profile_min_b:0)<<",\"slice_b_max\":"<<profile_max_b
       <<",\"slice_b_mean\":"<<(profile_joins?double(profile_sum_b)/profile_joins:0)
       <<",\"slice_product_le_256\":"<<profile_products_le_256<<",\"slice_product_gt_256\":"<<profile_products_gt_256
       <<",\"slice_product_max\":"<<profile_max_product<<",\"slice_product_mean\":"<<(profile_joins?double(profile_sum_product)/profile_joins:0)
       <<",\"reference_to_cached_ratio\":"<<(profile_cached_ns?double(profile_reference_ns)/profile_cached_ns:0)<<"}\n";
   return 0;
 }
 __uint128_t joint_total=0, joint_cols[2]={}, joint_rows[30]={};
 for(int w=0;w<30;++w)for(int h=0;h<2;++h){const auto v=joint_global[w][h];joint_total+=v;joint_rows[w]+=v;joint_cols[h]+=v;if(v%4){cerr<<"AH.6 cell divisibility failure "<<w<<","<<h<<"\\n";return 34;}}
 if(joint_total!=629743355272ULL){cerr<<"AH.6 joint total mismatch\\n";return 35;}
 for(int w=0;w<30;++w){__uint128_t expected=0;for(const auto&kv:word_decompositions)if(ah3::canonical_d8(kv.first)==w)expected+=kv.second;if(joint_rows[w]!=expected){cerr<<"AH.6 word marginal mismatch "<<w<<"\\n";return 36;}}
 if(joint_cols[0]!=__uint128_t(class14)*4||joint_cols[1]!=__uint128_t(class23)*4){cerr<<"AH.6 holonomy marginal mismatch\\n";return 37;}

 __uint128_t pattern_total=0;for(const auto&kv:word_decompositions)pattern_total+=kv.second;if(pattern_total!=629743355272ULL)return 21;u64 pattern_cycles=0;for(const auto&kv:word_decompositions){if(kv.second%4)return 22;pattern_cycles+=(u64)(kv.second/4);}if(pattern_cycles!=157435838818ULL)return 23;if(sum_paths!=EXP_PATHS||sum_pairs!=EXP_PAIRS||sum_joins!=EXP_JOINS||comp_n!=35294||sum_decomp!=629743355272ULL||class14+class23!=157435838818ULL){cerr<<"global count mismatch paths="<<sum_paths<<" pairs="<<sum_pairs<<" joins="<<sum_joins<<" comps="<<comp_n<<" decompositions="<<sum_decomp<<" classes="<<class14<<","<<class23<<"\n";return 17;}
 sort(top_hol.begin(),top_hol.end(),[](const HolTop&a,const HolTop&b){return a.c8>b.c8;});
 vector<u64> dist;dist.reserve(top_hol.size());u64 zero_components=0;for(const auto&t:top_hol){dist.push_back(t.c8);if(t.c8==0)++zero_components;}
 auto sum_top=[&](size_t n){u64 s=0;for(size_t i=0;i<min(n,dist.size());++i)s+=dist[i];return s;};
 auto bp=[&](u64 x){return (u64)(((__uint128_t)x*10000)/(sum_decomp/4));};
 size_t ncomp=dist.size(),top1pct=(ncomp+99)/100,top5pct=(ncomp+19)/20,top10pct=(ncomp+9)/10;
 u64 top1=sum_top(1),top4=sum_top(4),top10=sum_top(10),top1p=sum_top(top1pct),top5p=sum_top(top5pct),top10p=sum_top(top10pct);
 auto qdesc=[&](size_t rank){return dist[min(rank,ncomp)-1];};
 u64 q50=qdesc((ncomp+1)/2),q90=qdesc((ncomp+9)/10),q95=qdesc((ncomp+19)/20),q99=qdesc((ncomp+99)/100);

 map<u64,u64> histogram; __uint128_t sumsq=0, weighted=0; u64 total_c8=0, rank=0;
 for(const auto&t:top_hol){histogram[t.c8]++;total_c8+=t.c8;sumsq+=(__uint128_t)t.c8*t.c8;}
 for(const auto&kv:histogram)for(u64 k=0;k<kv.second;++k){++rank;weighted+=(__uint128_t)rank*kv.first;}
 __uint128_t gnum=2*weighted-(__uint128_t)(ncomp+1)*total_c8, gden=(__uint128_t)ncomp*total_c8;
 u64 hhi_1e8=(u64)(sumsq*100000000ULL/((__uint128_t)total_c8*total_c8));
 if(total_c8!=157435838818ULL || gnum>gden)return 18;
 if(top_hol.size()>10)top_hol.resize(10);
 __uint128_t component_sum[30][2]{};for(const auto&cj:component_joint)for(int w=0;w<30;++w)for(int h=0;h<2;++h)component_sum[w][h]+=cj.cells[w][h];
 for(int w=0;w<30;++w)for(int h=0;h<2;++h)if(component_sum[w][h]!=joint_global[w][h]/4){cerr<<"AH component/global reconciliation failure cell="<<w<<","<<h<<"\\n";return 39;}
 struct rusage ru{};getrusage(RUSAGE_SELF,&ru);auto ms=chrono::duration_cast<chrono::milliseconds>(chrono::steady_clock::now()-t0).count();
 cout<<"{\"stage\":\"583-CZ.3-AH.6-global-joint-census\",\"status\":\"passed\",\"components_with_paths\":"<<comp_n
 <<",\"simple_length3_paths\":"<<sum_paths<<",\"distinct_endpoint_pairs\":"<<sum_pairs<<",\"candidate_endpoint_pair_joins\":"<<sum_joins
 <<",\"direct_oracle_checks\":"<<oracle_n<<",\"AH_real_join_checks\":"<<ah_real_checks<<",\"AH_direct_30x2_checks\":"<<ah_direct_checks<<",\"AH_kernel_10000_elapsed_ms\":"<<(ah_kernel_ns/1000000)<<",\"valid_decompositions\":"<<sum_decomp<<",\"C8_total\":"<<(sum_decomp/4)
 <<",\"C8_class_{1,4}\":"<<class14<<",\"C8_class_{2,3}\":"<<class23
 <<",\"provenance_word_dihedral_histogram\":[";{bool first=true;for(const auto&kv:word_decompositions){if(!first)cout<<",";first=false;cout<<"{\"canonical_word\":\""<<bitset<8>(kv.first)<<"\",\"cycles\":\""<<u128str(kv.second/4)<<"\"}";}}cout<<"]"; cout<<",\"joint_global_30x2_decompositions\":["; for(int w=0;w<30;++w){if(w)cout<<",";cout<<"[\""<<u128str(joint_global[w][0])<<"\",\""<<u128str(joint_global[w][1])<<"\"]";} cout<<"]"; cout<<",\"joint_global_30x2_cycles\":["; for(int w=0;w<30;++w){if(w)cout<<",";cout<<"[\""<<u128str(joint_global[w][0]/4)<<"\",\""<<u128str(joint_global[w][1]/4)<<"\"]";} cout<<"]"; cout<<",\"joint_by_component_cycles\":[";for(size_t ci=0;ci<component_joint.size();++ci){if(ci)cout<<",";const auto&cj=component_joint[ci];cout<<"{\"component_root\":"<<cj.root<<",\"matrix\":[";for(int w=0;w<30;++w){if(w)cout<<",";cout<<"[\""<<u128str(cj.cells[w][0])<<"\",\""<<u128str(cj.cells[w][1])<<"\"]";}cout<<"]}";}cout<<"]"
 <<",\"maximum_component_paths\":"<<max_paths<<",\"maximum_component_endpoint_pairs\":"<<max_pairs<<",\"maximum_component_candidate_joins\":"<<max_joins;
 cout<<",\"top_components_by_C8\":[";
 for(size_t i=0;i<top_hol.size();++i){const auto&t=top_hol[i];if(i)cout<<",";cout<<"{\"component_root\":"<<t.root<<",\"C8_total\":"<<t.c8<<",\"class_{1,4}\":"<<t.c14<<",\"class_{2,3}\":"<<t.c23<<",\"paths\":"<<t.paths<<",\"endpoint_pairs\":"<<t.pairs<<",\"candidate_joins\":"<<t.joins<<"}";}
 cout<<"],\"distribution_summary\":{\"components\":"<<ncomp<<",\"zero_C8_components\":"<<zero_components<<",\"top1_share_bp\":"<<bp(top1)<<",\"top4_share_bp\":"<<bp(top4)<<",\"top10_share_bp\":"<<bp(top10)<<",\"top1pct_share_bp\":"<<bp(top1p)<<",\"top5pct_share_bp\":"<<bp(top5p)<<",\"top10pct_share_bp\":"<<bp(top10p)<<",\"descending_q50\":"<<q50<<",\"descending_q90\":"<<q90<<",\"descending_q95\":"<<q95<<",\"descending_q99\":"<<q99<<"},\"full_distribution\":{\"distinct_C8_values\":"<<histogram.size()<<",\"histogram\":[";
 {bool first=true;for(const auto&kv:histogram){if(!first)cout<<",";first=false;cout<<"{\"C8_per_component\":"<<kv.first<<",\"component_count\":"<<kv.second<<"}";}}
 cout<<"],\"herfindahl_index_scaled_1e8\":"<<hhi_1e8<<",\"herfindahl_numerator\":\""<<u128str(sumsq)<<"\",\"herfindahl_denominator\":\""<<u128str((__uint128_t)total_c8*total_c8)<<"\",\"gini_numerator\":\""<<u128str(gnum)<<"\",\"gini_denominator\":\""<<u128str(gden)<<"\"},\"elapsed_ms\":"<<ms<<",\"peak_rss_KiB\":"<<ru.ru_maxrss<<",\"method\":\"Signature convolution over F5* with exact row, column and pair inclusion-exclusion; opposite endpoints removed before aggregation; all joins accumulated into the global 30x2 table; global marginals reconciled against AG; small joins checked against direct 30x2 enumeration.\",\"scope\":\"Exact componentwise weighted C8 holonomy census of the supplied labelled matrix; component concentration and quantiles for the supplied labelled matrix; not a topological invariant claim for the Borromean link.\"}\n";
}

// Stage 583-CZ.3-X: full histogram and exact concentration statistics.





// CI trigger: full component histogram, exact HHI and Gini certificate.
