#include <bits/stdc++.h>
using namespace std;
struct Candidate{int pattern,index;vector<int>w[3];};
struct Basis{vector<vector<int>> row;vector<unsigned char> has;int rank=0;};
static int idx3(int a,int b,int c,int p){return (a*p+b)*p+c;}
static vector<int> fox_group_algebra(const vector<int>&w,int p){
    int n=p*p*p,D=3*n;
    vector<int>v(D,0);array<int,3>pref={0,0,0};
    for(int x:w){
        int j=abs(x)-1;
        if(x>0)v[j*n+idx3(pref[0],pref[1],pref[2],p)]=(v[j*n+idx3(pref[0],pref[1],pref[2],p)]+1)%p;
        else{
            auto e=pref;e[j]=(e[j]+p-1)%p;
            int k=j*n+idx3(e[0],e[1],e[2],p);
            v[k]=(v[k]+p-1)%p;
        }
        pref[j]=(pref[j]+(x>0?1:p-1))%p;
    }
    return v;
}
static Basis build_basis(const vector<vector<int>>&rels,int p){
    int n=p*p*p,D=3*n;
    Basis b;b.row.assign(D,vector<int>(D,0));b.has.assign(D,0);
    for(int r=0;r<3;r++){
        auto base=fox_group_algebra(rels[r],p);
        for(int a=0;a<p;a++)for(int c=0;c<p;c++)for(int d=0;d<p;d++){
            vector<int>v(D,0);
            for(int block=0;block<3;block++)
                for(int x=0;x<p;x++)for(int y=0;y<p;y++)for(int z=0;z<p;z++){
                    int from=block*n+idx3(x,y,z,p);
                    int to=block*n+idx3((x+a)%p,(y+c)%p,(z+d)%p,p);
                    v[to]=(v[to]+base[from])%p;
                }
            for(int col=0;col<D;col++)if(v[col]){
                if(b.has[col]){
                    int q=v[col];
                    for(int j=col;j<D;j++)if(b.row[col][j])
                        v[j]=(v[j]-q*b.row[col][j]%p+p)%p;
                }else{
                    int s=1;while((s*v[col])%p!=1)s++;
                    for(int j=col;j<D;j++)v[j]=(v[j]*s)%p;
                    b.row[col]=move(v);b.has[col]=1;b.rank++;break;
                }
            }
        }
    }
    return b;
}
static bool in_span(const Basis&b,vector<int>v,int p){
    int D=(int)v.size();
    for(int col=0;col<D;col++)if(b.has[col]&&v[col]){
        int q=v[col];
        for(int j=col;j<D;j++)if(b.row[col][j])
            v[j]=(v[j]-q*b.row[col][j]%p+p)%p;
    }
    for(int x:v)if(x)return false;
    return true;
}
int main(int argc,char**argv){
    if(argc!=2){cerr<<"usage: fox_module_test output.json\n";return 2;}
    const vector<int> primes={2,3,5};
    const vector<vector<int>> rels={
      {2,-3,-2,3,1,-3,2,3,-2,-1},
      {3,-1,-3,1,2,-1,3,1,-3,-2},
      {1,-2,-1,2,3,-2,1,2,-1,-3}
    };
    int nc;if(!(cin>>nc))return 1;
    vector<Candidate>cand(nc);
    for(auto &c:cand){
        cin>>c.pattern>>c.index;
        for(int j=0;j<3;j++){
            int n;cin>>n;c.w[j].resize(n);
            for(int &x:c.w[j])cin>>x;
        }
    }
    vector<bool>alive(nc,true);
    struct Witness{int pattern,index,p,relator,rank;vector<int>fox;};
    vector<Witness>witnesses;
    long long checks=0;
    vector<array<int,3>>field_stats;
    for(int p:primes){
        Basis basis=build_basis(rels,p);
        int n=p*p*p,D=3*n;
        for(int ci=0;ci<nc;ci++)if(alive[ci]){
            for(int j=0;j<3;j++){
                checks++;
                auto v=fox_group_algebra(cand[ci].w[j],p);
                if(!in_span(basis,v,p)){
                    witnesses.push_back({cand[ci].pattern,cand[ci].index,p,j,basis.rank,move(v)});
                    alive[ci]=false;break;
                }
            }
        }
        field_stats.push_back({p,basis.rank,D});
    }
    vector<vector<int>>survivors(3);
    for(int i=0;i<nc;i++)if(alive[i])survivors[cand[i].pattern].push_back(cand[i].index);
    ofstream out(argv[1]);if(!out)return 3;
    out<<"{\n  \"stage\": \"583-Q\",\n";
    out<<"  \"status\": \"complete_finite_abelian_cover_Fox_module_obstruction_test\",\n";
    out<<"  \"method\": \"Project the abelianized Fox Jacobian to F_p[(C_p)^3] and test membership in the F_p-row span of all group translates of the relator derivative rows.\",\n";
    out<<"  \"primes\": [2,3,5],\n  \"module_dimensions\": [";
    for(size_t i=0;i<field_stats.size();i++){if(i)out<<",";out<<field_stats[i][2];}
    out<<"],\n  \"row_ranks\": [";
    for(size_t i=0;i<field_stats.size();i++){if(i)out<<",";out<<field_stats[i][1];}
    out<<"],\n  \"search\": {\"candidate_maps\": "<<nc<<", \"candidate_relator_checks\": "<<checks<<"},\n";
    out<<"  \"summary\": {\"separated_by_Fox_module\": "<<witnesses.size()
       <<", \"not_separated_by_tested_modules\": "<<survivors[0].size()+survivors[1].size()+survivors[2].size()<<"},\n";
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
           <<",\"prime\":"<<w.p<<",\"relator\":\"R"<<w.relator+1
           <<"\",\"row_rank\":"<<w.rank<<",\"fox_vector\":[";
        for(size_t j=0;j<w.fox.size();j++){if(j)out<<",";out<<w.fox[j];}
        out<<"]}";
    }
    out<<"],\n  \"mathematical_criterion\": \"Membership in the normal closure implies that the abelianized Fox derivative vector lies in the module generated by all translates of the relator derivative rows. Projection to F_p[(C_p)^3] preserves this necessary condition. Failure of finite-dimensional row-span membership proves non-membership in the full normal closure.\",\n";
    out<<"  \"limitations\": ["
       <<"\"Only p=2,3,5 are tested; passing these finite group-algebra projections does not prove normal-closure membership.\","
       <<"\"This is a necessary-condition obstruction from finite abelian-cover Alexander modules, not a complete word-problem algorithm.\","
       <<"\"The test concerns only the 612 Stage 583-F candidates and does not establish peripheral transport or geometric realization.\"]\n}\n";
    cerr<<"Fox module checks="<<checks<<", separated="<<witnesses.size()
        <<", survivors="<<survivors[0].size()+survivors[1].size()+survivors[2].size()<<"\n";
}
