#include <bits/stdc++.h>
using namespace std;

struct Candidate { int pattern, index; vector<int> words[3]; };
struct Witness {
    int pattern, candidate, relator, image;
    array<int,3> assignment;
};

int main(int argc,char**argv) {
    if(argc!=2) { cerr<<"usage: s5_audit output.json\n"; return 2; }
    ios::sync_with_stdio(false); cin.tie(nullptr);

    int count;
    if(!(cin>>count)) return 1;
    vector<Candidate> candidates(count);
    for(auto &c:candidates) {
        cin>>c.pattern>>c.index;
        for(int j=0;j<3;j++) {
            int n; cin>>n; c.words[j].resize(n);
            for(int &x:c.words[j]) cin>>x;
        }
    }

    vector<array<int,5>> permutations;
    array<int,5> p={0,1,2,3,4};
    do { permutations.push_back(p); } while(next_permutation(p.begin(),p.end()));
    const int N=(int)permutations.size();
    map<array<int,5>,int> id;
    for(int i=0;i<N;i++) id[permutations[i]]=i;

    vector<vector<unsigned short>> compose(N,vector<unsigned short>(N));
    vector<unsigned short> inverse(N);
    for(int i=0;i<N;i++) {
        array<int,5> pinv{};
        for(int k=0;k<5;k++) pinv[permutations[i][k]]=k;
        inverse[i]=id[pinv];
        for(int j=0;j<N;j++) {
            array<int,5> z{};
            for(int k=0;k<5;k++) z[k]=permutations[i][permutations[j][k]];
            compose[i][j]=id[z];
        }
    }
    auto evaluate=[&](const vector<int>&word,const array<int,3>&assignment)->int {
        int value=0;
        for(int letter:word) {
            int g=assignment[abs(letter)-1];
            value=compose[value][letter<0?inverse[g]:g];
        }
        return value;
    };

    const vector<int> relators[3]={
        {2,-3,-2,3,1,-3,2,3,-2,-1},
        {3,-1,-3,1,2,-1,3,1,-3,-2},
        {1,-2,-1,2,3,-2,1,2,-1,-3}
    };
    vector<array<int,3>> homomorphisms;
    vector<bool> nonabelian;
    homomorphisms.reserve(70000);
    long long assignments=0;
    int nonabelian_count=0;
    for(int a=0;a<N;a++) for(int b=0;b<N;b++) for(int c=0;c<N;c++,assignments++) {
        array<int,3> assignment={a,b,c};
        bool valid=true;
        for(const auto &r:relators) if(evaluate(r,assignment)!=0) { valid=false; break; }
        if(!valid) continue;
        bool nab=false;
        for(int i=0;i<3;i++) for(int j=i+1;j<3;j++)
            if(compose[assignment[i]][assignment[j]]!=compose[assignment[j]][assignment[i]]) nab=true;
        homomorphisms.push_back(assignment);
        nonabelian.push_back(nab);
        if(nab) nonabelian_count++;
    }

    long long scans=0;
    array<int,3> separated={0,0,0}, survivors_by_pattern={0,0,0};
    vector<vector<int>> survivor_indices(3);
    vector<Witness> witnesses;
    for(const auto &candidate:candidates) {
        bool found=false;
        for(size_t ri=0;ri<homomorphisms.size();ri++) {
            scans++;
            for(int j=0;j<3;j++) {
                int image=evaluate(candidate.words[j],homomorphisms[ri]);
                if(image!=0) {
                    if(!nonabelian[ri]) { cerr<<"abelian representation separated a relator\n"; return 3; }
                    witnesses.push_back({candidate.pattern,candidate.index,j,image,homomorphisms[ri]});
                    found=true;
                    goto next_candidate;
                }
            }
        }
        next_candidate:
        if(found) separated[candidate.pattern]++;
        else {
            survivors_by_pattern[candidate.pattern]++;
            survivor_indices[candidate.pattern].push_back(candidate.index);
        }
    }

    ofstream out(argv[1]);
    if(!out) return 4;
    out<<"{\n";
    out<<"  \"stage\": \"583-F\",\n";
    out<<"  \"status\": \"complete_exhaustive_S5_finite_quotient_test_of_stage583_survivors\",\n";
    out<<"  \"search\": {\"group\": \"S5\", \"permutations\": "<<N
       <<", \"assignments_examined\": "<<(long long)N*N*N
       <<", \"valid_homomorphisms\": "<<homomorphisms.size()
       <<", \"nonabelian_homomorphisms\": "<<nonabelian_count
       <<", \"abelian_homomorphisms\": "<<homomorphisms.size()-nonabelian_count
       <<", \"candidate_representation_scans_until_first_obstruction_or_exhaustion\": "<<scans<<"},\n";
    out<<"  \"summary\": {\"stage583_S4_survivors_tested\": "<<candidates.size()
       <<", \"separated_by_S5\": "<<witnesses.size()
       <<", \"not_separated_by_any_S5_homomorphism\": "
       <<survivors_by_pattern[0]+survivors_by_pattern[1]+survivors_by_pattern[2]
       <<", \"full_normal_closure_membership_decided\": false, \"automorphism_group_classified\": false},\n";
    out<<"  \"per_sign_pattern\": [\n";
    const char* signs[3]={"[1,-1,-1]","[-1,1,-1]","[-1,-1,1]"};
    for(int k=0;k<3;k++) {
        if(k) out<<",\n";
        out<<"    {\"signs\": "<<signs[k]<<", \"candidates\": 228, \"separated\": "
           <<separated[k]<<", \"survivors\": "<<survivors_by_pattern[k]
           <<", \"survivor_candidate_indices_in_stage582\": [";
        for(size_t i=0;i<survivor_indices[k].size();i++) {
            if(i) out<<",";
            out<<survivor_indices[k][i];
        }
        out<<"]}";
    }
    out<<"\n  ],\n  \"separation_witnesses\": [\n";
    for(size_t i=0;i<witnesses.size();i++) {
        const auto &w=witnesses[i];
        if(i) out<<",\n";
        long long assignment_index=(long long)w.assignment[0]*N*N+
                                   (long long)w.assignment[1]*N+w.assignment[2];
        out<<"    {\"sign_pattern_index\": "<<w.pattern
           <<", \"candidate_index_in_stage582\": "<<w.candidate
           <<", \"relator\": \"R"<<w.relator+1
           <<"\", \"homomorphism_assignment_index\": "<<assignment_index
           <<", \"generator_images\": [";
        for(int g=0;g<3;g++) {
            if(g) out<<",";
            out<<"[";
            for(int k=0;k<5;k++) { if(k) out<<","; out<<permutations[w.assignment[g]][k]; }
            out<<"]";
        }
        out<<"], \"nonabelian\": true, \"nonidentity_relator_image\": [";
        for(int k=0;k<5;k++) { if(k) out<<","; out<<permutations[w.image][k]; }
        out<<"]}";
    }
    out<<"\n  ],\n";
    out<<"  \"limitations\": ["
       <<"\"A single valid homomorphism to S5 separating a relator image proves that the specific candidate does not descend to the presented group.\","
       <<"\"The candidates not separated by S5 are not thereby proved to descend; larger finite quotients or normal-closure certificates may separate them.\","
       <<"\"This test concerns only the 684 Stage 583 survivors and does not classify arbitrary automorphisms or establish peripheral transport or a geometric homeomorphism.\"]\n";
    out<<"}\n";
    cerr<<"S5 homomorphisms="<<homomorphisms.size()<<", nonabelian="<<nonabelian_count
        <<", separated="<<witnesses.size()<<", survivors="
        <<survivors_by_pattern[0]+survivors_by_pattern[1]+survivors_by_pattern[2]
        <<", scans="<<scans<<"\n";
}

// Trigger the strengthened S5 witness-validation workflow.
