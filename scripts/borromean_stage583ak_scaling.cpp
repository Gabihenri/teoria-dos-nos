#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
string redstr(const string&a,const string&b){string z=a;z.reserve(a.size()+b.size());for(unsigned char x:b){if(!z.empty()&&static_cast<unsigned char>(z.back())==6-x)z.pop_back();else z.push_back(char(x));}return z;}
string invstr(const string&a){string z;z.reserve(a.size());for(auto i=a.rbegin();i!=a.rend();++i)z.push_back(char(6-static_cast<unsigned char>(*i)));return z;}
vector<string> conjugators(int radius){vector<string>o(1);const int A[]={0,1,2,4,5,6};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;string w(n,' ');for(int i=n-1;i>=0;i--){w[i]=char(A[q%6]);q/=6;}bool ok=1;for(int i=1;i<n;i++)if(static_cast<unsigned char>(w[i])==6-static_cast<unsigned char>(w[i-1]))ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<string> cells(){const vector<string>R={string({5,0,1,6,4,0,5,6,1,2}),string({6,2,0,4,5,2,6,4,0,1}),string({4,1,2,5,6,1,4,5,2,0})};auto cs=conjugators(3);unordered_set<string>seen;vector<string>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){string b=r;if(e<0)b=invstr(r);string w=redstr(redstr(c,b),invstr(c));if(seen.insert(w).second)C.push_back(move(w));}return C;}
string makekey(int l,const string&pre,int h,const string&hp,int nx){string k;k.reserve(4+pre.size()+hp.size());k.push_back(char(l));k+=pre;k.push_back(char(7));k.push_back(char(h));k+=hp;k.push_back(char(7));k.push_back(char(nx));return k;}
struct Rec{string key;uint32_t id;bool operator<(const Rec&o)const{return key<o.key||(key==o.key&&id<o.id);}};
int main(){auto C=cells();unordered_set<string>all;all.reserve(1600000);for(auto&a:C)for(auto&b:C)all.insert(redstr(a,b));vector<string>D(all.begin(),all.end());sort(D.begin(),D.end());if(C.size()!=1123||D.size()!=1258837)return 2;
cout<<"META C="<<C.size()<<" D2="<<D.size()<<" representation=sorted_binary_key_records\n";
for(int N:{5000,10000,25000,50000}){vector<Rec>v;v.reserve((size_t)N*350);auto st=chrono::steady_clock::now();uint64_t raw=0;for(int id=0;id<N;id++){const string&r=D[id];for(int l=0;l<=(int)r.size();l++){string pre=r.substr(0,l),tail=invstr(r.substr(l));int mh=min(26,(int)tail.size());for(int h=0;h<=mh;h++){string hp=tail.substr(0,h);int nx=h<(int)tail.size()?(unsigned char)tail[h]:8;string k=makekey(l,pre,h,hp,nx);raw+=k.size()+sizeof(uint32_t);v.push_back({move(k),(uint32_t)id});}}}uint64_t records=v.size();sort(v.begin(),v.end());uint64_t unique=0,maxbucket=0;vector<uint32_t>sizes;sizes.reserve(records/2);for(size_t i=0;i<v.size();){size_t j=i+1;while(j<v.size()&&v[j].key==v[i].key)++j;++unique;uint64_t n=j-i;maxbucket=max(maxbucket,n);sizes.push_back((uint32_t)n);i=j;}sort(sizes.begin(),sizes.end());double p50=sizes[sizes.size()/2],p95=sizes[(sizes.size()-1)*95/100],p99=sizes[(sizes.size()-1)*99/100];uint64_t keybytes=0;for(auto&x:v)keybytes+=x.key.size();double sec=chrono::duration<double>(chrono::steady_clock::now()-st).count();cout<<"SCALE N="<<N<<" records="<<records<<" unique_keys="<<unique<<" key_bytes="<<keybytes<<" payload_bytes="<<(keybytes+records*sizeof(uint32_t))<<" max_bucket="<<maxbucket<<" p50_bucket="<<p50<<" p95_bucket="<<p95<<" p99_bucket="<<p99<<" seconds="<<sec<<"\n";v.clear();v.shrink_to_fit();}}
