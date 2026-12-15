#include <algorithm>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
using Word=vector<int>;

string key(const Word& w){ string s; for(int x:w)s.push_back(char(x+3)); return s; }
Word red(const Word& a,const Word& b){ Word z=a; for(int x:b){if(!z.empty()&&z.back()==-x)z.pop_back();else z.push_back(x);} return z; }
Word inv(Word a){ reverse(a.begin(),a.end()); for(int&x:a)x=-x; return a; }

vector<Word> conjugators(int radius){
 vector<Word> out(1); const int A[]={1,-1,2,-2,3,-3};
 for(int n=1;n<=radius;n++){ long long N=1; for(int i=0;i<n;i++)N*=6;
  for(long long k=0;k<N;k++){long long q=k;Word w(n);for(int i=n-1;i>=0;i--){w[i]=A[q%6];q/=6;}
   bool ok=true;for(int i=1;i<n;i++)if(w[i]==-w[i-1])ok=false;if(ok)out.push_back(move(w));
  }
 } return out;
}
vector<Word> cells(){
 const vector<Word> R={{2,-3,-2,3,1,-3,2,3,-2,-1},{3,-1,-3,1,2,-1,3,1,-3,-2},{1,-2,-1,2,3,-2,1,2,-1,-3}};
 auto cs=conjugators(3);unordered_set<string> seen;vector<Word>C(1);seen.insert("");
 for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){Word b=r;if(e<0)b=inv(b);Word w=red(red(c,b),inv(c));if(seen.insert(key(w)).second)C.push_back(move(w));}
 return C;
}

// Exact test for w in C*C*C: w=a*b*c iff c=red((a*b)^-1*w) is in C.
bool member3(const Word&w,const vector<Word>&C,const unordered_set<string>&set,Word*wa=nullptr,Word*wb=nullptr,Word*wc=nullptr){
 for(const auto&a:C){Word ai=inv(a);(void)ai;for(const auto&b:C){Word ab=red(a,b);Word c=red(inv(ab),w);
  if(set.count(key(c))){if(wa)*wa=a;if(wb)*wb=b;if(wc)*wc=c;return true;}
 }} return false;
}
int main(){
 auto C=cells();if(C.size()!=1123){cerr<<"unexpected C size "<<C.size()<<"\n";return 2;}
 unordered_set<string>S;for(auto&w:C)S.insert(key(w));if(S.size()!=C.size())return 3;
 size_t tests=0;
 for(size_t i=1;i<C.size();i+=37){Word target=red(red(C[i],C[(i*7)%C.size()]),C[(i*13)%C.size()]);Word a,b,c;
  if(!member3(target,C,S,&a,&b,&c)||red(red(a,b),c)!=target)return 4;++tests;
 }
 Word impossible(49,1);if(member3(impossible,C,S))return 5;
 cout<<"conjugators=187\ncells_oriented=1122\nC_unique_with_identity="<<C.size()
 <<"\npositive_witness_tests="<<tests<<"\nnegative_length_bound_test=PASS"
 <<"\nqueries_per_target_upper_bound="<<C.size()*C.size()
 <<"\nsearch=exact_directed_C_times_C_lookup_C\n";
}
