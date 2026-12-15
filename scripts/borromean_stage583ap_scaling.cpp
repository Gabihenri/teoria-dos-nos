#include <algorithm>
#include <malloc.h>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <fstream>
#include <string>
#include <sys/resource.h>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
string redstr(const string&a,const string&b){string z=a;z.reserve(a.size()+b.size());for(unsigned char x:b){if(!z.empty()&&(unsigned char)z.back()==6-x)z.pop_back();else z.push_back(char(x));}return z;}
string invstr(const string&a){string z;z.reserve(a.size());for(auto i=a.rbegin();i!=a.rend();++i)z.push_back(char(6-(unsigned char)*i));return z;}
vector<string> conjugators(int radius){vector<string>o(1);const int A[]={0,1,2,4,5,6};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;string w(n,' ');for(int i=n-1;i>=0;i--){w[i]=char(A[q%6]);q/=6;}bool ok=1;for(int i=1;i<n;i++)if((unsigned char)w[i]==6-(unsigned char)w[i-1])ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<string> makeD(){const vector<string>R={string({5,0,1,6,4,0,5,6,1,2}),string({6,2,0,4,5,2,6,4,0,1}),string({4,1,2,5,6,1,4,5,2,0})};auto cs=conjugators(3);unordered_set<string>seen;seen.reserve(1600000);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){string b=e<0?invstr(r):r;seen.insert(redstr(redstr(c,b),invstr(c)));}if(seen.size()!=1123)throw runtime_error("C size mismatch");unordered_set<string>all;all.reserve(1600000);for(auto&a:seen)for(auto&b:seen)all.insert(redstr(a,b));vector<string>D(all.begin(),all.end());sort(D.begin(),D.end());if(D.size()!=1258837)throw runtime_error("D2 size mismatch");return D;}
struct Buckets{array<vector<uint32_t>,8> next;};
long rss_kib(){ifstream in("/proc/self/status");string line;while(getline(in,line))if(line.rfind("VmRSS:",0)==0){size_t p=line.find_first_of("0123456789");return stol(line.substr(p));}return -1;}
int main(int argc,char**argv){if(argc!=2)return 2;int N=stoi(argv[1]);if(N!=5000&&N!=10000&&N!=25000&&N!=50000)return 3;auto D=makeD();D.resize(N);malloc_trim(0);long rss_before=rss_kib();auto st=chrono::steady_clock::now();unordered_map<string,Buckets>ix;ix.reserve(N*12);uint64_t postings=0,keybytes=0;for(int id=0;id<N;id++){const string&r=D[id];for(size_t len=0;len<=r.size();len++){string pre=r.substr(0,len);int nx=len<r.size()?(unsigned char)r[len]:7;ix[pre].next[nx].push_back((uint32_t)id);postings++;}}for(auto&kv:ix)keybytes+=kv.first.size();struct rusage ru{};getrusage(RUSAGE_SELF,&ru);long rss_after=rss_kib();double sec=chrono::duration<double>(chrono::steady_clock::now()-st).count();cout<<"SCALE N="<<N<<" prefix_keys="<<ix.size()<<" postings="<<postings<<" key_bytes="<<keybytes<<" posting_bytes="<<postings*4<<" bucket_object_bytes="<<ix.size()*sizeof(Buckets)<<" rss_before_kib="<<rss_before<<" rss_after_kib="<<rss_after<<" rss_delta_kib="<<(rss_after-rss_before)<<" process_peak_rss_kib="<<ru.ru_maxrss<<" seconds="<<sec<<"\n";}
