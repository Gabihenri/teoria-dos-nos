#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>

using namespace std;

static constexpr int M=6, FULL=(1<<M)-1, N=1<<M;
using Rows=array<int,M>;

static bool connected_and_covering(const Rows& a){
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

static bool has_c4(const Rows& a){
    for(int i=0;i<M;i++) for(int j=i+1;j<M;j++)
        if(popcount((unsigned)(a[i]&a[j]))>=2) return true;
    return false;
}

static pair<int,uint64_t> fibre_statistics(const Rows& a){
    int unions[N];
    uint8_t frequency[N]{};
    unions[0]=0;
    for(int s=1;s<N;s++){
        int bit=s&-s;
        unions[s]=unions[s^bit]|a[countr_zero((unsigned)bit)];
    }
    for(int s=0;s<N;s++) ++frequency[unions[s]];
    int mu=0;
    uint64_t energy=0;
    for(int y=0;y<N;y++) if(frequency[y]){
        ++mu;
        energy+=uint64_t(frequency[y])*(frequency[y]-1)/2;
    }
    return {mu,energy};
}

int main(){
    uint64_t candidates=0, connected=0, c4_families=0;
    uint64_t violations=0, equality=0;
    uint64_t min_energy=UINT64_MAX, max_energy=0;
    Rows min_witness{}, max_witness{};
    int min_mu=0, max_mu=0;
    array<uint64_t,N+1> mu_hist{};
    Rows a{};

    // Every unordered multiset of six nonempty subsets is visited once.
    for(a[0]=1;a[0]<=FULL;a[0]++)
    for(a[1]=a[0];a[1]<=FULL;a[1]++)
    for(a[2]=a[1];a[2]<=FULL;a[2]++)
    for(a[3]=a[2];a[3]<=FULL;a[3]++)
    for(a[4]=a[3];a[4]<=FULL;a[4]++)
    for(a[5]=a[4];a[5]<=FULL;a[5]++){
        ++candidates;
        if(!connected_and_covering(a)) continue;
        ++connected;
        if(!has_c4(a)) continue;
        ++c4_families;

        auto [mu,energy]=fibre_statistics(a);
        ++mu_hist[mu];
        const uint64_t deficit=N-mu;
        if(2*energy<3*deficit) ++violations;
        if(2*energy==3*deficit) ++equality;
        if(energy<min_energy){
            min_energy=energy; min_mu=mu; min_witness=a;
        }
        if(energy>max_energy){
            max_energy=energy; max_mu=mu; max_witness=a;
        }
    }

    const array<uint64_t,N+1> expected = []{
        array<uint64_t,N+1> h{};
        h[2]=1; h[3]=304; h[4]=9760; h[5]=106420;
        h[6]=590040; h[7]=1982436; h[8]=4519738;
        h[9]=7781155; h[10]=10858440; h[11]=12814580;
        h[12]=13120577; h[13]=11898006; h[14]=9838450;
        h[15]=7222960; h[16]=5303535; h[17]=3582237;
        h[18]=2508846; h[19]=1505745; h[20]=1006965;
        h[21]=557040; h[22]=317730; h[23]=117675;
        h[24]=84660; h[25]=42690; h[26]=14040;
        h[27]=2880; h[28]=2880; h[29]=720; h[32]=1251;
        return h;
    }();

    uint64_t hist_sum=accumulate(mu_hist.begin(),mu_hist.end(),uint64_t(0));
    bool ok = candidates==109453344 && connected==96221835 &&
        c4_families==95791761 && violations==0 && equality==30 &&
        min_energy==48 && min_mu==32 && max_energy==1953 &&
        max_mu==2 && mu_hist==expected && hist_sum==c4_families &&
        min_witness==Rows{3,3,5,9,17,33} &&
        max_witness==Rows{63,63,63,63,63,63};

    cout<<"{\n"
        <<"  \"dimension\": 6,\n"
        <<"  \"candidate_multisets\": "<<candidates<<",\n"
        <<"  \"connected_covering_multisets\": "<<connected<<",\n"
        <<"  \"connected_covering_C4_multisets\": "<<c4_families<<",\n"
        <<"  \"mu_histogram\": {";
    bool first=true;
    for(int mu=0;mu<=N;mu++) if(mu_hist[mu]){
        if(!first) cout<<",";
        first=false;
        cout<<"\""<<mu<<"\":"<<mu_hist[mu];
    }
    cout<<"},\n"
        <<"  \"inequality_2E_ge_3deficit_violations\": "<<violations<<",\n"
        <<"  \"equality_cases\": "<<equality<<",\n"
        <<"  \"minimum_energy\": "<<min_energy<<",\n"
        <<"  \"minimum_energy_mu\": "<<min_mu<<",\n"
        <<"  \"minimum_energy_witness_masks\": [";
    for(int i=0;i<M;i++){if(i)cout<<",";cout<<min_witness[i];}
    cout<<"],\n"
        <<"  \"maximum_energy\": "<<max_energy<<",\n"
        <<"  \"maximum_energy_mu\": "<<max_mu<<",\n"
        <<"  \"maximum_energy_witness_masks\": [";
    for(int i=0;i<M;i++){if(i)cout<<",";cout<<max_witness[i];}
    cout<<"]\n}\n";
    return ok?0:2;
}
