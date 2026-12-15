#include <bits/stdc++.h>
using namespace std;
using Mat=array<int,3>;
struct Candidate{int pattern,index;vector<int>w[3];};
static uint32_t encode(int a,int b,int c){return (uint32_t)((a*168+b)*168+c);}
static int parity(int x){return __builtin_popcount((unsigned)x)&1;}
int main(int argc,char**argv){
    if(argc!=2){cerr<<"usage: gl32_test output.json\n";return 2;}
    vector<Mat> mats;
    for(int r0=0;r0<8;r0++)for(int r1=0;r1<8;r1++)for(int r2=0;r2<8;r2++){
        Mat m={r0,r1,r2};bool invertible=true;
        for(int x=1;x<8;x++){
            int y=parity(r0&x)|(parity(r1&x)<<1)|(parity(r2&x)<<2);
            if(y==0){invertible=false;break;}
        }
        if(invertible)mats.push_back(m);
    }
    const int N=(int)mats.size();
    map<Mat,int> id;for(int i=0;i<N;i++)id[mats[i]]=i;
    Mat identity={1,2,4};
    int e=id.at(identity);
    auto product=[&](const Mat&a,const Mat&b){
        Mat c{};
        for(int i=0;i<3;i++){
            int row=0;
            for(int j=0;j<3;j++)if((a[i]>>j)&1)row^=b[j];
            c[i]=row;
        }
        return c;
    };
    vector<vector<unsigned short>> mul(N,vector<unsigned short>(N));
    vector<unsigned short> iv(N);
    for(int i=0;i<N;i++)for(int j=0;j<N;j++)mul[i][j]=id.at(product(mats[i],mats[j]));
    for(int i=0;i<N;i++){
        bool found=false;
        for(int j=0;j<N;j++)if(mul[i][j]==e&&mul[j][i]==e){iv[i]=j;found=true;break;}
        if(!found){cerr<<"inverse missing\n";return 3;}
    }
    vector<vector<unsigned short>> centralizer(N);
    for(int q=0;q<N;q++)for(int a=0;a<N;a++)
        if(mul[a][q]==mul[q][a])centralizer[q].push_back(a);

    int nc;if(!(cin>>nc))return 1;
    vector<Candidate> cand(nc);
    for(auto &c:cand){
        cin>>c.pattern>>c.index;
        for(int j=0;j<3;j++){
            int n;cin>>n;c.w[j].resize(n);
            for(int &x:c.w[j])cin>>x;
        }
    }
    unordered_set<uint32_t> seen;seen.max_load_factor(0.70f);seen.reserve(200000);
    vector<array<int,3>> reps;vector<unsigned short> orbit_sizes;
    long long pairs=0,r1triples=0,valid=0,nonab=0,ab=0;
    map<int,long long> orbit_hist;
    for(int b=0;b<N;b++)for(int c=0;c<N;c++){
        pairs++;
        int q1=mul[mul[mul[b][iv[c]]][iv[b]]][c];
        for(int a:centralizer[q1]){
            r1triples++;
            int q2=mul[mul[mul[c][iv[a]]][iv[c]]][a];
            if(mul[q2][b]!=mul[b][q2])continue;
            int q3=mul[mul[mul[a][iv[b]]][iv[a]]][b];
            if(mul[q3][c]!=mul[c][q3])continue;
            valid++;
            bool nab=(mul[a][b]!=mul[b][a])||(mul[a][c]!=mul[c][a])||(mul[b][c]!=mul[c][b]);
            if(nab)nonab++;else ab++;
            if(seen.find(encode(a,b,c))!=seen.end())continue;
            reps.push_back({a,b,c});
            int orbit=0;
            for(int g=0;g<N;g++){
                int ga=mul[mul[g][a]][iv[g]];
                int gb=mul[mul[g][b]][iv[g]];
                int gc=mul[mul[g][c]][iv[g]];
                if(seen.insert(encode(ga,gb,gc)).second)orbit++;
            }
            orbit_sizes.push_back((unsigned short)orbit);orbit_hist[orbit]++;
        }
    }
    if((long long)seen.size()!=valid){cerr<<"orbit coverage mismatch\n";return 4;}
    auto eval=[&](const vector<int>&w,const array<int,3>&ass){
        int v=e;
        for(int x:w){int g=ass[abs(x)-1];v=mul[v][x>0?g:iv[g]];}
        return v;
    };
    struct Witness{int pattern,index,orbit,relator,image;array<int,3>ass;bool nonab;};
    vector<Witness>witnesses;
    vector<vector<int>> survivors(3);
    long long candidate_pairs=0;
    for(const auto &c:cand){
        bool separated=false;
        for(int oi=0;oi<(int)reps.size();oi++){
            candidate_pairs++;
            const auto &ass=reps[oi];
            for(int j=0;j<3;j++){
                int image=eval(c.w[j],ass);
                if(image!=e){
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
    ofstream out(argv[1]);if(!out)return 5;
    out<<"{\n  \"stage\": \"583-K\",\n";
    out<<"  \"status\": \"complete_GL32_homomorphism_orbit_test_of_612_candidates\",\n";
    out<<"  \"group\": \"GL(3,2)\", \"isomorphic_to\": \"PSL(2,7)\", \"order\": "<<N<<", \"faithful_degree\": 7,\n";
    out<<"  \"search\": {\"ordered_m2_m3_pairs_examined\": "<<pairs
       <<", \"triples_satisfying_R1_centralizer_condition\": "<<r1triples
       <<", \"valid_homomorphisms\": "<<valid<<", \"nonabelian_homomorphisms\": "<<nonab
       <<", \"abelian_homomorphisms\": "<<ab<<", \"simultaneous_conjugacy_orbits\": "<<reps.size()
       <<", \"orbit_coverage\": "<<seen.size()<<", \"candidate_maps\": "<<nc
       <<", \"candidate_orbit_pairs_tested\": "<<candidate_pairs<<"},\n";
    out<<"  \"orbit_size_histogram\": {";bool first=true;
    for(auto [sz,count]:orbit_hist){if(!first)out<<",";first=false;out<<"\""<<sz<<"\":"<<count;}
    out<<"},\n  \"summary\": {\"separated_by_GL32\": "<<witnesses.size()
       <<", \"not_separated_by_any_GL32_homomorphism\": "
       <<survivors[0].size()+survivors[1].size()+survivors[2].size()<<"},\n";
    out<<"  \"orbit_representatives\": [";
    for(size_t i=0;i<reps.size();i++){if(i)out<<",";out<<"["<<reps[i][0]<<","<<reps[i][1]<<","<<reps[i][2]<<"]";}
    out<<"],\n  \"orbit_sizes\": [";
    for(size_t i=0;i<orbit_sizes.size();i++){if(i)out<<",";out<<orbit_sizes[i];}
    out<<"],\n  \"per_sign_pattern\": [";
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
           <<",\"relator\":\"R"<<w.relator+1<<"\",\"nonidentity_matrix_rows\":["
           <<mats[w.image][0]<<","<<mats[w.image][1]<<","<<mats[w.image][2]
           <<"],\"nonabelian\":"<<(w.nonab?"true":"false")<<"}";
    }
    out<<"],\n  \"limitations\": ["
       <<"\"A nonidentity image under a valid GL(3,2) homomorphism proves that the specific candidate does not descend to the presented group.\","
       <<"\"Candidates surviving every GL(3,2) homomorphism are not thereby proved to descend to the full group.\","
       <<"\"This test concerns only the 612 Stage 583-F survivors and does not classify arbitrary automorphisms or establish peripheral transport or a geometric homeomorphism.\"]\n}\n";
    cerr<<"GL(3,2) order="<<N<<", homomorphisms="<<valid<<", orbits="<<reps.size()
        <<", candidates="<<nc<<", separated="<<witnesses.size()
        <<", survivors="<<survivors[0].size()+survivors[1].size()+survivors[2].size()
        <<", candidate-orbit checks="<<candidate_pairs<<"\n";
}
