#include <bits/stdc++.h>
using namespace std;
struct Rec{uint32_t a,b,c; bool operator<(Rec const&o)const{return tie(a,b,c)<tie(o.a,o.b,o.c);}};
static uint64_t inter(const vector<uint32_t>&a,const vector<uint32_t>&b){uint64_t n=0;size_t i=0,j=0;while(i<a.size()&&j<b.size()){if(a[i]==b[j])n++,i++,j++;else if(a[i]<b[j])i++;else j++;}return n;}
static uint64_t tri_inter(const vector<uint32_t>&a,const vector<uint32_t>&b,const vector<uint32_t>&c){uint64_t n=0;size_t i=0,j=0,k=0;while(i<a.size()&&j<b.size()&&k<c.size()){uint32_t x=max({a[i],b[j],c[k]});while(i<a.size()&&a[i]<x)i++;while(j<b.size()&&b[j]<x)j++;while(k<c.size()&&c[k]<x)k++;if(i<a.size()&&j<b.size()&&k<c.size()&&a[i]==x&&b[j]==x&&c[k]==x)n++,i++,j++,k++;}return n;}
struct Census{uint64_t triangles=0,cycles=0;map<uint64_t,uint64_t> by_component;};
static Census run(uint32_t baseN, vector<Rec>& rec,const vector<uint32_t>& component){
 sort(rec.begin(),rec.end());vector<pair<uint32_t,uint32_t>> keys;vector<vector<uint32_t>> common;vector<vector<uint32_t>> adj(baseN);
 for(size_t i=0;i<rec.size();){size_t j=i;vector<uint32_t> cs;while(j<rec.size()&&rec[j].a==rec[i].a&&rec[j].b==rec[i].b){cs.push_back(rec[j].c);j++;}uint32_t a=rec[i].a,b=rec[i].b;keys.push_back({a,b});common.push_back(move(cs));adj[a].push_back(b);adj[b].push_back(a);i=j;}
 for(auto&v:adj){sort(v.begin(),v.end());}
 Census out;uint32_t ncomp=0;for(auto x:component)if(x!=UINT32_MAX)ncomp=max(ncomp,x+1);vector<uint64_t> percomp(ncomp,0);
 for(uint32_t u=0;u<baseN;u++){auto const&nu=adj[u];for(size_t i=0;i<nu.size();i++){uint32_t v=nu[i];if(v<=u)continue;size_t uv=lower_bound(keys.begin(),keys.end(),make_pair(u,v))-keys.begin();for(size_t j=i+1;j<nu.size();j++){uint32_t w=nu[j];auto it=lower_bound(keys.begin(),keys.end(),make_pair(v,w));if(it==keys.end()||*it!=make_pair(v,w))continue;size_t vw=it-keys.begin(),uw=lower_bound(keys.begin(),keys.end(),make_pair(u,w))-keys.begin();auto&A=common[uv];auto&B=common[uw];auto&D=common[vw];uint64_t ab=inter(A,B),ad=inter(A,D),bd=inter(B,D),abd=tri_inter(A,B,D);uint64_t m=A.size(),n=B.size(),p=D.size();uint64_t inject=m*n*p-ab*p-ad*n-bd*m+2*abd;out.cycles+=inject;out.triangles++;percomp[component[u]]+=inject;}}}
 for(auto x:percomp){out.by_component[x]++;}
 return out;
}
int main(int argc,char**argv){
 if(argc<3){return 2;}
 ifstream in(argv[1]);if(!in){return 3;}const uint32_t R=1629156,C=791676,N=R+C;vector<vector<uint32_t>>rowcols(R),colrows(C);string s;uint64_t rows=0,nnz=0;
 while(getline(in,s)){auto p=s.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;while(p<s.size()&&s[p]!=']'){if(s[p]=='['){++p;while(p<s.size()&&(s[p]==' '||s[p]==','))++p;uint64_t col=0;while(p<s.size()&&isdigit((unsigned char)s[p]))col=col*10+(s[p++]-'0');while(p<s.size()&&s[p]!=',')++p;++p;while(p<s.size()&&isdigit((unsigned char)s[p]))++p;while(p<s.size()&&s[p]!=']')++p;++p;if(col>=C)return 5;rowcols[rows].push_back(col);colrows[col].push_back((uint32_t)rows);nnz++;}else ++p;}rows++;}
 if(rows!=R||nnz!=2984225){return 6;}
 vector<uint32_t>deg(N,0);for(uint32_t r=0;r<R;r++)for(auto c:rowcols[r])deg[r]++,deg[R+c]++;
 vector<uint32_t>comp(N,UINT32_MAX),q;uint32_t comps=0;for(uint32_t root=0;root<N;root++)if(comp[root]==UINT32_MAX&&deg[root]){q={root};comp[root]=comps;for(size_t h=0;h<q.size();h++){uint32_t x=q[h];if(x<R){for(auto c:rowcols[x]){uint32_t y=R+c;if(comp[y]==UINT32_MAX)comp[y]=comps,q.push_back(y);}}else{for(auto r:colrows[x-R])if(comp[r]==UINT32_MAX)comp[r]=comps,q.push_back(r);}}comps++;}
 vector<Rec>rr,cr;for(uint32_t c=0;c<C;c++){auto&v=colrows[c];for(size_t i=0;i<v.size();i++)for(size_t j=i+1;j<v.size();j++)rr.push_back({v[i],v[j],c});}
 for(uint32_t r=0;r<R;r++){auto&v=rowcols[r];for(size_t i=0;i<v.size();i++)for(size_t j=i+1;j<v.size();j++)cr.push_back({v[i],v[j],r});}
 vector<uint32_t>rc(R),cc(C);for(uint32_t i=0;i<R;i++)rc[i]=comp[i];for(uint32_t i=0;i<C;i++)cc[i]=comp[R+i];auto a=run(R,rr,rc);auto b=run(C,cr,cc);
 if(a.cycles!=b.cycles||a.by_component!=b.by_component)return 7;
 if(a.cycles!=1221937183ULL||comps!=40709)return 8;
 ofstream o(argv[2]);o<<"{\n\"stage\":\"583-CZ.2-six-cycle-census\",\n\"status\":\"passed\",\n\"rows\":"<<rows<<",\n\"columns\":"<<C<<",\n\"edges\":"<<nnz<<",\n\"nonisolated_components\":"<<comps<<",\n\"row_projection_triangles\":"<<a.triangles<<",\n\"column_projection_triangles\":"<<b.triangles<<",\n\"row_side_six_cycles\":"<<a.cycles<<",\n\"column_side_six_cycles\":"<<b.cycles<<",\n\"independent_counts_agree\":true,\n\"component_six_cycle_count_histogram\":{";bool first=true;for(auto[k,v]:a.by_component){if(!first)o<<",";first=false;o<<"\""<<k<<"\":"<<v;}o<<"},\n\"method\":\"For each base-side triple u<v<w forming a projection triangle, count injective assignments of three distinct shared opposite-side vertices by inclusion-exclusion. Both bipartite sides are enumerated independently.\",\n\"scope_limit\":\"Counts simple 6-cycles only in the unlabelled bipartite incidence graph; not coefficient-matrix nullity and not a knot invariant.\"\n}\n";
 cerr<<"row triangles="<<a.triangles<<" column triangles="<<b.triangles<<" six cycles="<<a.cycles<<" components="<<comps<<"\n";
}