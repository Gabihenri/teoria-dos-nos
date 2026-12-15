#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
// Alphabet 0..2,4..6; inverse(x)=6-x; separators 7 and 8 are index-only.
string redstr(const string&a,const string&b){string z=a;z.reserve(a.size()+b.size());for(unsigned char x:b){if(!z.empty()&&static_cast<unsigned char>(z.back())==6-x)z.pop_back();else z.push_back(char(x));}return z;}
string invstr(const string&a){string z;z.reserve(a.size());for(auto i=a.rbegin();i!=a.rend();++i)z.push_back(char(6-static_cast<unsigned char>(*i)));return z;}
vector<string> conjugators(int radius){vector<string>o(1);const int A[]={0,1,2,4,5,6};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;string w(n,' ');for(int i=n-1;i>=0;i--){w[i]=char(A[q%6]);q/=6;}bool ok=1;for(int i=1;i<n;i++)if(static_cast<unsigned char>(w[i])==6-static_cast<unsigned char>(w[i-1]))ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<string> cells(){const vector<string>R={string({5,0,1,6,4,0,5,6,1,2}),string({6,2,0,4,5,2,6,4,0,1}),string({4,1,2,5,6,1,4,5,2,0})};auto cs=conjugators(3);unordered_set<string>seen;vector<string>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){string b=r;if(e<0)b=invstr(r);string w=redstr(redstr(c,b),invstr(c));if(seen.insert(w).second)C.push_back(move(w));}return C;}
int lcp(const string&a,const string&b){int i=0;while(i<(int)a.size()&&i<(int)b.size()&&a[i]==b[i])++i;return i;}
string key(int l,const string&pre,int h,const string&hp,int next){string k;k.reserve(4+pre.size()+hp.size());k.push_back(char(l));k+=pre;k.push_back(char(7));k.push_back(char(h));k+=hp;k.push_back(char(7));k.push_back(char(next));return k;}
int cancellations(const string&p,const string&r){int l=0;while(l<(int)p.size()&&l<(int)r.size()&&static_cast<unsigned char>(p[p.size()-1-l])==6-static_cast<unsigned char>(r[l]))++l;return l;}
bool short_complement(const string&p,const string&r,const string&w){string s=redstr(p,r);int m=lcp(invstr(s),w);return (int)s.size()+(int)w.size()-2*m<=32;}
int main(){auto C=cells();unordered_set<string>all;all.reserve(1600000);for(auto&a:C)for(auto&b:C)all.insert(redstr(a,b));vector<string>D(all.begin(),all.end());sort(D.begin(),D.end());if(C.size()!=1123||D.size()!=1258837)return 2;const size_t N=2500,NP=16;D.resize(N);int nt;if(!(cin>>nt)||nt!=3)return 3;vector<string>W;for(int t=0;t<nt;t++){int pat,idx,miss,L;cin>>pat>>idx>>miss>>L;string w;for(int i=0,x;i<L;i++){cin>>x;w.push_back(char(x+3));}W.push_back(w);}
unordered_map<string,vector<int>> index;index.reserve(N*500);
for(int id=0;id<(int)D.size();id++){const string&r=D[id];for(int l=0;l<=(int)r.size();l++){string pre=r.substr(0,l),tail=invstr(r.substr(l));int maxh=min(26,(int)tail.size());for(int h=0;h<=maxh;h++){string hp=tail.substr(0,h);if(h<(int)tail.size())index[key(l,pre,h,hp,(unsigned char)tail[h])].push_back(id);else index[key(l,pre,h,hp,8)].push_back(id);}}}
cout<<"META C="<<C.size()<<" D2_full=1258837 D2_indexed="<<N<<" sampled_p="<<NP<<" targets="<<nt<<" index_keys="<<index.size()<<"\n";
for(int t=0;t<nt;t++){uint64_t brutePairs=0,bruteCandidates=0,indexCandidates=0,queryHits=0;auto st=chrono::steady_clock::now();for(size_t pi=0;pi<NP;pi++){size_t pidx=pi*(N-1)/(NP-1);const string&p=D[pidx];unordered_set<int>brute,found;for(int rid=0;rid<(int)D.size();rid++){++brutePairs;if(short_complement(p,D[rid],W[t]))brute.insert(rid);}
for(int l=0;l<=(int)p.size();l++){string pre=invstr(p.substr((int)p.size()-l)); // required prefix of r to cancel p's final l letters
for(int h=0;h<=26;h++){string hp=W[t].substr(0,h);if(h<(int)W[t].size()){for(int nx=0;nx<=6;nx++)if(nx!=(unsigned char)W[t][h]){auto it=index.find(key(l,pre,h,hp,nx));if(it!=index.end())for(int id:it->second){++queryHits;if(cancellations(p,D[id])==l&&short_complement(p,D[id],W[t]))found.insert(id);}}auto it=index.find(key(l,pre,h,hp,8));if(it!=index.end())for(int id:it->second){++queryHits;if(cancellations(p,D[id])==l&&short_complement(p,D[id],W[t]))found.insert(id);}}
else{for(int nx=0;nx<=6;nx++){auto it=index.find(key(l,pre,h,hp,nx));if(it!=index.end())for(int id:it->second){++queryHits;if(cancellations(p,D[id])==l&&short_complement(p,D[id],W[t]))found.insert(id);}}auto it=index.find(key(l,pre,h,hp,8));if(it!=index.end())for(int id:it->second){++queryHits;if(cancellations(p,D[id])==l&&short_complement(p,D[id],W[t]))found.insert(id);}}}}
if(found!=brute){cerr<<"MISMATCH target="<<t<<" p="<<pi<<" brute="<<brute.size()<<" indexed="<<found.size()<<"\n";return 4;}bruteCandidates+=brute.size();indexCandidates+=found.size();}
double sec=chrono::duration<double>(chrono::steady_clock::now()-st).count();cout<<"TARGET "<<t<<" brute_pairs="<<brutePairs<<" brute_candidates="<<bruteCandidates<<" indexed_candidates="<<indexCandidates<<" index_bucket_hits="<<queryHits<<" seconds="<<sec<<" exact_match=yes\n";}
}
