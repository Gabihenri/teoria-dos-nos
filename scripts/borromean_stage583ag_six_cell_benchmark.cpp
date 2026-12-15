#include <algorithm>
#include <chrono>
#include <cstdint>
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
bool complement(const string&p,const string&r,const string&w,string&q){char b[80];int m=0;for(unsigned char x:p)b[m++]=char(x);for(unsigned char x:r){if(m&&static_cast<unsigned char>(b[m-1])==6-x)--m;else b[m++]=char(x);}int k=0,n=w.size();while(k<m&&k<n&&char(6-static_cast<unsigned char>(b[m-1-k]))==w[k])++k;int len=m+n-2*k;if(len>32)return false;q.clear();q.reserve(len);for(int i=m-1-k;i>=0;--i)q.push_back(char(6-static_cast<unsigned char>(b[i])));for(int i=k;i<n;++i)q.push_back(w[i]);return true;}
int main(){auto C=cells();unordered_set<string> ds;ds.reserve(1600000);for(auto&a:C)for(auto&b:C)ds.insert(key(red(a,b)));vector<string>D(ds.begin(),ds.end());sort(D.begin(),D.end());if(C.size()!=1123||D.size()!=1258837)return 2;
int n;if(!(cin>>n)||n!=3)return 3;vector<string>W;for(int t=0;t<n;t++){int pat,idx,miss,L;cin>>pat>>idx>>miss>>L;Word w(L);for(int&x:w)cin>>x;W.push_back(key(w));}
const size_t sample=32;cout<<"META C="<<C.size()<<" D2="<<D.size()<<" sampled_p="<<sample<<" r_per_p="<<D.size()<<" targets="<<n<<"\n";
uint64_t total=(uint64_t)D.size()*D.size(),samplechecks=sample*D.size();
for(int t=0;t<n;t++){uint64_t checks=0,shortq=0,hits=0;auto st=chrono::steady_clock::now();for(size_t s=0;s<sample;s++){size_t pi=(s*(D.size()-1))/(sample-1);const string&p=D[pi];for(const string&r:D){++checks;string q;if(!complement(p,r,W[t],q))continue;++shortq;if(ds.find(q)!=ds.end())++hits;}}double sec=chrono::duration<double>(chrono::steady_clock::now()-st).count();cout<<"TARGET "<<t<<" sampled_checks="<<checks<<" complements_len_le_32="<<shortq<<" D2_hits="<<hits<<" seconds="<<sec<<"\n";}
cout<<"WORK full_pairs_per_target="<<total<<" sampled_pairs_per_target="<<samplechecks<<"\n";
}
