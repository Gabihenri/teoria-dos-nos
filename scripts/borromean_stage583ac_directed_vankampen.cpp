#include <algorithm>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
using Word=vector<int>;
string key(const Word&w){string s;s.reserve(w.size());for(int x:w)s.push_back(char(x+3));return s;}
Word decode(const string&s){Word w;w.reserve(s.size());for(unsigned char x:s)w.push_back(int(x)-3);return w;}
Word red(const Word&a,const Word&b){Word z=a;z.reserve(a.size()+b.size());for(int x:b){if(!z.empty()&&z.back()==-x)z.pop_back();else z.push_back(x);}return z;}
Word inv(Word a){reverse(a.begin(),a.end());for(int&x:a)x=-x;return a;}
vector<Word> conjugators(int radius){vector<Word>o(1);const int A[]={1,-1,2,-2,3,-3};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;Word w(n);for(int i=n-1;i>=0;i--){w[i]=A[q%6];q/=6;}bool ok=1;for(int i=1;i<n;i++)if(w[i]==-w[i-1])ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<Word> cells(){const vector<Word>R={{2,-3,-2,3,1,-3,2,3,-2,-1},{3,-1,-3,1,2,-1,3,1,-3,-2},{1,-2,-1,2,3,-2,1,2,-1,-3}};auto cs=conjugators(3);unordered_set<string>seen;vector<Word>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){Word b=e>0?r:inv(r);Word w=red(red(c,b),inv(c));if(seen.insert(key(w)).second)C.push_back(move(w));}return C;}
unordered_set<string> buildD2(const vector<Word>&C){unordered_set<string>D;D.reserve(C.size()*C.size()*1.3);for(const auto&a:C)for(const auto&b:C)D.insert(key(red(a,b)));return D;}
bool prefix_length_possible(const Word&p,const Word&w,int maxlen){int need=max(0,(int(p.size())+int(w.size())-maxlen+1)/2);int j=0;while(j<(int)p.size()&&j<(int)w.size()&&p[p.size()-1-j]==w[j])++j;return j>=need;}
bool find_pair(const string&target,const vector<Word>&C,Word&A,Word&B){for(const auto&a:C)for(const auto&b:C)if(key(red(a,b))==target){A=a;B=b;return true;}return false;}
bool member4(const Word&w,const vector<Word>&C,const unordered_set<string>&D,vector<Word>&witness){
 for(const string&pk:D){Word p=decode(pk);if(!prefix_length_possible(p,w,32))continue;Word q=red(inv(p),w);if(q.size()>32)continue;string qk=key(q);if(D.find(qk)!=D.end()){
   Word a,b,c,d;if(!find_pair(pk,C,a,b)||!find_pair(qk,C,c,d))return false;
   if(red(red(red(a,b),c),d)!=w)return false;
   witness={move(a),move(b),move(c),move(d)};return true;
 }}return false;
}
void emit(const Word&w){cout<<" "<<w.size();for(int x:w)cout<<" "<<x;}
int main(){auto C=cells();if(C.size()!=1123){cerr<<"unexpected C size "<<C.size()<<"\n";return 2;}
 auto D=buildD2(C);if(D.empty())return 3;
 size_t selftests=0;
 for(size_t i=1;i<C.size();i+=37){Word target=red(red(red(C[i],C[(i*7)%C.size()]),C[(i*13)%C.size()]),C[(i*17)%C.size()]);vector<Word>W;if(!member4(target,C,D,W)||W.size()!=4)return 6;++selftests;}
 Word impossible(129,1);vector<Word>none;if(member4(impossible,C,D,none))return 7;
 int n;if(!(cin>>n))return 4;
 cout<<"META cells="<<C.size()<<" D2_raw="<<C.size()*C.size()<<" D2_unique="<<D.size()<<" max_cell_length=16\n";
 cout<<"SELFTEST positive_witnesses="<<selftests<<" negative_length_bound=PASS\n";
 for(int i=0;i<n;i++){int p,idx,r,L;cin>>p>>idx>>r>>L;Word w(L);for(int&x:w)cin>>x;vector<Word>W;bool yes=member4(w,C,D,W);cout<<"TARGET "<<i<<" pattern="<<p<<" candidate="<<idx<<" missing_relator="<<r<<" result="<<(yes?1:0);if(yes){if(W.size()!=4)return 5;for(auto&x:W)emit(x);}cout<<"\n";}
}
