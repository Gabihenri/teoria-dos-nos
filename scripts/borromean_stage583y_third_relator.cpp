#include <bits/stdc++.h>
using namespace std;
using U = __uint128_t;
using Word = vector<int>;

struct U128Hash {
    size_t operator()(U x) const noexcept {
        uint64_t lo = (uint64_t)x, hi = (uint64_t)(x >> 64);
        uint64_t z = lo ^ (hi + 0x9e3779b97f4a7c15ULL + (lo << 6) + (lo >> 2));
        z ^= z >> 30; z *= 0xbf58476d1ce4e5b9ULL;
        z ^= z >> 27; z *= 0x94d049bb133111ebULL;
        z ^= z >> 31;
        return (size_t)z;
    }
};

static const U OVERLENGTH = ~U(0);
U encode(const Word& w) {
    if (w.size() > 42) return OVERLENGTH;
    U x = 0;
    for (int a : w) {
        int code = a < 0 ? 4 + a : 3 + a;
        x = (x << 3) | (unsigned)code;
    }
    return x;
}
Word decode(U x) {
    Word w;
    if (x == OVERLENGTH || !x) return w;
    int bits = 0; U y = x;
    while (y) { ++bits; y >>= 1; }
    int n = (bits - 1) / 3 + 1;
    w.resize(n);
    for (int i = n - 1; i >= 0; --i) {
        int code = (int)(x & 7); x >>= 3;
        if (code < 1 || code > 6) throw runtime_error("invalid packed letter code");
        w[i] = code <= 3 ? code - 4 : code - 3;
    }
    return w;
}
Word reduce_concat(const Word& a, const Word& b) {
    Word out = a;
    for (int x : b) {
        if (!out.empty() && out.back() == -x) out.pop_back();
        else out.push_back(x);
    }
    return out;
}
U product(U a, U b) { return encode(reduce_concat(decode(a), decode(b))); }
U inverse_key(U a) {
    Word w = decode(a);
    reverse(w.begin(), w.end());
    for (int& x : w) x = -x;
    return encode(w);
}
U left_defect(U a, const Word& target) {
    return encode(reduce_concat(decode(inverse_key(a)), target));
}
Word substitute(const Word& w, const array<Word,3>& images) {
    Word out;
    for (int x : w) {
        Word term = images[abs(x)-1];
        if (x < 0) {
            reverse(term.begin(), term.end());
            for (int& y : term) y = -y;
        }
        out = reduce_concat(out, term);
    }
    return out;
}
int word_length(U x) {
    if (!x) return 0;
    int bits=0; while (x) { ++bits; x >>= 1; }
    return (bits-1)/3+1;
}
U prefix_key(const Word& w, int n) {
    return encode(Word(w.begin(), w.begin()+n));
}
bool member_dictionary(const Word& target, const array<vector<U>,43>& by_length,
                       int max_word_length, const unordered_set<U,U128Hash>& dictionary) {
    // If W=A*B, |B|<=max_word_length and A has length L, then
    // |A^-1 W|=L+|W|-2*lcp(A,W). The required prefix is a necessary bound.
    int nw=(int)target.size();
    for (int len=0; len<=42; ++len) {
        int need=max(0,(len+nw-max_word_length+1)/2);
        if (need>min(len,nw)) continue;
        U prefix=prefix_key(target,need);
        int shift=3*(len-need);
        U low=prefix<<shift, high=(prefix+1)<<shift;
        const auto& bucket=by_length[len];
        auto it=lower_bound(bucket.begin(),bucket.end(),low);
        auto stop=lower_bound(bucket.begin(),bucket.end(),high);
        for (; it!=stop; ++it)
            if (dictionary.find(left_defect(*it,target))!=dictionary.end()) return true;
    }
    return false;
}
bool member4(const Word& w, const array<vector<U>,43>& by_length2,
             const unordered_set<U,U128Hash>& set2) {
    return member_dictionary(w,by_length2,28,set2);
}
bool member5(const Word& w, const array<vector<U>,43>& by_length2,
             const unordered_set<U,U128Hash>& set3) {
    return member_dictionary(w,by_length2,42,set3);
}
bool member6(const Word& w, const array<vector<U>,43>& by_length3,
             const unordered_set<U,U128Hash>& set3) {
    return member_dictionary(w,by_length3,42,set3);
}

int main() {
    const vector<Word> relators={
        {2,-3,-2,3,1,-3,2,3,-2,-1},
        {3,-1,-3,1,2,-1,3,1,-3,-2},
        {1,-2,-1,2,3,-2,1,2,-1,-3}
    };
    vector<Word> conjugators={{}};
    const int alphabet[]={1,-1,2,-2,3,-3};
    for(int n=1;n<=2;++n){
        int total=1; for(int i=0;i<n;++i) total*=6;
        for(int k=0;k<total;++k){
            int q=k; Word w(n);
            for(int i=n-1;i>=0;--i){w[i]=alphabet[q%6];q/=6;}
            bool reduced=true;
            for(int i=1;i<n;++i) if(w[i]==-w[i-1]) reduced=false;
            if(reduced) conjugators.push_back(w);
        }
    }
    vector<U> cells;
    for(const auto& r:relators) for(const auto& c:conjugators) for(int orientation:{1,-1}){
        Word base=r;
        if(orientation<0){reverse(base.begin(),base.end());for(int&x:base)x=-x;}
        Word invc(c.rbegin(),c.rend()); for(int&x:invc)x=-x;
        Word cell=reduce_concat(reduce_concat(c,base),invc);
        cells.push_back(encode(cell));
    }
    if(conjugators.size()!=37 || cells.size()!=222) throw runtime_error("cell enumeration mismatch");

    unordered_set<U,U128Hash> set2; set2.reserve(60000); set2.insert(0);
    for(U c:cells) set2.insert(c);
    vector<U> first(set2.begin(),set2.end());
    for(U a:first) for(U b:first) set2.insert(product(a,b));
    if(set2.size()!=49279) throw runtime_error("D2 size mismatch");
    vector<U> d2(set2.begin(),set2.end());
    array<vector<U>,43> by_length2;
    for(U a:d2) by_length2[word_length(a)].push_back(a);
    for(auto& bucket:by_length2) sort(bucket.begin(),bucket.end());

    unordered_set<U,U128Hash> set3; set3.reserve(12000000);
    for(U a:d2) set3.insert(a);
    for(U a:d2) for(U c:cells) set3.insert(product(a,c));
    if(set3.size()!=10889335) throw runtime_error("D3 size mismatch");
    vector<U> d3(set3.begin(),set3.end());
    array<vector<U>,43> by_length3;
    for(U a:d3) by_length3[word_length(a)].push_back(a);
    for(auto& bucket:by_length3) sort(bucket.begin(),bucket.end());

    // Exact codec and meet-in-the-middle sanity checks.
    for(const auto& w:conjugators) if(decode(encode(w))!=w) throw runtime_error("codec roundtrip failed");
    for(size_t i=0;i<min<size_t>(100,d3.size());++i){
        Word w=decode(d3[i]); if(encode(w)!=d3[i]) throw runtime_error("D3 codec roundtrip failed");
    }
    for(int i=0;i<100;++i){
        U a=d2[(size_t)i*487 % d2.size()], b=d3[(size_t)i*7919 % d3.size()];
        Word target=reduce_concat(decode(a),decode(b));
        if(!member5(target,by_length2,set3)) throw runtime_error("D2 x D3 positive self-test failed");
    }
    for(int i=0;i<100;++i){
        U a=d3[(size_t)i*7919 % d3.size()], b=d3[(size_t)i*104729 % d3.size()];
        Word target=reduce_concat(decode(a),decode(b));
        if(!member6(target,by_length3,set3)) throw runtime_error("D3 x D3 prefix-search self-test failed");
    }
    cerr << "D2=" << d2.size() << " D3=" << d3.size() << " cells=" << cells.size() << "\n";
    cout << "META D2=" << d2.size() << " D3=" << d3.size() << " cells=" << cells.size() << "\n";

    int count; if(!(cin>>count)) return 2;
    for(int k=0;k<count;++k){
        int pattern,index,survivor,autoflag; array<int,3> signs;
        cin>>pattern>>index>>survivor>>autoflag>>signs[0]>>signs[1]>>signs[2];
        array<Word,3> images;
        for(int i=0;i<3;++i){int n;cin>>n;images[i].resize(n);for(int&x:images[i])cin>>x;}
        array<Word,3> mapped;
        string mask4;
        for(int i=0;i<3;++i){mapped[i]=substitute(relators[i],images);mask4+=member4(mapped[i],by_length2,set2)?'1':'0';}
        int ones=std::count(mask4.begin(),mask4.end(),'1');
        int missing=-1; bool p5=false,p6=false;
        if(survivor && autoflag && ones==2){
            for(int i=0;i<3;++i) if(mask4[i]=='0') missing=i;
            if(missing<0) throw runtime_error("two-cell mask has no missing relator");
            p5=member5(mapped[missing],by_length2,set3);
            p6=p5 || member6(mapped[missing],by_length3,set3);
        }
        cout<<k<<" pattern="<<pattern<<" idx="<<index<<" survivor="<<survivor
            <<" auto="<<autoflag<<" len="<<mapped[0].size()<<","<<mapped[1].size()<<","<<mapped[2].size()
            <<" mask4="<<mask4<<" tested="<<(missing>=0?1:0)
            <<" missing="<<(missing+1)<<" p5="<<(p5?1:0)<<" p6="<<(p6?1:0)<<"\n";
    }
}
