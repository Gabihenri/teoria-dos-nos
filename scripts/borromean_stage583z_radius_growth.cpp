#include <bits/stdc++.h>
using namespace std;
using Word=vector<int>;
struct H { size_t operator()(string const& s) const noexcept { return hash<string>{}(s); } };
Word redcat(const Word&a,const Word&b){ Word o=a; for(int x:b){if(!o.empty()&&o.back()==-x)o.pop_back();else o.push_back(x);} return o; }
string enc(const Word&w){ string s; s.reserve(w.size()); for(int x:w)s.push_back(char(x+3)); return s; }
vector<Word> conjugators(int radius){
 vector<Word> out(1); const int A[]={1,-1,2,-2,3,-3};
 for(int n=1;n<=radius;n++){ long long total=1;for(int i=0;i<n;i++)total*=6;
  for(long long k=0;k<total;k++){long long q=k;Word w(n);for(int i=n-1;i>=0;i--){w[i]=A[q%6];q/=6;}
   bool ok=true;for(int i=1;i<n;i++)if(w[i]==-w[i-1])ok=false;if(ok)out.push_back(move(w));
  }
 } return out;
}
vector<string> cells_for(int radius){
 const vector<Word> R={{2,-3,-2,3,1,-3,2,3,-2,-1},{3,-1,-3,1,2,-1,3,1,-3,-2},{1,-2,-1,2,3,-2,1,2,-1,-3}};
 auto cs=conjugators(radius); vector<string> cells;
 for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){Word b=r;if(e<0){reverse(b.begin(),b.end());for(int&x:b)x=-x;}
  Word ci(c.rbegin(),c.rend());for(int&x:ci)x=-x;
  cells.push_back(enc(redcat(redcat(c,b),ci)));
 }
 return cells;
}
int main(){
 auto c2=cells_for(2),c3=cells_for(3);
 if(c2.size()!=222||c3.size()!=1122) return 2;
 unordered_set<string,H> d1;d1.reserve(c3.size()*2);d1.insert("");for(auto&s:c3)d1.insert(s);
 unordered_set<string,H> d2;d2.max_load_factor(0.70);d2.reserve(1500000);d2.insert("");
 for(auto&s:d1)d2.insert(s);
 for(auto&a:d1)for(auto&b:d1){ string z=a; // reduced concatenation
  for(unsigned char ch:b){int x=int(ch)-3;if(!z.empty()&&int((unsigned char)z.back())-3==-x)z.pop_back();else z.push_back(char(x+3));}
  d2.insert(move(z));
 }
 // Radius-two baseline must reproduce the previously certified dictionary.
 auto b2=cells_for(2);unordered_set<string,H> q2;q2.reserve(60000);q2.insert("");
 for(auto&s:b2)q2.insert(s);
 vector<string> v(q2.begin(),q2.end());for(auto&a:v)for(auto&b:v){string z=a;for(unsigned char ch:b){int x=int(ch)-3;if(!z.empty()&&int((unsigned char)z.back())-3==-x)z.pop_back();else z.push_back(char(x+3));}q2.insert(move(z));}
 if(q2.size()!=49279)return 3;
 unsigned long long rawD3=(unsigned long long)d2.size()*(unsigned long long)d1.size();
 cout<<"radius2_cells=222 radius2_D2=49279\n";
 cout<<"radius3_conjugators="<<conjugators(3).size()<<" radius3_cells="<<c3.size()<<"\n";
 cout<<"radius3_D1="<<d1.size()<<" radius3_D2_exact="<<d2.size()<<"\n";
 cout<<"D3_raw_pair_upper_bound="<<rawD3<<"\n";
 cout<<"D3_if_all_pairs_distinct_payload_bytes="<<rawD3*16ULL<<"\n";
 cout<<"D3_full_materialization=NOT_ATTEMPTED\n";
}
