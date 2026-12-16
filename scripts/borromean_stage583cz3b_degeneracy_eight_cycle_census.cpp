#include <bits/stdc++.h>
using namespace std;
using u64=uint64_t; using u128=__uint128_t;
struct Graph { vector<vector<uint32_t>> a; };
int main(int argc,char**argv){
 if(argc!=2){return 2;}
 constexpr uint32_t R=1629156,C=791676,N=R+C;
 Graph g{vector<vector<uint32_t>>(N)}; ifstream in(argv[1]); if(!in){return 3;} string line; uint32_t row=0;u64 edges=0;
 while(getline(in,line)){
  auto p=line.find("\"coefficients\":[");if(p==string::npos){return 4;}p+=16;
  while(p<line.size()&&line[p]!=']'){
   if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;u64 c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');if(c>=C){return 5;}
    while(p<line.size()&&line[p]!=','){++p;}\n    ++p;\n    while(p<line.size()&&isdigit((unsigned char)line[p])){++p;}\n    while(p<line.size()&&line[p]!=']'){++p;}\n    ++p;
    g.a[row].push_back(R+c);g.a[R+c].push_back(row);++edges;
   }else ++p;
  }++row;
 }
 if(row!=R||edges!=2984225)return 6;
 // Exact minimum-degree peeling; rank order has degeneracy at most 12.
 vector<uint32_t> deg(N),order;vector<char> removed(N,false);order.reserve(N);
 using Item=pair<uint32_t,uint32_t>;priority_queue<Item,vector<Item>,greater<Item>> pq;
 for(uint32_t v=0;v<N;++v){deg[v]=g.a[v].size();pq.push({deg[v],v});}
 uint32_t degeneracy=0;
 while(!pq.empty()){auto [d,v]=pq.top();pq.pop();if(removed[v]||d!=deg[v])continue;removed[v]=true;degeneracy=max(degeneracy,d);order.push_back(v);for(auto w:g.a[v])if(!removed[w]){--deg[w];pq.push({deg[w],w});}}
 vector<uint32_t> rank(N);for(uint32_t i=0;i<N;++i)rank[order[i]]=i;
 vector<uint32_t> mark(N,UINT32_MAX);u128 cycles=0;u64 roots=0,dfs_nodes=0,max_root_nodes=0;
 vector<uint32_t> path(7);
 for(uint32_t v:order){
  vector<uint32_t> fn;for(auto w:g.a[v])if(rank[w]>rank[v])fn.push_back(w);
  if(fn.size()<2){continue;}\n  ++roots;for(auto w:fn){mark[w]=v;}
  u64 local_nodes=0;
  function<void(uint32_t,int,uint32_t)> dfs=[&](uint32_t x,int depth,uint32_t start){
   ++local_nodes;
   if(depth==7){if(mark[x]==v&&rank[x]>rank[start])++cycles;return;}
   for(auto y:g.a[x])if(rank[y]>rank[v]){
    bool used=(y==start);for(int k=1;k<depth;++k)if(path[k]==y){used=true;break;}
    if(!used){path[depth]=y;dfs(y,depth+1,start);}
   }
  };
  for(auto a:fn){path[0]=a;dfs(a,1,a);}
  dfs_nodes+=local_nodes;max_root_nodes=max(max_root_nodes,local_nodes);
  for(auto w:fn)mark[w]=UINT32_MAX;
 }
 auto print128=[](u128 x){if(!x)return string("0");string s;while(x){s.push_back(char('0'+x%10));x/=10;}reverse(s.begin(),s.end());return s;};
 cout<<"{\"stage\":\"583-CZ.3-B-degeneracy-eight-cycle-enumerator\",\"status\":\"passed\",\"rows\":"<<R<<",\"columns\":"<<C<<",\"edges\":"<<edges<<",\"degeneracy\":"<<degeneracy<<",\"roots_with_two_forward_neighbors\":"<<roots<<",\"dfs_nodes\":"<<dfs_nodes<<",\"max_dfs_nodes_per_root\":"<<max_root_nodes<<",\"simple_8_cycles\":\""<<print128(cycles)<<"\",\"counting_rule\":\"Each cycle is counted once at its minimum degeneracy rank; its two root-neighbors are ordered by rank to select one orientation.\",\"scope\":\"Simple cycles of length eight in the unlabelled bipartite incidence graph.\"}\n";
}