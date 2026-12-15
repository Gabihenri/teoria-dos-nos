#include <algorithm>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
using Word=vector<int>;
string key(const Word&w){string s;s.reserve(w.size());for(int x:w)s.push_back(char(x+3));return s;}
Word red(const Word&a,const Word&b){Word z=a;z.reserve(a.size()+b.size());for(int x:b){if(!z.empty()&&z.back()==-x)z.pop_back();else z.push_back(x);}return z;}
Word inv(Word a){reverse(a.begin(),a.end());for(int&x:a)x=-x;return a;}
vector<Word> conjugators(int radius){vector<Word>o(1);const int A[]={1,-1,2,-2,3,-3};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;Word w(n);for(int i=n-1;i>=0;i--){w[i]=A[q%6];q/=6;}bool ok=1;for(int i=1;i<n;i++)if(w[i]==-w[i-1])ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<Word> cells(){const vector<Word>R={{2,-3,-2,3,1,-3,2,3,-2,-1},{3,-1,-3,1,2,-1,3,1,-3,-2},{1,-2,-1,2,3,-2,1,2,-1,-3}};auto cs=conjugators(3);unordered_set<string>seen;vector<Word>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){Word b=e>0?r:inv(r);Word w=red(red(c,b),inv(c));if(seen.insert(key(w)).second)C.push_back(move(w));}return C;}
bool member3(const Word&w,const vector<Word>&C,const unordered_set<string>&S,Word&A,Word&B,Word&D){
 const int maxlen=16;const int nw=(int)w.size();
 for(const auto&a:C)for(const auto&b:C){Word ab=red(a,b);int L=(int)ab.size();int need=max(0,(L+nw-maxlen+1)/2);int lim=min(L,nw),j=0;while(j<lim&&ab[j]==w[j])++j;if(j<need)continue;
  Word c=red(inv(ab),w);if(c.size()<=maxlen&&S.count(key(c))){A=a;B=b;D=move(c);return true;}
 }return false;
}
void emit(const Word&w){cout<<" "<<w.size();for(int x:w)cout<<" "<<x;}
int main(){auto C=cells();if(C.size()!=1123){cerr<<"unexpected C size "<<C.size()<<"\n";return 2;}unordered_set<string>S;for(auto&w:C)S.insert(key(w));if(S.size()!=C.size())return 3;
 size_t selftests=0;
 for(size_t i=1;i<C.size();i+=37){Word target=red(red(C[i],C[(i*7)%C.size()]),C[(i*13)%C.size()]);Word a,b,c;if(!member3(target,C,S,a,b,c)||red(red(a,b),c)!=target)return 6;++selftests;}
 Word impossible(49,1);Word ta,tb,tc;if(member3(impossible,C,S,ta,tb,tc))return 7;
 int n;if(!(cin>>n))return 4;cout<<"META cells="<<C.size()<<" max_cell_length=16\n";
 cout<<"SELFTEST positive_witnesses="<<selftests<<" negative_length_bound=PASS\n";
 for(int i=0;i<n;i++){int p,idx,r,L;cin>>p>>idx>>r>>L;Word w(L);for(int&x:w)cin>>x;Word a,b,c;bool yes=member3(w,C,S,a,b,c);cout<<"TARGET "<<i<<" pattern="<<p<<" candidate="<<idx<<" missing_relator="<<r<<" result="<<(yes?1:0);if(yes){emit(a);emit(b);emit(c);if(red(red(a,b),c)!=w)return 5;}cout<<"\n";}
}
