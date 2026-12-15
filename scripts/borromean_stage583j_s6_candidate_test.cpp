#include <bits/stdc++.h>
using namespace std;
using Perm=array<int,6>;
struct Candidate{int pattern,index;vector<int>w[3];};
int main(int argc,char**argv){
    if(argc!=2){cerr<<"usage: s6_candidate_test output.json\n";return 2;}
    int nr;if(!(cin>>nr))return 1;
    vector<array<int,3>> reps(nr);
    for(auto &r:reps)cin>>r[0]>>r[1]>>r[2];
    int nc;if(!(cin>>nc))return 1;
    vector<Candidate> cand(nc);
    for(auto &c:cand){
        cin>>c.pattern>>c.index;
        for(int j=0;j<3;j++){
            int n;cin>>n;c.w[j].resize(n);
            for(int &x:c.w[j])cin>>x;
        }
    }
    vector<Perm> p;Perm z={0,1,2,3,4,5};
    do{p.push_back(z);}while(next_permutation(z.begin(),z.end()));
    const int N=(int)p.size();
    map<Perm,int> id;for(int i=0;i<N;i++)id[p[i]]=i;
    vector<vector<unsigned short>> mul(N,vector<unsigned short>(N));
    vector<unsigned short> iv(N);
    for(int i=0;i<N;i++){
        Perm q{};for(int k=0;k<6;k++)q[p[i][k]]=k;
        iv[i]=id[q];
        for(int j=0;j<N;j++){
            Perm r{};for(int k=0;k<6;k++)r[k]=p[i][p[j][k]];
            mul[i][j]=id[r];
        }
    }
    auto eval=[&](const vector<int>&w,const array<int,3>&ass){
        int v=0;
        for(int x:w){int g=ass[abs(x)-1];v=mul[v][x>0?g:iv[g]];}
        return v;
    };
    struct Witness{int pattern,index,orbit,relator,image;array<int,3>ass;bool nonab;};
    vector<Witness>witnesses;
    vector<vector<int>> survivors(3);
    long long pairs=0;
    for(const auto &c:cand){
        bool separated=false;
        for(int oi=0;oi<nr;oi++){
            pairs++;
            const auto &ass=reps[oi];
            for(int j=0;j<3;j++){
                int image=eval(c.w[j],ass);
                if(image!=0){
                    bool nab=(mul[ass[0]][ass[1]]!=mul[ass[1]][ass[0]])||
                             (mul[ass[0]][ass[2]]!=mul[ass[2]][ass[0]])||
                             (mul[ass[1]][ass[2]]!=mul[ass[2]][ass[1]]);
                    witnesses.push_back({c.pattern,c.index,oi,j,image,ass,nab});
                    separated=true;goto next_candidate;
                }
            }
        }
        next_candidate:
        if(!separated)survivors[c.pattern].push_back(c.index);
    }
    ofstream out(argv[1]);if(!out)return 3;
    out<<"{\n";
    out<<"  \"stage\": \"583-J\",\n";
    out<<"  \"status\": \"complete_S6_simultaneous_conjugacy_orbit_test_of_612_candidates\",\n";
    out<<"  \"search\": {\"S6_homomorphisms\": 2697840, \"simultaneous_conjugacy_orbits\": "<<nr
       <<", \"candidate_maps\": "<<nc<<", \"candidate_orbit_pairs_tested\": "<<pairs<<"},\n";
    out<<"  \"summary\": {\"separated_by_S6\": "<<witnesses.size()
       <<", \"not_separated_by_any_S6_homomorphism\": "
       <<survivors[0].size()+survivors[1].size()+survivors[2].size()<<"},\n";
    out<<"  \"per_sign_pattern\": [";
    for(int k=0;k<3;k++){
        if(k)out<<",";
        out<<"{\"pattern_index\":"<<k<<",\"candidates\":204,\"separated\":"
           <<(204-(int)survivors[k].size())<<",\"survivors\":[";
        for(size_t i=0;i<survivors[k].size();i++){if(i)out<<",";out<<survivors[k][i];}
        out<<"]}";
    }
    out<<"],\n  \"separation_witnesses\": [";
    for(size_t i=0;i<witnesses.size();i++){
        const auto&w=witnesses[i];if(i)out<<",";
        out<<"{\"pattern_index\":"<<w.pattern<<",\"candidate_index_in_stage582\":"<<w.index
           <<",\"orbit_representative_index\":"<<w.orbit
           <<",\"assignment_indices\":["<<w.ass[0]<<","<<w.ass[1]<<","<<w.ass[2]<<"]"
           <<",\"relator\":\"R"<<w.relator+1<<"\",\"nonidentity_image\":[";
        for(int k=0;k<6;k++){if(k)out<<",";out<<p[w.image][k];}
        out<<"],\"nonabelian\":"<<(w.nonab?"true":"false")<<"}";
    }
    out<<"],\n";
    out<<"  \"limitations\": ["
       <<"\"A nonidentity image under a valid S6 homomorphism proves that the specific candidate does not descend to the presented group.\","
       <<"\"Candidates surviving every S6 orbit representative are not thereby proved to descend to the full group.\","
       <<"\"This test concerns only the 612 Stage 583-F survivors and does not classify arbitrary automorphisms or establish peripheral transport or a geometric homeomorphism.\"]\n";
    out<<"}\n";
    cerr<<"S6 orbit reps="<<nr<<", candidates="<<nc<<", separated="<<witnesses.size()
        <<", survivors="<<survivors[0].size()+survivors[1].size()+survivors[2].size()
        <<", candidate-orbit checks="<<pairs<<"\n";
}
