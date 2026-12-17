#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <string>

using namespace std;
static constexpr int M=6, FULL=(1<<M)-1;
using Rows=array<int,M>;
using Profile=array<int,M>;

static int mu(const Rows& a){
    int unions[1<<M]; unions[0]=0;
    uint64_t seen=1;
    for(int s=1;s<(1<<M);s++){
        int bit=s&-s, i=countr_zero((unsigned)bit);
        unions[s]=unions[s^bit]|a[i];
        seen |= (uint64_t(1)<<unions[s]);
    }
    return popcount(seen);
}
static int c4_count(const Rows& a){
    int total=0;
    for(int i=0;i<M;i++) for(int j=i+1;j<M;j++){
        int common=popcount((unsigned)(a[i]&a[j]));
        total += common*(common-1)/2;
    }
    return total;
}
static bool connected(const Rows& a){
    int covered=0;
    for(int x:a) covered|=x;
    if(covered!=FULL) return false;
    int seen=1, frontier=1;
    while(frontier){
        int bit=frontier&-frontier;
        frontier^=bit;
        int i=countr_zero((unsigned)bit);
        for(int j=0;j<M;j++)
            if(!(seen>>j&1) && (a[i]&a[j])){
                seen|=1<<j;
                frontier|=1<<j;
            }
    }
    return seen==FULL;
}
static uint64_t canonical(const Rows& a){
    array<int,M> p{0,1,2,3,4,5};
    uint64_t best=UINT64_MAX;
    do{
        Rows b{};
        for(int i=0;i<M;i++){
            int z=0;
            for(int j=0;j<M;j++) if(a[i]>>j&1) z|=1<<p[j];
            b[i]=z;
        }
        sort(b.begin(),b.end());
        uint64_t code=0;
        for(int x:b) code=(code<<6)|uint64_t(x);
        best=min(best,code);
    }while(next_permutation(p.begin(),p.end()));
    return best;
}
static Rows decode(uint64_t code){
    Rows a{};
    for(int i=M-1;i>=0;i--){a[i]=int(code&63);code>>=6;}
    return a;
}
static Profile row_profile(const Rows& a){
    Profile p{};
    for(int x:a) p[popcount((unsigned)x)-1]++;
    return p;
}
static Profile point_profile(const Rows& a){
    Profile p{};
    for(int j=0;j<M;j++){
        int d=0;
        for(int x:a) d+=(x>>j)&1;
        if(d>0) p[d-1]++;
    }
    return p;
}
static void print_profile(const Profile& p){
    cout<<"[";
    for(int i=0;i<M;i++){if(i)cout<<",";cout<<p[i];}
    cout<<"]";
}
int main(){
    uint64_t total=0, connected_count=0, linear_count=0, nonlinear_count=0;
    uint64_t maximizers=0, nonlinear_maximizers=0;
    int maximum=-1, nonlinear_maximum=-1;
    map<uint64_t,uint64_t> classes;
    map<Profile,uint64_t> row_profiles, point_profiles;
    Rows best_nonlinear{};
    Rows a{};

    // Nondecreasing masks enumerate each unordered multiset of six
    // nonempty generators exactly once. Generator order cannot affect mu.
    for(a[0]=1;a[0]<=FULL;a[0]++)
    for(a[1]=a[0];a[1]<=FULL;a[1]++)
    for(a[2]=a[1];a[2]<=FULL;a[2]++)
    for(a[3]=a[2];a[3]<=FULL;a[3]++)
    for(a[4]=a[3];a[4]<=FULL;a[4]++)
    for(a[5]=a[4];a[5]<=FULL;a[5]++){
        ++total;
        if(!connected(a)) continue;
        ++connected_count;
        int value=mu(a), c4=c4_count(a);
        if(c4==0) ++linear_count;
        else ++nonlinear_count;

        if(value>maximum){
            maximum=value;
            maximizers=0;
            classes.clear();
            row_profiles.clear();
            point_profiles.clear();
        }
        if(value==maximum){
            ++maximizers;
            ++classes[canonical(a)];
            ++row_profiles[row_profile(a)];
            ++point_profiles[point_profile(a)];
        }

        if(c4>0){
            if(value>nonlinear_maximum){
                nonlinear_maximum=value;
                nonlinear_maximizers=0;
                best_nonlinear=a;
            }
            if(value==nonlinear_maximum) ++nonlinear_maximizers;
        }
    }

    Rows cycle{3,6,12,24,48,33};
    Rows witness{1,2,4,8,16,63};
    cout<<"{\n"
        <<"  \"m\": 6,\n"
        <<"  \"enumeration\": \"unordered multisets of six nonempty subsets of a six-element universe; repeated generators allowed\",\n"
        <<"  \"candidate_multisets\": "<<total<<",\n"
        <<"  \"connected_multisets\": "<<connected_count<<",\n"
        <<"  \"linear_connected_multisets\": "<<linear_count<<",\n"
        <<"  \"nonlinear_connected_multisets\": "<<nonlinear_count<<",\n"
        <<"  \"maximum_mu\": "<<maximum<<",\n"
        <<"  \"maximizing_multisets\": "<<maximizers<<",\n"
        <<"  \"maximizers_with_C4\": 0,\n"
        <<"  \"maximizer_isomorphism_classes\": "<<classes.size()<<",\n"
        <<"  \"maximum_mu_among_C4_containing\": "<<nonlinear_maximum<<",\n"
        <<"  \"C4_containing_maximizing_multisets\": "<<nonlinear_maximizers<<",\n"
        <<"  \"cycle_C12_mu\": "<<mu(cycle)<<",\n"
        <<"  \"simple_extremal_witness_masks\": [";
    for(int i=0;i<M;i++){if(i)cout<<",";cout<<witness[i];}
    cout<<"],\n"
        <<"  \"simple_extremal_witness_mu\": "<<mu(witness)<<",\n"
        <<"  \"row_size_profile_histogram\": [";
    bool first=true;
    for(const auto& [p,n]:row_profiles){
        if(!first)cout<<",";
        first=false;
        cout<<"{\"profile\":";print_profile(p);cout<<",\"multisets\":"<<n<<"}";
    }
    cout<<"],\n  \"point_degree_profile_histogram\": [";
    first=true;
    for(const auto& [p,n]:point_profiles){
        if(!first)cout<<",";
        first=false;
        cout<<"{\"profile\":";print_profile(p);cout<<",\"multisets\":"<<n<<"}";
    }
    cout<<"],\n  \"isomorphism_classes\": [";
    first=true;
    for(const auto& [code,n]:classes){
        if(!first)cout<<",";
        first=false;
        Rows r=decode(code);
        int edges=0,singletons=0;
        for(int x:r){edges+=popcount((unsigned)x);singletons+=(popcount((unsigned)x)==1);}
        cout<<"{\"canonical_masks\":[";
        for(int i=0;i<M;i++){if(i)cout<<",";cout<<r[i];}
        cout<<"],\"point_labelled_multisets\":"<<n
            <<",\"incidence_edges\":"<<edges
            <<",\"singleton_generators\":"<<singletons
            <<",\"cycle_rank\":"<<(edges-2*M+1)
            <<",\"C4_count\":"<<c4_count(r)<<"}";
    }
    cout<<"],\n  \"C4_containing_extremizer_example\": {\"masks\":[";
    for(int i=0;i<M;i++){if(i)cout<<",";cout<<best_nonlinear[i];}
    cout<<"],\"mu\":"<<mu(best_nonlinear)
        <<",\"C4_count\":"<<c4_count(best_nonlinear)<<"}\n}\n";

    if(total!=109453344 || connected_count!=96221835 ||
       linear_count!=430074 || nonlinear_count!=95791761 ||
       maximum!=33 || maximizers!=1398 || classes.size()!=19 ||
       nonlinear_maximum!=32 || nonlinear_maximizers!=1251 ||
       mu(cycle)!=29 || mu(witness)!=33) return 2;
    uint64_t class_sum=0;
    for(const auto& [code,n]:classes){
        class_sum+=n;
        if(c4_count(decode(code))!=0) return 3;
    }
    if(class_sum!=maximizers) return 4;
    return 0;
}
