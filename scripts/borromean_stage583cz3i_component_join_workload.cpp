#include <bits/stdc++.h>
using namespace std; using u64=uint64_t;
struct DSU{vector<uint32_t>p,s;DSU(uint32_t n):p(n),s(n,1){iota(p.begin(),p.end(),0);}uint32_t find(uint32_t x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}void join(uint32_t a,uint32_t b){a=find(a);b=find(b);if(a==b)return;if(s[a]<s[b])swap(a,b);p[b]=a;s[a]+=s[b];}};
int main(int argc,char**argv){
 if(argc!=2)return 2;
 constexpr uint32_t R=1629156,C=791676,N=R+C;
 constexpr u64 E=2984225,PATHS=188735227,PAIRS=41436748,JOINS=747421394;
 vector<vector<uint32_t>>rn(R),cn(C);DSU d(N);ifstream in(argv[1]);if(!in)return 3;
 string line;uint32_t row=0;u64 edges=0;
 while(getline(in,line)){auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C)return 5;while(p<line.size()&&line[p]!=',')++p;++p;while(p<line.size()&&isdigit((unsigned char)line[p]))++p;while(p<line.size()&&line[p]!=']')++p;++p;rn[row].push_back((uint32_t)c);cn[c].push_back(row);d.join(row,R+c);++edges;}else ++p;}++row;
 }
 if(row!=R||edges!=E)return 6;
 vector<uint32_t>rootR(R),rootC(C);vector<u64>compV(N),compE(N),compPaths(N),compPairs(N),compJoins(N);
 for(uint32_t r=0;r<R;++r)rootR[r]=d.find(r);
 for(uint32_t c=0;c<C;++c)rootC[c]=d.find(R+c);
 for(uint32_t v=0;v<N;++v)if(d.find(v)==v)compV[v]=d.s[v];
 for(uint32_t r=0;r<R;++r)for(auto c:rn[r])++compE[rootR[r]];
 vector<vector<uint32_t>>endpoints(C);vector<uint32_t>mark(R,0),touched;touched.reserve(200000);
 u64 paths=0,pairs=0;
 for(uint32_t c0=0;c0<C;++c0){touched.clear();for(auto rm:cn[c0])for(auto cm:rn[rm])if(cm!=c0)for(auto r0:cn[cm])if(r0!=rm){++paths;if(mark[r0]!=c0+1){mark[r0]=c0+1;touched.push_back(r0);}}
  sort(touched.begin(),touched.end());endpoints[c0]=move(touched);touched.clear();pairs+=endpoints[c0].size();compPairs[rootC[c0]]+=endpoints[c0].size();
 }
 if(paths!=PATHS||pairs!=PAIRS)return 7;
 u64 joins=0;
 for(uint32_t c1=0;c1<C;++c1){uint32_t root=rootC[c1];for(uint32_t r1:endpoints[c1])for(uint32_t c2:rn[r1])if(c2>c1)for(uint32_t r2:cn[c1])if(r2!=r1&&binary_search(endpoints[c2].begin(),endpoints[c2].end(),r2)){++joins;++compJoins[root];}}
 if(joins!=JOINS)return 8;
 vector<uint32_t>roots;for(uint32_t v=0;v<N;++v)if(compV[v])roots.push_back(v);
 sort(roots.begin(),roots.end(),[&](auto a,auto b){return compJoins[a]>compJoins[b];});
 cout<<"{\"stage\":\"583-CZ.3-I-component-join-workload\",\"status\":\"passed\","
 <<"\"rows\":"<<R<<",\"columns\":"<<C<<",\"edges\":"<<edges<<",\"simple_length3_paths\":"<<paths<<",\"distinct_endpoint_pairs\":"<<pairs<<",\"candidate_joins\":"<<joins<<",\"components_including_isolates\":"<<roots.size()<<",\"nonisolated_components\":"<<count_if(roots.begin(),roots.end(),[&](auto x){return compE[x]>0;})<<",\"top_components\":[";
 for(size_t i=0;i<min<size_t>(20,roots.size());++i){if(i)cout<<",";auto x=roots[i];cout<<"{\"vertices\":"<<compV[x]<<",\"edges\":"<<compE[x]<<",\"endpoint_pairs\":"<<compPairs[x]<<",\"candidate_joins\":"<<compJoins[x]<<"}";}
 cout<<"],\"method\":\"Union-find assigns every endpoint pair and candidate join to its connected component; candidate joins are recounted by the exact CZ.3-H predicate.\",\"scope\":\"Workload decomposition only; internal path disjointness not enforced; no C8 count.\"}\n";
}
