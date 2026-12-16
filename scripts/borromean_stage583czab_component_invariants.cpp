#include <bits/stdc++.h>
// Independent reproduction run: same audited input and exact census assertions.
using namespace std;
static constexpr uint32_t R=1629156,C=791676,N=R+C,CMASK=(1u<<20)-1;
static constexpr uint64_t E=2984225;
struct DSU {
 vector<uint32_t> p,s;
 DSU():p(N),s(N,1){iota(p.begin(),p.end(),0);}
 uint32_t f(uint32_t x){while(p[x]!=x){p[x]=p[p[x]];x=p[x];}return x;}
 void j(uint32_t a,uint32_t b){a=f(a);b=f(b);if(a==b)return;if(s[a]<s[b])swap(a,b);p[b]=a;s[a]+=s[b];}
};
struct Inv {
 uint64_t rows=0,cols=0,edges=0;
 map<uint32_t,uint64_t> rd,cd;
 array<uint64_t,5> coeff{};
};
static void emit_hist(const map<uint32_t,uint64_t>&m){cout<<"[";bool f=true;for(auto [k,v]:m){if(!f)cout<<",";f=false;cout<<"["<<k<<","<<v<<"]";}cout<<"]";}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 DSU d; vector<uint32_t> dr(R),dc(C); vector<array<uint64_t,5>> wr(R),wc(C);
 ifstream in(argv[1]);if(!in)return 3;string line;uint32_t row=0;uint64_t edges=0;
 while(getline(in,line)){
  auto p=line.find("\"coefficients\":[");if(p==string::npos)return 4;p+=16;
  while(p<line.size()&&line[p]!=']'){
   if(line[p]=='['){++p;while(p<line.size()&&(line[p]==' '||line[p]==','))++p;
    uint64_t c=0;while(p<line.size()&&isdigit((unsigned char)line[p]))c=c*10+(line[p++]-'0');
    if(c>=C)return 5;while(p<line.size()&&line[p]!=',')++p;++p;
    uint64_t v=0;while(p<line.size()&&isdigit((unsigned char)line[p]))v=v*10+(line[p++]-'0');
    if(v<1||v>4)return 6;while(p<line.size()&&line[p]!=']')++p;++p;
    ++dr[row];++dc[c];++wr[row][v];++wc[c][v];d.j(row,R+(uint32_t)c);++edges;
   }else ++p;
  }
  ++row;
 }
 if(row!=R||edges!=E){cerr<<"input mismatch "<<row<<" "<<edges<<"\n";return 7;}
 map<uint32_t,Inv> inv;
 for(uint32_t r=0;r<R;++r)if(dr[r]){auto &x=inv[d.f(r)];++x.rows;++x.rd[dr[r]];for(int k=1;k<=4;++k)x.coeff[k]+=wr[r][k];}
 for(uint32_t c=0;c<C;++c)if(dc[c]){auto &x=inv[d.f(R+c)];++x.cols;++x.cd[dc[c]];}
 uint64_t total=0;
 cout<<"{\"stage\":\"583-CZ.3-AB-component-invariants\",\"status\":\"passed\",\"components\":"<<inv.size()<<",\"edge_total\":"<<edges<<",\"components_data\":[";
 bool first=true;
 for(auto &[root,x]:inv){
  x.edges=accumulate(x.coeff.begin(),x.coeff.end(),uint64_t(0));total+=x.edges;
  if(!first)cout<<",";first=false;
  cout<<"{\"root\":"<<root<<",\"rows\":"<<x.rows<<",\"columns\":"<<x.cols<<",\"edges\":"<<x.edges<<",\"row_degree_histogram\":";
  emit_hist(x.rd);cout<<",\"column_degree_histogram\":";emit_hist(x.cd);
  cout<<",\"coefficient_histogram\":["<<x.coeff[1]<<","<<x.coeff[2]<<","<<x.coeff[3]<<","<<x.coeff[4]<<"]}";
 }
 cout<<"]}\n";
 if(total!=edges)return 8;
}
