#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <vector>
#include <string>

using namespace std;
static constexpr int M=5, FULL=(1<<M)-1;
using Rows=array<int,M>;

bool connected(const Rows& a){
    int all=0; for(int x:a) all|=x;
    if(all!=FULL) return false;
    int seen=1, frontier=1;
    while(frontier){
        int bit=frontier&-frontier; frontier^=bit;
        int i=__builtin_ctz((unsigned)bit);
        for(int j=0;j<M;j++)
            if(!(seen>>j&1) && (a[i]&a[j])){
                seen|=1<<j; frontier|=1<<j;
            }
    }
    return seen==FULL;
}
int four_cycle_count(const Rows& a){
    int total=0;
    for(int i=0;i<M;i++) for(int j=i+1;j<M;j++){
        int n=__builtin_popcount((unsigned)(a[i]&a[j]));
        total += n*(n-1)/2;
    }
    return total;
}
int union_count(const Rows& a){
    int unions[1<<M]; unions[0]=0;
    uint32_t seen=1u; // empty union is represented by bit zero
    for(int s=1;s<(1<<M);s++){
        int bit=s&-s, i=__builtin_ctz((unsigned)bit);
        unions[s]=unions[s^bit]|a[i];
        seen |= (uint32_t(1)<<unions[s]);
    }
    return __builtin_popcount(seen);
}
uint64_t canonical(const Rows& a){
    array<int,M> p{0,1,2,3,4};
    uint64_t best=UINT64_MAX;
    do{
        array<int,M> b{};
        for(int i=0;i<M;i++){
            int z=0;
            for(int j=0;j<M;j++) if(a[i]>>j&1) z|=1<<p[j];
            b[i]=z;
        }
        sort(b.begin(),b.end());
        uint64_t code=0;
        for(int x:b) code=code*32+x;
        best=min(best,code);
    }while(next_permutation(p.begin(),p.end()));
    return best;
}
Rows decode(uint64_t code){
    Rows a{};
    for(int i=M-1;i>=0;i--){a[i]=int(code%32);code/=32;}
    return a;
}
int cycle_mu(){
    Rows c{3,6,12,24,17}; // edges 01,12,23,34,40
    return union_count(c);
}
int main(){
    uint64_t total=1;
    for(int i=0;i<M;i++) total*=FULL;
    uint64_t admissible=0, maximizers=0, linear_families=0, nonlinear_families=0;
    int nonlinear_max_mu=-1;
    map<int,uint64_t> linear_mu_histogram;
    int max_mu=-1;
    map<uint64_t,uint64_t> classes;
    Rows a{};
    for(a[0]=1;a[0]<=FULL;a[0]++)
    for(a[1]=1;a[1]<=FULL;a[1]++)
    for(a[2]=1;a[2]<=FULL;a[2]++)
    for(a[3]=1;a[3]<=FULL;a[3]++)
    for(a[4]=1;a[4]<=FULL;a[4]++){
        if(!connected(a)) continue;
        ++admissible;
        int v=union_count(a);
        if(four_cycle_count(a)==0){
            ++linear_families;
            ++linear_mu_histogram[v];
        } else {
            ++nonlinear_families;
            nonlinear_max_mu=max(nonlinear_max_mu,v);
        }
        if(v>max_mu){
            max_mu=v; maximizers=0; classes.clear();
        }
        if(v==max_mu){
            ++maximizers;
            ++classes[canonical(a)];
        }
    }
    cout<<"{\n"
        <<"  \"m\": "<<M<<",\n"
        <<"  \"ordered_nonempty_families_total\": "<<total<<",\n"
        <<"  \"connected_families\": "<<admissible<<",\n"
        <<"  \"maximum_mu\": "<<max_mu<<",\n"
        <<"  \"labelled_maximizers\": "<<maximizers<<",\n"
        <<"  \"cycle_C10_mu\": "<<cycle_mu()<<",\n"
        <<"  \"cycle_is_extremal\": "<<(cycle_mu()==(int)max_mu?"true":"false")<<",\n"
        <<"  \"linear_families\": "<<linear_families<<",\n"
        <<"  \"linear_maximizers\": "<<linear_mu_histogram[max_mu]<<",\n"
        <<"  \"nonlinear_families\": "<<nonlinear_families<<",\n"
        <<"  \"nonlinear_maximum_mu\": "<<nonlinear_max_mu<<",\n"
        <<"  \"linear_mu_histogram\": {";
    bool first_hist=true;
    for(auto [v,count]:linear_mu_histogram){
        if(!first_hist) cout<<",";
        first_hist=false;
        cout<<"\n    \""<<v<<"\": "<<count;
    }
    cout<<"\n  },\n"
        <<"  \"isomorphism_class_count\": "<<classes.size()<<",\n"
        <<"  \"isomorphism_classes\": [";
    bool first=true;
    for(auto [code,count]:classes){
        if(!first) cout<<",";
        first=false;
        Rows r=decode(code);
        int edges=0, singletons=0;
        for(int x:r){edges+=__builtin_popcount((unsigned)x);singletons+=(__builtin_popcount((unsigned)x)==1);}
        cout<<"\n    {\"canonical_generator_masks\":[";
        for(int i=0;i<M;i++){if(i)cout<<",";cout<<r[i];}
        cout<<"],\"labelled_copies\":"<<count
            <<",\"incidence_edges\":"<<edges
            <<",\"singleton_generators\":"<<singletons
            <<",\"cycle_rank\":"<<(edges-2*M+1)
            <<",\"four_cycles\":"<<four_cycle_count(r)<<"}";
    }
    cout<<"\n  ]\n}\n";
}
