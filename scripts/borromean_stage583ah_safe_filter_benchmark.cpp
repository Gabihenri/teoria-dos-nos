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
vector<string> conjugators(int radius){vector<string>o(1);const int A[]={0,1,2,3,4,5};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;string w(n,' ');for(int i=n-1;i>=0;i--){w[i]=char(A[q%6]);q/=6;}bool ok=1;for(int i=1;i<n;i++)if((int(w[i])-int(w[i-1])==3)||(int(w[i])-int(w[i-1])==-3))ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<string> cells(){const vector<string>R={string({1,5,1,2,4,5,1,2,4,3}),string({2,3,2,4,1,3,2,4,2,1}),string({0,4,0,1,5,4,0,1,5,2})};auto cs=conjugators(3);unordered_set<string>seen;vector<string>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){string b=r;if(e<0)b=invstr(r);string w=redstr(redstr(c,b),invstr(c));if(seen.insert(w).second)C.push_back(move(w));}return C;}
int lcp(const string&a,const string&b){int i=0;while(i<(int)a.size()&&i<(int)b.size()&&a[i]==b[i])++i;return i;}
int main(){auto C=cells();unordered_set<string>ds;ds.reserve(1600000);for(auto&a:C)for(auto&b:C)ds.insert(redstr(a,b));vector<string>D(ds.begin(),ds.end());sort(D.begin(),D.end());if(C.size()!=1123||D.size()!=1258837)return 2;int n;if(!(cin>>n)||n!=3)return 3;vector<string>W;for(int t=0;t<n;t++){int pat,idx,miss,L;cin>>pat>>idx>>miss>>L;string w;for(int i=0,x;i<L;i++){cin>>x;w.push_back(char(x+3));}W.push_back(w);}
const size_t sample=32;cout<<"META C="<<C.size()<<" D2="<<D.size()<<" sampled_p="<<sample<<" r_per_p="<<D.size()<<" targets="<<n<<" filter=remaining_r_suffix_lcp_plus_remaining_p_length\n";
for(int t=0;t<n;t++){uint64_t checks=0,shortq=0,kept=0,false_negative=0,empty_rprime=0;auto st=chrono::steady_clock::now();for(size_t s=0;s<sample;s++){size_t pi=(s*(D.size()-1))/(sample-1);const string&p=D[pi];for(const string&r:D){++checks;int cross=0;while(cross<(int)p.size()&&cross<(int)r.size()&&p[p.size()-1-cross]==char(6-static_cast<unsigned char>(r[cross])))++cross;string red=redstr(p,r);string ir=invstr(red);int m=lcp(ir,W[t]);int qlen=(int)red.size()+(int)W[t].size()-2*m;bool isshort=qlen<=32;if(isshort)++shortq;int rremain=(int)r.size()-cross;int premain=(int)p.size()-cross;int h=0;if(rremain>0){string rs=r.substr(cross);h=min(rremain,lcp(invstr(rs),W[t]));}else ++empty_rprime;int need=max(0,(qlen>32?((int)red.size()+(int)W[t].size()-32+1)/2:0)); // diagnostic threshold based on q<=32, recomputed below
int threshold=max(0,((int)red.size()+(int)W[t].size()-32+1)/2);
bool candidate=(h+premain>=threshold);if(candidate)++kept;if(isshort&&!candidate)++false_negative;
}}double sec=chrono::duration<double>(chrono::steady_clock::now()-st).count();cout<<"TARGET "<<t<<" checks="<<sample*D.size()<<" short_complements="<<shortq<<" safe_filter_kept="<<kept<<" false_negatives="<<false_negative<<" empty_rprime_pairs="<<empty_rprime<<" seconds="<<sec<<"\n";}
}
