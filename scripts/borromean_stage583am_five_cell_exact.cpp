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
Word decode(const string&s){Word w;w.reserve(s.size());for(unsigned char x:s)w.push_back(int(x)-3);return w;}
Word red(const Word&a,const Word&b){Word z=a;z.reserve(a.size()+b.size());for(int x:b){if(!z.empty()&&z.back()==-x)z.pop_back();else z.push_back(x);}return z;}
Word inv(Word a){reverse(a.begin(),a.end());for(int&x:a)x=-x;return a;}
vector<Word> conjugators(int radius){vector<Word>o(1);const int A[]={1,-1,2,-2,3,-3};for(int n=1;n<=radius;n++){int N=1;for(int i=0;i<n;i++)N*=6;for(int k=0;k<N;k++){int q=k;Word w(n);for(int i=n-1;i>=0;i--){w[i]=A[q%6];q/=6;}bool ok=1;for(int i=1;i<n;i++)if(w[i]==-w[i-1])ok=0;if(ok)o.push_back(move(w));}}return o;}
vector<Word> cells(){const vector<Word>R={{2,-3,-2,3,1,-3,2,3,-2,-1},{3,-1,-3,1,2,-1,3,1,-3,-2},{1,-2,-1,2,3,-2,1,2,-1,-3}};auto cs=conjugators(3);unordered_set<string>seen;vector<Word>C(1);seen.insert("");for(auto&r:R)for(auto&c:cs)for(int e:{1,-1}){Word b=e>0?r:inv(r);Word w=red(red(c,b),inv(c));if(seen.insert(key(w)).second)C.push_back(move(w));}return C;}
bool find_pair(const Word&t,const vector<Word>&C,Word&A,Word&B){for(const auto&a:C)for(const auto&b:C)if(red(a,b)==t){A=a;B=b;return true;}return false;}
// Encoded letters are 0..6 (generator +/-1..3); inverse(x)=6-x.
// Return q=red((red(p*c))^-1*w) only when |q|<=32.
bool fast_complement(const string&p,const string&c,const string&w,string&q){
 char buf[64];int m=0;
 for(unsigned char x:p)buf[m++]=char(x);
 for(unsigned char x:c){if(m&&static_cast<unsigned char>(buf[m-1])==6-x)--m;else buf[m++]=char(x);}
 // In inv(s)*w, cancellation occurs between the SUFFIX of inv(s)
 // and the PREFIX of w. Equivalently k=LCP(s,w).
 int k=0,wn=int(w.size());
 while(k<m&&k<wn&&buf[k]==static_cast<unsigned char>(w[k]))++k;
 int qlen=m+wn-2*k;if(qlen>32)return false;
 q.clear();q.reserve(qlen);
 // The uncancelled prefix of inv(s) is inv(s[k:]), then w[k:].
 for(int i=m-1;i>=k;--i)q.push_back(char(6-static_cast<unsigned char>(buf[i])));
 for(int i=k;i<wn;++i)q.push_back(w[i]);
 return true;
}
void emit(const Word&w){cout<<" "<<w.size();for(int x:w)cout<<" "<<x;}
int main(){
 auto C=cells();vector<string>CK;CK.reserve(C.size());for(auto&w:C)CK.push_back(key(w));
 unordered_set<string>Dset;Dset.reserve(C.size()*C.size()*1.3);
 for(auto&a:C)for(auto&b:C)Dset.insert(key(red(a,b)));
 vector<string>D(Dset.begin(),Dset.end());sort(D.begin(),D.end());
 if(C.size()!=1123||D.size()!=1258837)return 2;
 int n;if(!(cin>>n)||n!=3)return 3;
 vector<Word>targets;vector<string>target_keys;vector<int>patterns,indices,missing;
 for(int i=0;i<n;i++){int p,idx,r,L;cin>>p>>idx>>r>>L;Word w(L);for(int&x:w)cin>>x;if(L!=26)return 4;patterns.push_back(p);indices.push_back(idx);missing.push_back(r);target_keys.push_back(key(w));targets.push_back(w);}
 // Positive five-cell factorization and the length-129 impossibility control.
 Word p0=red(C[1],C[2]),q0=red(C[3],C[4]),synthetic=red(red(p0,C[5]),q0);
 if(!Dset.count(key(p0))||!Dset.count(key(q0)))return 9;
 Word a0,b0,d0,e0;if(!find_pair(p0,C,a0,b0)||!find_pair(q0,C,d0,e0))return 10;
 if(red(red(red(red(a0,b0),C[5]),d0),e0)!=synthetic)return 11;
 if(5*16>=129)return 12;
 // Cross-check the allocation-light complement against the literal reducer.
 for(int t=0;t<n;t++)for(size_t i=0;i<2000;i+=17){
   const string&pk=D[i];const string&ck=CK[(i*31+t)%CK.size()];string fq;
   bool possible=fast_complement(pk,ck,target_keys[t],fq);
   Word slow=red(inv(red(decode(pk),decode(ck))),targets[t]);
   if(possible){if(fq!=key(slow)||slow.size()>32)return 13;}
   else if(slow.size()<=32)return 14;
 }
 cout<<"META C="<<C.size()<<" D2="<<D.size()<<" max_cell_length=16 max_D2_length=32 targets="<<n<<"\n";
 cout<<"CONTROL positive_five_cell=PASS negative_length_129=PASS fast_complement_crosscheck=PASS\n";
 const uint64_t total=(uint64_t)D.size()*(uint64_t)C.size();
 for(int t=0;t<n;t++){
  const Word&w=targets[t];const string&wk=target_keys[t];uint64_t checks=0;bool found=false;vector<Word>W;auto start=chrono::steady_clock::now();
  for(const string&pk:D){for(size_t ci=0;ci<C.size();ci++){
    ++checks;string qk;if(!fast_complement(pk,CK[ci],wk,qk))continue;
    auto it=Dset.find(qk);if(it==Dset.end())continue;
    Word p=decode(pk),q=decode(qk),a,b,d,e;
    if(!find_pair(p,C,a,b)||!find_pair(q,C,d,e))return 5;
    if(red(red(red(red(a,b),C[ci]),d),e)!=w)return 6;
    W={move(a),move(b),C[ci],move(d),move(e)};found=true;break;
   }if(found)break;
  }
  double sec=chrono::duration<double>(chrono::steady_clock::now()-start).count();
  cout<<"TARGET "<<t<<" pattern="<<patterns[t]<<" candidate="<<indices[t]<<" missing_relator="<<missing[t]<<" result="<<(found?1:0)<<" checks="<<checks<<" seconds="<<sec;
  if(found){if(W.size()!=5)return 7;for(auto&x:W)emit(x);}cout<<"\n";
  if(!found&&checks!=total)return 8;
 }
 cout<<"WORK full_checks_per_target="<<total<<" full_checks_all_targets="<<total*n<<"\n";
}
