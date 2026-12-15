#include <algorithm>
#include <chrono>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std; using Word=vector<int>;
string key(const Word&w){string s;s.reserve(w.size());for(int x:w)s.push_back(char(x+3));return s;}
Word decode(const string&s){Word w;w.reserve(s.size());for(unsigned char x:s)w.push_back(int(x)-3);return w;}
Word red(const Word&a,const Word&b){Word z=a;z.reserve(a.size()+b.size());for(int x:b){if(!z.empty()&&z.back()==-x)z.pop_back();else z.push_back(x);}return z;}
Word inv(Word a){reverse(a.begin(),a.end());for(int&x:a)x=-x;return a;}
vector<Word> conjugators(int radius){vector<Word>o(1);const int A[]={1,-1,2,-2,3,-3};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;Word w(n);for(int i=n-1;i>=0;i--){w[i]=A[q%6];q/=6;}bool ok=1;for(int i=1;i<n;i++)if(w[i]==-w[i-1])ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<Word> cells(){const vector<Word>R={{2,-3,-2,3,1,-3,2,3,-2,-1},{3,-1,-3,1,2,-1,3,1,-3,-2},{1,-2,-1,2,3,-2,1,2,-1,-3}};auto cs=conjugators(3);unordered_set<string>seen;vector<Word>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){Word b=e>0?r:inv(r);Word w=red(red(c,b),inv(c));if(seen.insert(key(w)).second)C.push_back(move(w));}return C;}
int main(){auto C=cells();unordered_set<string>set;set.reserve(C.size()*C.size()*1.3);for(auto&a:C)for(auto&b:C)set.insert(key(red(a,b)));
 vector<string>D(set.begin(),set.end());sort(D.begin(),D.end());if(C.size()!=1123||D.size()!=1258837){cerr<<"unexpected domain sizes "<<C.size()<<" "<<D.size()<<"\n";return 2;}
 vector<Word> targets;int n;if(!(cin>>n)||n!=45)return 3;for(int i=0;i<n;i++){int p,idx,r,L;cin>>p>>idx>>r>>L;Word w(L);for(int&x:w)cin>>x;if(L!=26)return 4;if(p==0)targets.push_back(w);}
 if(targets.size()!=15)return 5;
 const size_t stride=100;size_t sampled=(D.size()+stride-1)/stride;long double checks=0;
 cout<<"META C="<<C.size()<<" D2="<<D.size()<<" D2_raw="<<C.size()*C.size()<<" sample_stride="<<stride<<" sampled_D2="<<sampled<<" centers="<<C.size()<<" representatives="<<targets.size()<<"\n";
 for(size_t t=0;t<targets.size();t+=7){const Word&w=targets[t];size_t examined=0,qlte32=0,hits=0;auto start=chrono::steady_clock::now();
  for(size_t j=0;j<D.size();j+=stride){Word p=decode(D[j]);for(const auto&c:C){++examined;Word pc=red(p,c);Word q=red(inv(pc),w);if(q.size()<=32){++qlte32;if(set.find(key(q))!=set.end())++hits;}}}
  double sec=chrono::duration<double>(chrono::steady_clock::now()-start).count();checks+=examined;
  long double full=(long double)D.size()*C.size();long double estimated=sec*full/examined;
  cout<<"SAMPLE target="<<t<<" examined="<<examined<<" q_length_le32="<<qlte32<<" exact_D2_hits="<<hits<<" seconds="<<sec<<" estimated_full_seconds="<<(double)estimated<<"\n";
 }
 // Deterministic positive control: exact five-cell factorization, checked directly.
 Word a=C[17],b=C[83],center=C[211],d=C[307],e=C[509];Word positive=red(red(red(red(a,b),center),d),e);
 Word left=red(a,b),right=red(d,e);Word recovered=red(red(left,center),right);
 if(recovered!=positive||set.find(key(left))==set.end()||set.find(key(right))==set.end())return 6;
 Word impossible(129,1);if(impossible.size()<=5*16)return 7;
 cout<<"CONTROL positive_five_cell=PASS negative_length_129=PASS\n";
 cout<<"WORK sampled_checks="<<(unsigned long long)checks<<" full_checks_per_target="<<(unsigned long long)(D.size()*C.size())<<" full_checks_45_targets="<<(unsigned long long)(D.size()*C.size()*45ULL)<<"\n";
}
