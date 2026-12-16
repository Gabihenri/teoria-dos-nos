#include <bits/stdc++.h>
using namespace std;
struct Stats { uint64_t directed_simple_length4=0; uint32_t max_degree=0; uint64_t max_center_paths=0; };
static Stats measure(const vector<vector<uint32_t>>& adj) {
 Stats s;
 for(uint32_t v=0;v<adj.size();++v){
  const auto& n=adj[v]; s.max_degree=max<uint32_t>(s.max_degree,n.size()); uint64_t local=0;
  for(uint32_t x:n) for(uint32_t y:n) if(x!=y){
   const auto& a=adj[x]; const auto& b=adj[y]; uint64_t common=0; size_t i=0,j=0;
   while(i<a.size()&&j<b.size()){
    if(a[i]==v){++i;continue;} if(b[j]==v){++j;continue;}
    if(a[i]==b[j]){++common;++i;++j;} else if(a[i]<b[j])++i; else ++j;
   }
   local+=(uint64_t)(a.size()-1)*(b.size()-1)-common;
  }
  s.directed_simple_length4+=local; s.max_center_paths=max(s.max_center_paths,local);
 }
 return s;
}
int main(int argc,char**argv){
 if(argc!=2){return 2;}\n ifstream in(argv[1]); if(!in){return 3;}
 constexpr uint32_t R=1629156,C=791676,N=R+C; vector<vector<uint32_t>> adj(N); string line; uint64_t rows=0,edges=0;
 while(getline(in,line)){
  auto p=line.find("\"coefficients\":["); if(p==string::npos){return 4;}\n  p+=16;
  while(p<line.size()&&line[p]!=']'){
   if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;uint64_t c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C)return 5;
    while(p<line.size()&&line[p]!=','){++p;}\n    ++p; while(p<line.size()&&isdigit((unsigned char)line[p])){++p;} while(p<line.size()&&line[p]!=']'){++p;} ++p;
    adj[rows].push_back(R+c);adj[R+c].push_back((uint32_t)rows);++edges;
   }else ++p;
  }++rows;
 }
 if(rows!=R||edges!=2984225)return 6;
 auto left=vector<vector<uint32_t>>(adj.begin(),adj.begin()+R);
 auto right=vector<vector<uint32_t>>(adj.begin()+R,adj.end());
 auto a=measure(left),b=measure(right);
 if(a.directed_simple_length4!=2386965691ULL||b.directed_simple_length4!=2386965691ULL||a.max_degree!=56||b.max_degree!=40)return 7;
 cout<<"{\n\"stage\":\"583-CZ.3-A-length4-path-feasibility\",\n\"status\":\"passed\",\n\"rows\":"<<rows<<",\n\"columns\":"<<C<<",\n\"edges\":"<<edges<<",\n\"row_side_directed_simple_length4_paths\":"<<a.directed_simple_length4<<",\n\"column_side_directed_simple_length4_paths\":"<<b.directed_simple_length4<<",\n\"undirected_simple_length4_paths_per_side\":"<<a.directed_simple_length4/2<<",\n\"row_side_max_degree\":"<<a.max_degree<<",\n\"column_side_max_degree\":"<<b.max_degree<<",\n\"row_side_max_paths_at_one_center\":"<<a.max_center_paths<<",\n\"column_side_max_paths_at_one_center\":"<<b.max_center_paths<<",\n\"two_sides_agree\":true,\n\"eight_cycle_count\":null,\n\"interpretation\":\"A simple 8-cycle can be represented by pairs of internally vertex-disjoint simple length-4 paths between opposite vertices on one bipartition side. This feasibility census counts candidate paths, not cycles; it demonstrates that naive path-pair materialization is impractical.\",\n\"method\":\"For each center v and ordered distinct neighbors x,y, count (deg(x)-1)(deg(y)-1) endpoint pairs and subtract common endpoints in N(x)\\{v} intersect N(y)\\{v}, enforcing a simple length-4 path.\",\n\"scope_limit\":\"No simple 8-cycle total is asserted in this stage.\"\n}\n";
 cerr<<"row paths="<<a.directed_simple_length4<<" col paths="<<b.directed_simple_length4<<" max degrees="<<a.max_degree<<","<<b.max_degree<<"\n";
}