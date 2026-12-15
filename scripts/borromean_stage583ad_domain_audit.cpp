#include <algorithm>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std; using Word=vector<int>;
string key(const Word&w){string s;for(int x:w)s.push_back(char(x+3));return s;}
Word red(const Word&a,const Word&b){Word z=a;for(int x:b){if(!z.empty()&&z.back()==-x)z.pop_back();else z.push_back(x);}return z;}
Word inv(Word a){reverse(a.begin(),a.end());for(int&x:a)x=-x;return a;}
vector<Word> conjugators(int radius){vector<Word>o(1);const int A[]={1,-1,2,-2,3,-3};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;Word w(n);for(int i=n-1;i>=0;i--){w[i]=A[q%6];q/=6;}bool ok=1;for(int i=1;i<n;i++)if(w[i]==-w[i-1])ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<Word> cells(int radius){const vector<Word>R={{2,-3,-2,3,1,-3,2,3,-2,-1},{3,-1,-3,1,2,-1,3,1,-3,-2},{1,-2,-1,2,3,-2,1,2,-1,-3}};auto cs=conjugators(radius);unordered_set<string>seen;vector<Word>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){Word b=e>0?r:inv(r);Word w=red(red(c,b),inv(c));if(seen.insert(key(w)).second)C.push_back(move(w));}return C;}
bool dfs(const vector<Word>&v,vector<int>&path,Word&joined){if(path.size()==6){joined.clear();for(int i:path)joined=red(joined,v[i]);return joined.size()>64;}for(int i=1;i<(int)v.size();i++){if(v[i].size()!=14)continue;if(!path.empty()&&v[path.back()].back()==-v[i].front())continue;path.push_back(i);if(dfs(v,path,joined))return true;path.pop_back();}return false;}
void outword(const Word&w){cout<<w.size();for(int x:w)cout<<" "<<x;}
int main(){auto C2=cells(2),C3=cells(3);unordered_set<string>S3;for(auto&w:C3)S3.insert(key(w));size_t missing=0;for(auto&w:C2)if(!S3.count(key(w)))++missing;
 size_t m2=0,m3=0;for(auto&w:C2)m2=max(m2,w.size());for(auto&w:C3)m3=max(m3,w.size());
 cout<<"META C2="<<C2.size()<<" C3="<<C3.size()<<" C2_nonidentity="<<C2.size()-1<<" C3_nonidentity="<<C3.size()-1<<" C2_subset_C3="<<(missing==0)<<" max_C2="<<m2<<" max_C3=";
 size_t m2=0,m3=0;for(auto&w:C2)m2=max(m2,w.size());for(auto&w:C3)m3=max(m3,w.size());cout<<m3<<"\n";
 vector<int>path;Word joined;if(!dfs(C2,path,joined)){cerr<<"no six-cell length witness found\n";return 2;}
 cout<<"WITNESS cells=6 reduced_length="<<joined.size()<<" words="<<path.size()<<"\n";
 for(int i:path){outword(C2[i]);cout<<"\n";}cout<<"JOINED ";outword(joined);cout<<"\n";
 if(m2>14||m3>16||C2.size()!=223||C3.size()!=1123||missing)return 3;
}
