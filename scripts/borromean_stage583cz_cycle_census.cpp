#include <bits/stdc++.h>
using namespace std;
struct Triple { uint32_t comp,a,b; bool operator<(const Triple&o)const{return tie(comp,a,b)<tie(o.comp,o.a,o.b);} };
static uint64_t count4(const vector<uint32_t>& adj,const vector<uint64_t>& off,const vector<uint32_t>& comp,uint32_t first,uint32_t last,uint32_t shift, vector<uint64_t>* bycomp=nullptr){
 vector<Triple> v; uint64_t totalpairs=0;
 for(uint32_t x=first;x<last;x++){
  uint64_t d=off[x+1]-off[x]; totalpairs+=d*(d-1)/2; uint32_t cp=comp[x];
  for(uint64_t i=off[x];i<off[x+1];i++)for(uint64_t j=i+1;j<off[x+1];j++){
   uint32_t a=adj[i]-shift,b=adj[j]-shift;if(a>b)swap(a,b);v.push_back({cp,a,b});
  }
 }
 sort(v.begin(),v.end()); uint64_t cycles=0,distinct=0,maxcommon=0;
 for(size_t i=0;i<v.size();){size_t j=i+1;while(j<v.size()&&v[j].comp==v[i].comp&&v[j].a==v[i].a&&v[j].b==v[i].b)j++;uint64_t m=j-i;if(m>=2){cycles+=m*(m-1)/2;if(bycomp)(*bycomp)[v[i].comp]+=m*(m-1)/2;}maxcommon=max(maxcommon,m);distinct++;i=j;}
 cerr<<"pair-side vertices="<<(last-first)<<" neighbor-pairs="<<totalpairs<<" distinct="<<distinct<<" max-common="<<maxcommon<<" cycles="<<cycles<<"\n";
 return cycles;
}
int main(int argc,char**argv){
 if(argc<3){cerr<<"usage equations.jsonl output.json\n";return 2;}
 ifstream in(argv[1]);if(!in){cerr<<"cannot open input\n";return 2;}
 const uint32_t R=1629156,C=791676,N=R+C;vector<uint32_t> U,V;U.reserve(2984225);V.reserve(2984225);string s;uint64_t rows=0,nnz=0;
 while(getline(in,s)){auto p=s.find("\"coefficients\":[");if(p==string::npos)return 3;p+=16;while(p<s.size()&&s[p]!=']'){if(s[p]=='['){++p;while(p<s.size()&&(s[p]==' '||s[p]==','))++p;uint64_t col=0;while(p<s.size()&&isdigit((unsigned char)s[p]))col=col*10+(s[p++]-'0');while(p<s.size()&&s[p]!=',')++p;++p;while(p<s.size()&&isdigit((unsigned char)s[p]))++p;while(p<s.size()&&s[p]!=']')++p;++p;if(col>=C)return 4;U.push_back((uint32_t)rows);V.push_back(R+(uint32_t)col);++nnz;}else ++p;}++rows;}
 if(rows!=R||nnz!=2984225){cerr<<"totals mismatch rows="<<rows<<" nnz="<<nnz<<"\n";return 5;}
 vector<uint32_t> deg(N,0);for(size_t i=0;i<U.size();i++){deg[U[i]]++;deg[V[i]]++;}
 vector<uint64_t> off(N+1,0);for(uint32_t i=0;i<N;i++)off[i+1]=off[i]+deg[i];vector<uint32_t> adj(2*nnz);vector<uint64_t> cur=off;for(size_t i=0;i<U.size();i++){adj[cur[U[i]]++]=V[i];adj[cur[V[i]]++]=U[i];}
 vector<uint32_t> comp(N,UINT32_MAX),q;uint64_t comps=0,isolated=0,beta=0,trees=0,unis=0,multis=0;
 for(uint32_t root=0;root<N;root++)if(comp[root]==UINT32_MAX){if(deg[root]==0){comp[root]=UINT32_MAX-1;isolated++;continue;}uint32_t id=(uint32_t)comps++;q.clear();q.push_back(root);comp[root]=id;uint64_t vc=0,ds=0;for(size_t h=0;h<q.size();h++){uint32_t x=q[h];vc++;ds+=deg[x];for(uint64_t k=off[x];k<off[x+1];k++){uint32_t y=adj[k];if(comp[y]==UINT32_MAX){comp[y]=id;q.push_back(y);}}}uint64_t b=ds/2-vc+1;beta+=b;if(b==0)trees++;else if(b==1)unis++;else multis++;}
 vector<uint64_t> cycles_by_comp(comps,0);uint64_t four_row=count4(adj,off,comp,0,R,R,&cycles_by_comp);uint64_t four_col=count4(adj,off,comp,R,N,0,nullptr);
 if(four_row!=four_col){cerr<<"independent 4-cycle counts disagree\n";return 6;}
 if(comps!=40709||isolated!=606732||beta!=1210834||trees!=19800||unis!=1505||multis!=19404){cerr<<"component invariants mismatch\n";return 7;}
 map<uint64_t,uint64_t> comp_cycle_hist;uint64_t comps_with_4=0;for(auto x:cycles_by_comp){comp_cycle_hist[x]++;if(x)comps_with_4++;}
 uint32_t rmax=0,cmax=0;uint64_t rsum=0,csum=0;for(uint32_t i=0;i<R;i++){rmax=max(rmax,deg[i]);rsum+=deg[i];}for(uint32_t i=0;i<C;i++){auto d=deg[R+i];cmax=max(cmax,d);csum+=d;}
 ofstream o(argv[2]);o<<"{\n\"stage\":\"583-CZ.1-incidence-cycle-census\",\n\"status\":\"passed\",\n\"field\":\"F5\",\n\"source_stage\":\"583-CC\",\n\"source_artifact_zip_sha256\":\"d067c3ee8067f671390cc287c6ea7bba95c0c43a8447356a26f772500640a426\",\n\"source_compressed_jsonl_sha256\":\"ee23e3e54046911524a7f18a9c228cbf11f96c408e3dd92d1d7cf178245f4215\",\n\"rows\":"<<rows<<",\n\"columns\":"<<C<<",\n\"edges\":"<<nnz<<",\n\"nonisolated_components\":"<<comps<<",\n\"isolated_vertices\":"<<isolated<<",\n\"cycle_rank_sum\":"<<beta<<",\n\"component_types\":{\"trees\":"<<trees<<",\"unicyclic\":"<<unis<<",\"multicyclic\":"<<multis<<"},\n\"degree_stats\":{\"row_max\":"<<rmax<<",\"column_max\":"<<cmax<<",\"row_degree_sum\":"<<rsum<<",\"column_degree_sum\":"<<csum<<"},\n\"four_cycle_census\":{\"row_side_count\":"<<four_row<<",\"column_side_count\":"<<four_col<<",\"independent_counts_agree\":true,\"components_with_four_cycles\":"<<comps_with_4<<",\"component_four_cycle_count_histogram\":{";
 bool first=true;for(auto [k,v]:comp_cycle_hist){if(!first)o<<",";first=false;o<<"\""<<k<<"\":"<<v;}o<<"}},\n\"scope_limit\":\"Exact 4-cycle census in the certified bipartite incidence graph. No cycles of length 6 or greater are counted in this substage; not the nullity of the coefficient matrix and not a knot invariant.\"\n}\n";
 cerr<<"rows="<<rows<<" nnz="<<nnz<<" comps="<<comps<<" isolated="<<isolated<<" beta="<<beta<<" 4cycles="<<four_row<<"\n";
}
