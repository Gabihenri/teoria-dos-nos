#include <bits/stdc++.h>
using namespace std;
using Mat=array<int,4>;
struct Candidate{int pattern,index;vector<int>w[3];};
static int gf_mul(int a,int b){
    int r=0;
    for(int i=0;i<3;i++)if((b>>i)&1)r^=(a<<i);
    for(int k=5;k>=3;k--)if((r>>k)&1)r^=(0b1011<<(k-3));
    return r&7;
}
static int gf_inv(int a){
    if(!a)throw runtime_error("zero has no inverse");
    for(int b=1;b<8;b++)if(gf_mul(a,b)==1)return b;
    throw runtime_error("GF(8) inverse missing");
}
static Mat normalize(Mat m){
    int first=0;for(int x:m)if(x){first=x;break;}
    if(!first)throw runtime_error("zero matrix");
    int s=gf_inv(first);for(int &x:m)x=gf_mul(x,s);
    return m;
}
static Mat product(const Mat&a,const Mat&b){
    return normalize({
      gf_mul(a[0],b[0])^gf_mul(a[1],b[2]),
      gf_mul(a[0],b[1])^gf_mul(a[1],b[3]),
      gf_mul(a[2],b[0])^gf_mul(a[3],b[2]),
      gf_mul(a[2],b[1])^gf_mul(a[3],b[3])
    });
}
static uint32_t encode(int a,int b,int c,int n){return (uint32_t)((a*n+b)*n+c);}
int main(int argc,char**argv){
    if(argc!=2){cerr<<"usage: psl28_test output.json\n";return 2;}
    set<Mat> elements;
    for(int a=0;a<8;a++)for(int b=0;b<8;b++)for(int c=0;c<8;c++)for(int d=0;d<8;d++){
        if((gf_mul(a,d)^gf_mul(b,c))==0)continue;
        elements.insert(normalize({a,b,c,d}));
    }
    vector<Mat> mats(elements.begin(),elements.end());
    const int N=(int)mats.size();
    map<Mat,int> id;for(int i=0;i<N;i++)id[mats[i]]=i;
    Mat identity=normalize({1,0,0,1});int e=id.at(identity);
    vector<vector<unsigned short>> mul(N,vector<unsigned short>(N));
    vector<unsigned short> iv(N);
    for(int i=0;i<N;i++)for(int j=0;j<N;j++)mul[i][j]=id.at(product(mats[i],mats[j]));
    for(int i=0;i<N;i++){
        Mat m=mats[i];
        Mat im=normalize({m[3],m[1],m[2],m[0]});
        iv[i]=id.at(im);
        if(mul[i][iv[i]]!=e||mul[iv[i]][i]!=e){cerr<<"inverse check failed\n";return 3;}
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
    unordered_set<uint32_t> seen;seen.max_load_factor(0.70f);seen.reserve(1000000);
    vector<array<int,3>> reps;vector<unsigned short> orbit_sizes;
    long long pair_count=0,r1_candidates=0,valid=0,nonab=0,ab=0;
    map<int,long long> orbit_hist;
    for(int b=0;b<N;b++)for(int c=0;c<N;c++){
        pair_count++;
        int q1=mul[mul[mul[b][iv[c]]][iv[b]]][c];
        for(int a:centralizer[q1]){
            r1_candidates++;
            int q2=mul[mul[mul[c][iv[a]]][iv[c]]][a];
            if(mul[q2][b]!=mul[b][q2])continue;
            int q3=mul[mul[mul[a][iv[b]]][iv[a]]][b];
            if(mul[q3][c]!=mul[c][q3])continue;
            valid++;
            bool nab=(mul[a][b]!=mul[b][a])||(mul[a][c]!=mul[c][a])||(mul[b][c]!=mul[c][b]);
            if(nab)nonab++;else ab++;
            if(seen.find(encode(a,b,c,N))!=seen.end())continue;
            reps.push_back({a,b,c});
            int orbit=0;
            for(int g=0;g<N;g++){
                int ga=mul[mul[g][a]][iv[g]];
                int gb=mul[mul[g][b]][iv[g]];
                int gc=mul[mul[g][c]][iv[g]];
                if(seen.insert(encode(ga,gb,gc,N)).second)orbit++;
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
    out<<"{\n  \"stage\": \"583-L\",\n";
    out<<"  \"status\": \"complete_PSL28_homomorphism_orbit_test_of_612_candidates\",\n";
    out<<"  \"group\": \"PSL(2,8)\", \"order\": "<<N<<", \"faithful_degree\": 9,\n";
    out<<"  \"search\": {\"ordered_m2_m3_pairs_examined\": "<<pair_count
       <<", \"triples_satisfying_R1_centralizer_condition\": "<<r1_candidates
       <<", \"valid_homomorphisms\": "<<valid<<", \"nonabelian_homomorphisms\": "<<nonab
       <<", \"abelian_homomorphisms\": "<<ab<<", \"simultaneous_conjugacy_orbits\": "<<reps.size()
       <<", \"orbit_coverage\": "<<seen.size()<<", \"candidate_maps\": "<<nc
       <<", \"candidate_orbit_pairs_tested\": "<<candidate_pairs<<"},\n";
    out<<"  \"orbit_size_histogram\": {";bool first=true;
    for(auto [sz,count]:orbit_hist){if(!first)out<<",";first=false;out<<"\""<<sz<<"\":"<<count;}
    out<<"},\n  \"summary\": {\"separated_by_PSL28\": "<<witnesses.size()
       <<", \"not_separated_by_any_PSL28_homomorphism\": "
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
           <<",\"relator\":\"R"<<w.relator+1<<"\",\"nonidentity_matrix\":["
           <<mats[w.image][0]<<","<<mats[w.image][1]<<","<<mats[w.image][2]<<","<<mats[w.image][3]
           <<"],\"nonabelian\":"<<(w.nonab?"true":"false")<<"}";
    }
    out<<"],\n  \"limitations\": ["
       <<"\"A nonidentity image under a valid PSL(2,8) homomorphism proves that the specific candidate does not descend to the presented group.\","
       <<"\"Candidates surviving every PSL(2,8) homomorphism are not thereby proved to descend to the full group.\","
       <<"\"This test concerns only the 612 Stage 583-F survivors and does not classify arbitrary automorphisms or establish peripheral transport or a geometric homeomorphism.\"]\n}\n";
    cerr<<"PSL(2,8) order="<<N<<", homomorphisms="<<valid<<", orbits="<<reps.size()
        <<", candidates="<<nc<<", separated="<<witnesses.size()
        <<", survivors="<<survivors[0].size()+survivors[1].size()+survivors[2].size()
        <<", candidate-orbit checks="<<candidate_pairs<<"\n";
}
