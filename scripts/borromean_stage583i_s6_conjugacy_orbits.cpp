#include <bits/stdc++.h>
using namespace std;
using Perm=array<int,6>;
using Triple=array<unsigned short,3>;
static uint32_t encode(int a,int b,int c){return (uint32_t)((a*720+b)*720+c);}
int main(int argc,char**argv){
    if(argc!=2){cerr<<"usage: s6_orbits output.json\n";return 2;}
    vector<Perm> p;
    Perm z={0,1,2,3,4,5};
    do{p.push_back(z);}while(next_permutation(z.begin(),z.end()));
    const int N=(int)p.size();
    map<Perm,int> id;
    for(int i=0;i<N;i++)id[p[i]]=i;
    vector<vector<unsigned short>> mul(N,vector<unsigned short>(N));
    vector<unsigned short> iv(N);
    for(int i=0;i<N;i++){
        Perm q{};
        for(int k=0;k<6;k++)q[p[i][k]]=k;
        iv[i]=id[q];
        for(int j=0;j<N;j++){
            Perm r{};
            for(int k=0;k<6;k++)r[k]=p[i][p[j][k]];
            mul[i][j]=id[r];
        }
    }
    vector<vector<unsigned short>> centralizer(N);
    for(int q=0;q<N;q++)
        for(int a=0;a<N;a++)
            if(mul[a][q]==mul[q][a])centralizer[q].push_back(a);

    unordered_set<uint32_t> seen;
    seen.max_load_factor(0.70f);
    seen.reserve(3000000);
    vector<Triple> reps;
    vector<unsigned short> orbit_sizes;
    long long pairs=0,r1_candidates=0,valid=0,nonab=0,ab=0;
    map<int,long long> orbit_hist;
    for(int b=0;b<N;b++)for(int c=0;c<N;c++){
        pairs++;
        int q1=mul[mul[mul[b][iv[c]]][iv[b]]][c];
        for(int a:centralizer[q1]){
            r1_candidates++;
            int q2=mul[mul[mul[c][iv[a]]][iv[c]]][a];
            if(mul[q2][b]!=mul[b][q2])continue;
            int q3=mul[mul[mul[a][iv[b]]][iv[a]]][b];
            if(mul[q3][c]!=mul[c][q3])continue;
            valid++;
            bool nab=(mul[a][b]!=mul[b][a])||
                     (mul[a][c]!=mul[c][a])||
                     (mul[b][c]!=mul[c][b]);
            if(nab)nonab++;else ab++;
            uint32_t key=encode(a,b,c);
            if(seen.find(key)!=seen.end())continue;
            reps.push_back({(unsigned short)a,(unsigned short)b,(unsigned short)c});
            int orbit=0;
            for(int g=0;g<N;g++){
                int ga=mul[mul[g][a]][iv[g]];
                int gb=mul[mul[g][b]][iv[g]];
                int gc=mul[mul[g][c]][iv[g]];
                if(seen.insert(encode(ga,gb,gc)).second)orbit++;
            }
            orbit_sizes.push_back((unsigned short)orbit);
            orbit_hist[orbit]++;
        }
    }
    if((long long)seen.size()!=valid){
        cerr<<"orbit coverage mismatch: seen="<<seen.size()<<" valid="<<valid<<"\n";
        return 3;
    }
    ofstream out(argv[1]);
    if(!out)return 4;
    out<<"{\n";
    out<<"  \"stage\": \"583-I\",\n";
    out<<"  \"status\": \"complete_S6_homomorphism_enumeration_modulo_simultaneous_conjugation\",\n";
    out<<"  \"group\": \"S6\",\n";
    out<<"  \"search\": {\"permutations\": "<<N
       <<", \"ordered_m2_m3_pairs_examined\": "<<pairs
       <<", \"triples_satisfying_R1_centralizer_condition\": "<<r1_candidates
       <<", \"valid_homomorphisms\": "<<valid
       <<", \"nonabelian_homomorphisms\": "<<nonab
       <<", \"abelian_homomorphisms\": "<<ab
       <<", \"simultaneous_conjugacy_orbits\": "<<reps.size()
       <<", \"conjugates_covered_by_orbit_partition\": "<<seen.size()<<"},\n";
    out<<"  \"orbit_size_histogram\": {";
    bool first=true;
    for(auto [size,count]:orbit_hist){if(!first)out<<",";first=false;out<<"\""<<size<<"\":"<<count;}
    out<<"},\n";
    out<<"  \"representatives\": [";
    for(size_t i=0;i<reps.size();i++){
        if(i)out<<",";
        out<<"["<<reps[i][0]<<","<<reps[i][1]<<","<<reps[i][2]<<"]";
    }
    out<<"],\n  \"orbit_sizes\": [";
    for(size_t i=0;i<orbit_sizes.size();i++){if(i)out<<",";out<<orbit_sizes[i];}
    out<<"],\n";
    out<<"  \"completeness_argument\": \"The centralizer enumeration covers every homomorphism. Simultaneous conjugation preserves all relators. For each first unseen homomorphism, all 720 conjugates are inserted into the seen set; subsequent members of that orbit are skipped. The final seen-set cardinality equals the independently counted homomorphism total.\",\n";
    out<<"  \"limitations\": ["
       <<"\"This is a quotient of the homomorphism set by simultaneous S6 conjugation, not a quotient of the presented group by its normal closure.\","
       <<"\"No Stage 583 candidate maps have yet been tested against these orbit representatives.\","
       <<"\"Survival of all S6 representations would not prove descent to the presented group.\"]\n";
    out<<"}\n";
    cerr<<"S6 homomorphisms="<<valid<<", nonabelian="<<nonab
        <<", abelian="<<ab<<", conjugacy orbits="<<reps.size()
        <<", orbit coverage="<<seen.size()<<"\n";
}
