#include <bits/stdc++.h>
using namespace std;
using Perm=array<int,6>;
int main(int argc,char**argv){
    if(argc!=2){cerr<<"usage: s6_enum output.json\n";return 2;}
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

    vector<array<int,3>> homs;
    vector<unsigned char> nonab;
    long long pair_count=0, r1_candidates=0;
    long long abelian=0, nonabelian=0;
    for(int b=0;b<N;b++)for(int c=0;c<N;c++){
        pair_count++;
        int q1=mul[mul[mul[b][iv[c]]][iv[b]]][c];
        for(int a:centralizer[q1]){
            r1_candidates++;
            int q2=mul[mul[mul[c][iv[a]]][iv[c]]][a];
            if(mul[q2][b]!=mul[b][q2])continue;
            int q3=mul[mul[mul[a][iv[b]]][iv[a]]][b];
            if(mul[q3][c]!=mul[c][q3])continue;
            bool nab=(mul[a][b]!=mul[b][a])||
                     (mul[a][c]!=mul[c][a])||
                     (mul[b][c]!=mul[c][b]);
            homs.push_back({a,b,c});
            nonab.push_back(nab);
            if(nab)nonabelian++;else abelian++;
        }
    }
    ofstream out(argv[1]);
    if(!out)return 3;
    out<<"{\n";
    out<<"  \"stage\": \"583-H\",\n";
    out<<"  \"status\": \"complete_exhaustive_S6_homomorphism_enumeration_by_centralizers\",\n";
    out<<"  \"group\": \"S6\",\n";
    out<<"  \"search\": {\"permutations\": "<<N
       <<", \"all_ordered_m2_m3_pairs_examined\": "<<pair_count
       <<", \"triples_satisfying_R1_centralizer_condition\": "<<r1_candidates
       <<", \"valid_homomorphisms\": "<<homs.size()
       <<", \"nonabelian_homomorphisms\": "<<nonabelian
       <<", \"abelian_homomorphisms\": "<<abelian<<"},\n";
    out<<"  \"homomorphism_assignment_indices\": [";
    for(size_t i=0;i<homs.size();i++){
        if(i)out<<",";
        long long idx=(long long)homs[i][0]*N*N+(long long)homs[i][1]*N+homs[i][2];
        out<<idx;
    }
    out<<"],\n";
    out<<"  \"homomorphisms\": [";
    for(size_t i=0;i<homs.size();i++){
        if(i)out<<",";
        out<<"["<<homs[i][0]<<","<<homs[i][1]<<","<<homs[i][2]<<"]";
    }
    out<<"],\n";
    out<<"  \"nonabelian_flags\": [";
    for(size_t i=0;i<nonab.size();i++){if(i)out<<",";out<<(nonab[i]?"true":"false");}
    out<<"],\n";
    out<<"  \"completeness_argument\": \"For each ordered pair (b,c) in S6 x S6, the first relator is [b c^-1 b^-1 c, a]. Thus every homomorphism must have a in the explicitly enumerated centralizer of q=b c^-1 b^-1 c. Every such a is then checked against the second and third relators. No triple is omitted.\",\n";
    out<<"  \"limitations\": ["
       <<"\"This stage enumerates homomorphisms only; it does not yet test the 612 Stage 583-F candidate maps against S6.\","
       <<"\"The absence of an S6 obstruction would not prove descent to the presented group.\","
       <<"\"No full normal-closure membership, peripheral transport, or geometric homeomorphism conclusion is established.\"]\n";
    out<<"}\n";
    cerr<<"S6 permutations="<<N<<", pairs="<<pair_count
        <<", R1-centralizer triples="<<r1_candidates
        <<", homomorphisms="<<homs.size()<<", nonabelian="<<nonabelian
        <<", abelian="<<abelian<<"\n";
}
