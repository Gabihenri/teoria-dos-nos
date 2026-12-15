#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_map>
#include <unordered_set>
#include <vector>
using namespace std;
string redstr(const string&a,const string&b){string z=a;z.reserve(a.size()+b.size());for(unsigned char x:b){if(!z.empty()&&(unsigned char)z.back()==6-x)z.pop_back();else z.push_back(char(x));}return z;}
string invstr(const string&a){string z;z.reserve(a.size());for(auto i=a.rbegin();i!=a.rend();++i)z.push_back(char(6-(unsigned char)*i));return z;}
int lcp(const string&a,const string&b){int i=0;while(i<(int)a.size()&&i<(int)b.size()&&a[i]==b[i])++i;return i;}
vector<string> conjugators(int radius){vector<string>o(1);const int A[]={0,1,2,4,5,6};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;string w(n,' ');for(int i=n-1;i>=0;i--){w[i]=char(A[q%6]);q/=6;}bool ok=1;for(int i=1;i<n;i++)if((unsigned char)w[i]==6-(unsigned char)w[i-1])ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<string> cells(){const vector<string>R={string({5,0,1,6,4,0,5,6,1,2}),string({6,2,0,4,5,2,6,4,0,1}),string({4,1,2,5,6,1,4,5,2,0})};auto cs=conjugators(3);unordered_set<string>seen;vector<string>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){string b=e<0?invstr(r):r;string w=redstr(redstr(c,b),invstr(c));if(seen.insert(w).second)C.push_back(move(w));}return C;}
vector<string> makeD(){auto C=cells();unordered_set<string>all;all.reserve(1600000);for(auto&a:C)for(auto&b:C)all.insert(redstr(a,b));vector<string>D(all.begin(),all.end());sort(D.begin(),D.end());if(C.size()!=1123||D.size()!=1258837)throw runtime_error("domain cardinality mismatch");return D;}
int canc(const string&p,const string&r){int l=0;while(l<(int)p.size()&&l<(int)r.size()&&(unsigned char)p[p.size()-1-l]==6-(unsigned char)r[l])++l;return l;}
bool shortq(const string&p,const string&r,const string&w){string s=redstr(p,r);return s.size()+w.size()-2*lcp(s,w)<=32;}
using Buckets=array<vector<uint32_t>,8>;
using Index=unordered_map<string,Buckets>;
Index build(const vector<string>&D,size_t N){Index ix;ix.reserve(N*20);for(size_t id=0;id<N;id++){const string&r=D[id];for(size_t len=0;len<=r.size();len++){string pre=r.substr(0,len);int nx=len<r.size()?(unsigned char)r[len]:7;ix[pre][nx].push_back((uint32_t)id);}}return ix;}
void add_bucket(const Index&ix,const string&pre,int nx,unordered_set<uint32_t>&out){auto it=ix.find(pre);if(it!=ix.end())for(uint32_t id:it->second[nx])out.insert(id);}
unordered_set<uint32_t> query(const string&p,const string&w,const vector<string>&D,const Index&ix){unordered_set<uint32_t>out;for(int l=0;l<=(int)p.size();l++){string pre=invstr(p.substr(p.size()-l));string pp=p.substr(0,p.size()-l);bool pp_prefix=pp.size()<=w.size()&&w.compare(0,pp.size(),pp)==0;if(!pp_prefix){auto it=ix.find(pre);if(it==ix.end())continue;for(int nx=0;nx<8;nx++)for(uint32_t id:it->second[nx])if(canc(p,D[id])==l&&shortq(p,D[id],w))out.insert(id);}else{int k=pp.size(),rem=(int)w.size()-k;for(int h=0;h<=rem;h++){string key=pre+w.substr(k,h);auto it=ix.find(key);if(it==ix.end())continue;if(h<rem){for(int nx=0;nx<8;nx++)if(nx==7||nx!=(unsigned char)w[k+h])for(uint32_t id:it->second[nx])if(canc(p,D[id])==l&&shortq(p,D[id],w))out.insert(id);}else{for(int nx=0;nx<8;nx++)for(uint32_t id:it->second[nx])if(canc(p,D[id])==l&&shortq(p,D[id],w))out.insert(id);}}}}return out;}
unordered_set<uint32_t> brute(const string&p,const string&w,const vector<string>&D){unordered_set<uint32_t>out;for(uint32_t id=0;id<D.size();id++)if(shortq(p,D[id],w))out.insert(id);return out;}
int main(){auto full=makeD();int n;if(!(cin>>n)||n!=3)return 3;vector<string>W;for(int t=0;t<n;t++){int a,b,c,L;cin>>a>>b>>c>>L;string w;for(int i=0,x;i<L;i++){cin>>x;w.push_back(char(x+3));}W.push_back(w);}const size_t N=2500,NP=16;vector<string>D(full.begin(),full.begin()+N);auto ix=build(D,N);uint64_t postings=0;for(auto&kv:ix)for(auto&b:kv.second)postings+=b.size();cout<<"META C=1123 D2_full=1258837 indexed_D2="<<N<<" sampled_p="<<NP<<" targets=3 index_prefix_keys="<<ix.size()<<" postings="<<postings<<"\n";
for(int t=0;t<3;t++){uint64_t checks=0,bc=0,ic=0;auto st=chrono::steady_clock::now();for(size_t si=0;si<NP;si++){size_t pi=si*(N-1)/(NP-1);const string&p=D[pi];auto b=brute(p,W[t],D),q=query(p,W[t],D,ix);checks+=N;bc+=b.size();ic+=q.size();if(b!=q){cerr<<"MISMATCH target="<<t<<" sample="<<si<<" brute="<<b.size()<<" indexed="<<q.size()<<"\n";return 4;}}double sec=chrono::duration<double>(chrono::steady_clock::now()-st).count();cout<<"TARGET "<<t<<" brute_pairs="<<checks<<" brute_candidates="<<bc<<" indexed_candidates="<<ic<<" exact_match=yes seconds="<<sec<<"\n";}
const string&p=D[1],&r=D[2],&q=D[3];string w=redstr(redstr(p,r),q);auto pos=brute(p,w,D),got=query(p,w,D,ix);if(!pos.count(3)||pos!=got){cerr<<"POSITIVE_MISMATCH brute="<<pos.size()<<" indexed="<<got.size()<<" target_len="<<w.size()<<" p_len="<<p.size()<<" r_len="<<r.size()<<" q_len="<<q.size()<<" s_len="<<redstr(p,r).size()<<" l="<<canc(p,r)<<" lcp="<<lcp(redstr(p,r),w)<<"\n";cerr<<"BRUTE";for(auto id:pos)cerr<<" "<<id;cerr<<" INDEX";for(auto id:got)cerr<<" "<<id;cerr<<"\n";return 5;}cout<<"POSITIVE_CONTROL target_length="<<w.size()<<" expected_q_id=3 recovered=yes brute_candidates="<<pos.size()<<" indexed_candidates="<<got.size()<<" exact_match=yes\n";
}
