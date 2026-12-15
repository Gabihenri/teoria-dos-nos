#include <bits/stdc++.h>
using namespace std;
struct Candidate{int pattern,index;vector<int>w[3];};
struct Basis{array<array<int,3>,3> row{};array<bool,3> has{};int rank=0;};
static int modp(int x,int p){x%=p;if(x<0)x+=p;return x;}
static int invp(int x,int p){for(int y=1;y<p;y++)if((x*y)%p==1)return y;throw runtime_error("field inverse missing");}
static array<int,3> fox_eval(const vector<int>&w,const array<int,3>&t,int p){
    array<int,3> v={0,0,0};
    array<int,3> ti={invp(t[0],p),invp(t[1],p),invp(t[2],p)};
    int prefix=1;
    for(int x:w){
        int i=abs(x)-1;
        if(x>0)v[i]=modp(v[i]+prefix,p);
        else v[i]=modp(v[i]-prefix*ti[i],p);
        prefix=modp(prefix*(x>0?t[i]:ti[i]),p);
    }
    return v;
}
static Basis make_basis(const vector<array<int,3>>&rows,int p){
    Basis b;
    for(auto v:rows){
        for(int col=0;col<3;col++)if(b.has[col]&&v[col]){
            int q=v[col];
            for(int j=0;j<3;j++)v[j]=modp(v[j]-q*b.row[col][j],p);
        }
        int pivot=-1;for(int j=0;j<3;j++)if(v[j]){pivot=j;break;}
        if(pivot<0)continue;
        int s=invp(v[pivot],p);
        for(int j=0;j<3;j++)v[j]=modp(v[j]*s,p);
        b.row[pivot]=v;b.has[pivot]=true;b.rank++;
    }
    return b;
}
static bool in_span(const Basis&b,array<int,3>v,int p){
    for(int col=0;col<3;col++)if(b.has[col]&&v[col]){
        int q=v[col];
        for(int j=0;j<3;j++)v[j]=modp(v[j]-q*b.row[col][j],p);
    }
    return v[0]==0&&v[1]==0&&v[2]==0;
}
int main(int argc,char**argv){
    if(argc!=2){cerr<<"usage: fox_test output.json\n";return 2;}
    const vector<int> primes={3,5,7,11,13,17};
    const vector<vector<int>> rels={
      {2,-3,-2,3,1,-3,2,3,-2,-1},
      {3,-1,-3,1,2,-1,3,1,-3,-2},
      {1,-2,-1,2,3,-2,1,2,-1,-3}
    };
    int nc;if(!(cin>>nc))return 1;
    vector<Candidate> cand(nc);
    for(auto &c:cand){
        cin>>c.pattern>>c.index;
        for(int j=0;j<3;j++){
            int n;cin>>n;c.w[j].resize(n);
            for(int &x:c.w[j])cin>>x;
        }
    }
    vector<bool> alive(nc,true);
    struct Witness{int pattern,index,p,character_index,relator,rank;array<int,3>t,v;};
    vector<Witness>witnesses;
    long long chars=0,pairs=0;
    for(int p:primes){
        for(int t1=1;t1<p;t1++)for(int t2=1;t2<p;t2++)for(int t3=1;t3<p;t3++){
            chars++;
            array<int,3>t={t1,t2,t3};
            vector<array<int,3>> rows;
            for(const auto&r:rels)rows.push_back(fox_eval(r,t,p));
            Basis basis=make_basis(rows,p);
            for(int ci=0;ci<nc;ci++)if(alive[ci]){
                pairs++;
                for(int j=0;j<3;j++){
                    auto v=fox_eval(cand[ci].w[j],t,p);
                    if(!in_span(basis,v,p)){
                        witnesses.push_back({cand[ci].pattern,cand[ci].index,p,(int)chars,j,basis.rank,t,v});
                        alive[ci]=false;break;
                    }
                }
            }
        }
    }
    vector<vector<int>> survivors(3);
    for(int i=0;i<nc;i++)if(alive[i])survivors[cand[i].pattern].push_back(cand[i].index);
    ofstream out(argv[1]);if(!out)return 3;
    out<<"{\n  \"stage\": \"583-P\",\n";
    out<<"  \"status\": \"complete_finite_character_Fox_Alexander_module_obstruction_test\",\n";
    out<<"  \"method\": \"Specialize the abelianized Fox Jacobian over finite prime fields and test whether each candidate relator derivative vector lies in the row span.\",\n";
    out<<"  \"primes\": [3,5,7,11,13,17],\n";
    out<<"  \"search\": {\"characters_examined\": "<<chars<<", \"candidate_maps\": "<<nc
       <<", \"candidate_character_checks\": "<<pairs<<"},\n";
    out<<"  \"summary\": {\"separated_by_Fox_specialization\": "<<witnesses.size()
       <<", \"not_separated_by_tested_characters\": "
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
           <<",\"prime\":"<<w.p<<",\"character_index\":"<<w.character_index
           <<",\"character\":["<<w.t[0]<<","<<w.t[1]<<","<<w.t[2]<<"]"
           <<",\"relator\":\"R"<<w.relator+1<<"\",\"fox_vector\":["
           <<w.v[0]<<","<<w.v[1]<<","<<w.v[2]<<"],\"row_rank\":"<<w.rank<<"}";
    }
    out<<"],\n  \"mathematical_criterion\": \"If w belongs to the normal closure of the presentation relators, its abelianized Fox derivative vector is a Laurent-polynomial linear combination of the relator derivative rows. Every specialization to a finite field character must therefore lie in the row span of the specialized Fox Jacobian. A row-span failure proves non-membership in the full normal closure.\",\n";
    out<<"  \"limitations\": ["
       <<"\"Only the listed prime fields and nonzero characters are tested; survival does not prove normal-closure membership.\","
       <<"\"This is a necessary-condition obstruction from the Alexander module, not a complete solution to the word problem.\","
       <<"\"The test concerns only the 612 Stage 583-F candidates and does not establish peripheral transport or geometric realization.\"]\n}\n";
    cerr<<"Fox characters="<<chars<<", candidate-character checks="<<pairs
        <<", separated="<<witnesses.size()<<", survivors="
        <<survivors[0].size()+survivors[1].size()+survivors[2].size()<<"\n";
}
