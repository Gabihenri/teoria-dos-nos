#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
string redstr(const string&a,const string&b){string z=a;z.reserve(a.size()+b.size());for(unsigned char x:b){if(!z.empty()&&static_cast<unsigned char>(z.back())==6-x)z.pop_back();else z.push_back(char(x));}return z;}
string invstr(const string&a){string z;z.reserve(a.size());for(auto i=a.rbegin();i!=a.rend();++i)z.push_back(char(6-static_cast<unsigned char>(*i)));return z;}
int lcp(const string&a,const string&b){int i=0;while(i<(int)a.size()&&i<(int)b.size()&&a[i]==b[i])++i;return i;}
vector<string> conjugators(int radius){vector<string>o(1);const int A[]={0,1,2,4,5,6};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;string w(n,' ');for(int i=n-1;i>=0;i--){w[i]=char(A[q%6]);q/=6;}bool ok=1;for(int i=1;i<n;i++)if((unsigned char)w[i]==6-(unsigned char)w[i-1])ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<string> cells(){const vector<string>R={string({5,0,1,6,4,0,5,6,1,2}),string({6,2,0,4,5,2,6,4,0,1}),string({4,1,2,5,6,1,4,5,2,0})};auto cs=conjugators(3);unordered_set<string>seen;vector<string>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){string b=e<0?invstr(r):r;string w=redstr(redstr(c,b),invstr(c));if(seen.insert(w).second)C.push_back(move(w));}return C;}
vector<string> makeD(){auto C=cells();unordered_set<string>all;all.reserve(1600000);for(auto&a:C)for(auto&b:C)all.insert(redstr(a,b));vector<string>D(all.begin(),all.end());sort(D.begin(),D.end());if(C.size()!=1123||D.size()!=1258837)throw runtime_error("domain cardinality mismatch");return D;}
string key(int l,const string&pre,int h,const string&hp,int nx){string k;k.reserve(4+pre.size()+hp.size());k.push_back(char(l));k+=pre;k.push_back(char(7));k.push_back(char(h));k+=hp;k.push_back(char(7));k.push_back(char(nx));return k;}
int canc(const string&p,const string&r){int l=0;while(l<(int)p.size()&&l<(int)r.size()&&(unsigned char)p[p.size()-1-l]==6-(unsigned char)r[l])++l;return l;}
bool eligible(const string&p,const string&r,const string&w){string s=redstr(p,r);return (int)s.size()+(int)w.size()-2*lcp(invstr(s),w)<=32;}
struct Rec{string k;uint32_t id;bool operator<(const Rec&o)const{return k<o.k||(k==o.k&&id<o.id);}};
int main(){auto D=makeD();vector<string>W;{int n;if(!(cin>>n)||n!=3)return 3;for(int t=0;t<n;t++){int a,b,c,L;cin>>a>>b>>c>>L;string w;for(int i=0,x;i<L;i++){cin>>x;w.push_back(char(x+3));}W.push_back(w);}}
cout<<"META C=1123 D2=1258837 targets=3\n";
for(int N:{5000,10000,25000,50000}){uint64_t total=0,unique=0,keybytes=0,maxbucket=0;vector<uint32_t>bs;auto st=chrono::steady_clock::now();for(auto&w:W){vector<Rec>v;for(int id=0;id<N;id++){const string&r=D[id];for(int l=0;l<=(int)r.size();l++){string tail=invstr(r.substr(l));int h=lcp(tail,w);int nx=h<(int)tail.size()?(unsigned char)tail[h]:8;v.push_back({key(l,r.substr(0,l),h,tail.substr(0,h),nx),(uint32_t)id});}}sort(v.begin(),v.end());total+=v.size();for(size_t i=0;i<v.size();){size_t j=i+1;while(j<v.size()&&v[j].k==v[i].k)++j;unique++;maxbucket=max<uint64_t>(maxbucket,j-i);bs.push_back((uint32_t)(j-i));keybytes+=v[i].k.size()*(j-i);i=j;}}sort(bs.begin(),bs.end());double sec=chrono::duration<double>(chrono::steady_clock::now()-st).count();auto pct=[&](double p){return bs[(size_t)((bs.size()-1)*p)];};cout<<"SCALE N="<<N<<" records="<<total<<" unique_keys="<<unique<<" key_bytes="<<keybytes<<" payload_bytes="<<(keybytes+4*total)<<" max_bucket="<<maxbucket<<" p50_bucket="<<pct(.50)<<" p95_bucket="<<pct(.95)<<" p99_bucket="<<pct(.99)<<" seconds="<<sec<<"\n";}
const int N=2500;const string&p=D[1],&r=D[2],&q=D[3];string w=redstr(redstr(p,r),q);unordered_map<string,vector<int>>ix;for(int id=0;id<N;id++){const string&v=D[id];for(int l=0;l<=(int)v.size();l++){string tail=invstr(v.substr(l));int h=lcp(tail,w),nx=h<(int)tail.size()?(unsigned char)tail[h]:8;ix[key(l,v.substr(0,l),h,tail.substr(0,h),nx)].push_back(id);}}
unordered_set<int>brute,found;for(int id=0;id<N;id++)if(eligible(p,D[id],w))brute.insert(id);
for(int l=0;l<=(int)p.size();l++){string pre=invstr(p.substr((int)p.size()-l));for(int h=0;h<=(int)w.size();h++){string hp=w.substr(0,h);if(h<(int)w.size()){for(int nx=0;nx<=6;nx++)if(nx!=(unsigned char)w[h]){auto it=ix.find(key(l,pre,h,hp,nx));if(it!=ix.end())for(int id:it->second)if(canc(p,D[id])==l&&eligible(p,D[id],w))found.insert(id);}auto it=ix.find(key(l,pre,h,hp,8));if(it!=ix.end())for(int id:it->second)if(canc(p,D[id])==l&&eligible(p,D[id],w))found.insert(id);}else{for(int nx=0;nx<=6;nx++){auto it=ix.find(key(l,pre,h,hp,nx));if(it!=ix.end())for(int id:it->second)if(canc(p,D[id])==l&&eligible(p,D[id],w))found.insert(id);}auto it=ix.find(key(l,pre,h,hp,8));if(it!=ix.end())for(int id:it->second)if(canc(p,D[id])==l&&eligible(p,D[id],w))found.insert(id);}}}
if(!brute.count(2)||!found.count(2)||brute!=found){cerr<<"positive-control mismatch brute="<<brute.size()<<" indexed="<<found.size()<<" q="<<q.size()<<" w="<<w.size()<<"\n";return 4;}cout<<"POSITIVE_CONTROL indexed_D2=2500 p_id=1 r_id=2 q_id=3 target_length="<<w.size()<<" expected_q_found=yes brute_candidates="<<brute.size()<<" indexed_candidates="<<found.size()<<" exact_match=yes\n";
}
