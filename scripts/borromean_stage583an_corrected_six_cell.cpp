#include <algorithm>
#include <chrono>
#include <cstdint>
#include <iostream>
#include <string>
#include <unordered_set>
#include <vector>
using namespace std;
string redstr(const string&a,const string&b){string z=a;z.reserve(a.size()+b.size());for(unsigned char x:b){if(!z.empty()&&(unsigned char)z.back()==6-x)z.pop_back();else z.push_back(char(x));}return z;}
string invstr(const string&a){string z;z.reserve(a.size());for(auto i=a.rbegin();i!=a.rend();++i)z.push_back(char(6-(unsigned char)*i));return z;}
vector<string> conjugators(int radius){vector<string>o(1);const int A[]={0,1,2,4,5,6};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;string w(n,' ');for(int i=n-1;i>=0;i--){w[i]=char(A[q%6]);q/=6;}bool ok=1;for(int i=1;i<n;i++)if((unsigned char)w[i]==6-(unsigned char)w[i-1])ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<string> cells(){const vector<string>R={string({5,0,1,6,4,0,5,6,1,2}),string({6,2,0,4,5,2,6,4,0,1}),string({4,1,2,5,6,1,4,5,2,0})};auto cs=conjugators(3);unordered_set<string>seen;vector<string>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){string b=e<0?invstr(r):r;string w=redstr(redstr(c,b),invstr(c));if(seen.insert(w).second)C.push_back(move(w));}return C;}
vector<string> makeD(const vector<string>&C,unordered_set<string>&set){set.reserve(1600000);for(auto&a:C)for(auto&b:C)set.insert(redstr(a,b));vector<string>D(set.begin(),set.end());sort(D.begin(),D.end());return D;}
int main(){auto C=cells();unordered_set<string>ds;auto D=makeD(C,ds);if(C.size()!=1123||D.size()!=1258837)return 2;int n;if(!(cin>>n)||n!=3)return 3;vector<string>W;for(int t=0;t<n;t++){int a,b,c,L;cin>>a>>b>>c>>L;string w;for(int i=0,x;i<L;i++){cin>>x;w.push_back(char(x+3));}W.push_back(w);}
const size_t sample=32;cout<<"META C="<<C.size()<<" D2="<<D.size()<<" sampled_p="<<sample<<" r_per_p="<<D.size()<<" targets="<<n<<" complement=literal_red(inv(red(p,r)),w)\n";
const string&p0=D[1],&r0=D[2],&q0=D[3];string syn=redstr(redstr(p0,r0),q0);string qc=redstr(invstr(redstr(p0,r0)),syn);if(qc!=q0||!ds.count(qc))return 4;cout<<"CONTROL positive_six_cell=PASS p_id=1 r_id=2 q_id=3 target_length="<<syn.size()<<" recovered_q_length="<<qc.size()<<"\n";
for(int t=0;t<n;t++){uint64_t checks=0,shortq=0,hits=0;auto st=chrono::steady_clock::now();for(size_t si=0;si<sample;si++){size_t pi=si*(D.size()-1)/(sample-1);const string&p=D[pi];for(const string&r:D){++checks;string s=redstr(p,r);string q=redstr(invstr(s),W[t]);if(q.size()>32)continue;++shortq;if(ds.count(q))++hits;}}double sec=chrono::duration<double>(chrono::steady_clock::now()-st).count();cout<<"TARGET "<<t<<" sampled_checks="<<checks<<" complements_len_le_32="<<shortq<<" D2_hits="<<hits<<" seconds="<<sec<<"\n";}
cout<<"WORK full_pairs_per_target="<<(uint64_t)D.size()*D.size()<<" sampled_pairs_per_target="<<(uint64_t)sample*D.size()<<"\n";
}
