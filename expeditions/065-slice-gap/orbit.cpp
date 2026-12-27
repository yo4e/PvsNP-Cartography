// Restrict the 51-dimensional H space on complete zero nine-orbits.
// C++20, ordinary unsigned coefficient bits. No random choices.
#include <algorithm>
#include <array>
#include <cstdint>
#include <bit>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>

namespace {
using namespace std;
using F=uint16_t;
template <typename T> void check(T ok) {
    if (!ok) throw runtime_error("inconsistent orbit check");
}
constexpr int N=512, L=51, D=4;
F mul[N][N], inv[N];
using Row=array<F,L>;
using Small=array<F,D+1>;
vector<int> H;
vector<vector<int>> orbits;
vector<int> triple;
vector<int> exps;
Row values[N];

void setup() {
    int seen[N]={};
    for (int a=0;a<N;++a) {
        for (int b=0;b<N;++b) {
            int m=0;
            for(int i=8;i>=0;--i) {
                m<<=1;
                if (m>=N) m^=529;
                if (b>>i&1) m^=a;
            }
            mul[a][b]=m;
            if (m==1) inv[a]=b;
        }
        check(!a||inv[a]);
    }
    for(int j=1;j<256;++j) {
        int k=popcount(unsigned(j));
        if ((k==1&&j<128)||(k==2&&(j&15))||(k==3&&(j&1))) exps.push_back(j);
    }
    exps.push_back(0);
    check(exps.size()==L);
    for (int x=1;x<N;++x) {
        int t=0;
        for (int j=0;j<9;++j) t=mul[t][t]^x;
        check(t<=1);
        if (t) continue;
        H.push_back(x);
        int power=1;
        F p[256];
        for (int i=0;i<256;++i) {
            p[i]=power;
            power=mul[power][x];
        }
        for (int i=0;i<L;++i) values[x][i]=p[exps[i]];
        if (seen[x]) continue;
        vector<int> cycle;
        int u=x;
        do {
            ++seen[u];
            cycle.push_back(u);
            u=mul[u][u];
        } while(u!=x);
        if(cycle.size()==9) orbits.push_back(cycle);
        else { check(cycle.size()==3 && triple.empty()); triple=cycle; }
    }
    check(H.size()==255&&orbits.size()==28&&triple.size()==3);
}

struct Basis {
    array<Row,L> piv{};
    int rank=0;
    bool insert(Row r) {
        for(int j=0;j<L;++j) if (r[j]) {
            if(j==L-1) return false;
            if(piv[j][j]) {
                const auto &v=mul[r[j]];
                for(int i=j;i<L;++i) r[i]^=v[piv[j][i]];
            } else {
                ++rank;
                const auto &v=mul[inv[r[j]]];
                for(int i=j;i<L;++i) piv[j][i]=v[r[i]];
                return true;
            }
        }
        return true;
    }
    vector<Row> kernel()const {
        vector<Row> out;
        for (int i=0;i<L;++i) if (!piv[i][i]) {
            Row r{};
            r[i]=1;
            for(int j=i-1;j>=0;--j) if(piv[j][j])
                for (int k=j+1;k<=i;++k) r[j]^=mul[piv[j][k]][r[k]];
            out.push_back(r);
        }
        check(out.size()==size_t(L-rank)&&out.back().back()==1);
        return out;
    }
};

using Matrix=vector<Small>;
struct Corner {
    Small piv[D]{};
    int rank=0;
    bool insert(Small r, int d) {
        for(int i=0;i<d;++i) if(r[i]) {
            if(!piv[i][i]) {
                const auto &v=mul[inv[r[i]]];
                for(int j=i;j<=d;++j) piv[i][j]=v[r[j]];
                ++rank;
                return true;
            }
            const auto &v=mul[r[i]];
            for(int j=i;j<=d;++j) r[j]^=v[piv[i][j]];
        }
        return !r[d];
    }
    Small lift(Small x,int d)const {
        int k=d-rank; Small c{};
        c[d]=1;
        for(int j=d-1;j>=0;--j) {
            if(piv[j][j]) {
                for(int i=j+1;i<=d;++i) c[j]^=mul[piv[j][i]][c[i]];
            } else c[j]=x.at(--k);
        }
        check(k==0);
        return c;
    }
    Small reduce(Small r,int d)const {
        int k=0; Small out{};
        for(int i=0;i<d;++i) {
            if(piv[i][i]) {
                const auto &v=mul[r[i]];
                for(int j=i+1;j<=d;++j) r[j]^=v[piv[i][j]];
            } else out[k++]=r[i];
        }
        out[k]=r[d];
        return out;
    }
};

struct Result {int score; Small c;};
// Return a lower bound realized or exceeded by c. If the true maximum
// is >= target, return it exactly. The final witness check establishes
// that the global threshold was reached.
Result maximize(Matrix rows, int d, int target) {
    int fixed=0, m=0;
    for(auto r:rows) {
        int i=0;
        while(i<d&&!r[i]) ++i;
        if(i==d) fixed+=!r[d];
        else rows[m++]=r;
    }
    rows.resize(m);
    Result best{fixed,{}};
    best.c[d]=1;
    if(!d||fixed+m<target) return best;
    if(d==1) {
        int bins[N]={};
        for(auto r:rows) ++bins[mul[inv[r[0]]][r[1]]];
        int arg=max_element(bins,bins+N)-bins;
        best.score+=bins[arg];
        best.c[0]=arg;
        return best;
    }
    target=max(target,fixed+1);
    const int t=target-fixed;
    const int groups=max(1,(t-1)/(d-1)), select=min(t,d);
    // Any candidate reaching target must zero at least select rows
    // within a single group, by pigeonhole.
    for(int h=0;h<groups;h++) {
        int lo=h*m/groups, hi=(h+1)*m/groups;
        auto dfs=[&](auto&& self,Corner c,int start,int left)->void {
            if (left) {
                for(int j=start;j<=hi-left;++j) {
                    Corner next=c;
                    if(next.insert(rows[j],d)) self(self,next,j+1,left-1);
                }
                return;
            }
            check(c.rank>0);
            if(c.rank==d) {
                Small x=c.lift({},d);
                int score=fixed;
                for(int k=0;k<m;++k) {
                    auto r=rows[k];
                    F value=r[d];
                    for(int j=0;j<d;++j) value^=mul[x[j]][r[j]];
                    score+=!value;
                    if(score+m-k-1<target) return;
                }
                if(score>best.score) {
                    best={score,x};
                    target=score+1;
                }
            } else {
                Matrix smaller;
                smaller.reserve(m);
                for(auto r:rows) smaller.push_back(c.reduce(r,d));
                Result br=maximize(smaller,d-c.rank,target-fixed);
                if(br.score+fixed>best.score) {
                    best={br.score+fixed,c.lift(br.c,d)};
                    target=max(target,best.score+1);
                }
            }
        };
        dfs(dfs,Corner{},lo,select);
    }
    return best;
}

int maximum=0;
int eight=0, with_triple=0, nine=0;
int target=80;
void extend(const Basis &B,int start,int k) {
    if(k==8){
        ++eight;
        Basis next=B;
        bool ok=true;
        for(int x:triple) if(!next.insert(values[x])) {ok=false;break;}
        with_triple+=ok;
    }
    if(k==9) {++nine;return;}
    for(int j=start;j<(int)orbits.size();++j) {
        Basis next=B;
        bool ok=true;
        for(int x:orbits[j])
            if(!next.insert(values[x])) {ok=false;break;}
        if(ok) extend(next,j+1,k+1);
    }
}

Row example;
map<int,int> hist;
long long calls=0;
void visit(const Basis &B,int i,int k) {
    if(k==6) ++hist[L-1-B.rank];
    if(k<6) {
        for (int j=i;j<=(int)orbits.size()+k-6;++j) {
            Basis next=B;
            bool ok=true;
            for(int x:orbits[j])
                if(!next.insert(values[x])) {ok=false;break;}
            if(ok) visit(next,j+1,k+1);
        }
        return;
    }
    extend(B,i,k);
    auto K=B.kernel();
    int d=K.size()-1;
    check(d<=D);
    Matrix rows;
    for(int x:H) {
        Small r{};
        for(int j=0;j<=d;++j) {
            F v=0;
            for(int t=0;t<L;++t) v^=mul[values[x][t]][K[j][t]];
            r[j]=v;
        }
        rows.push_back(r);
    }
    ++calls;
    Result best=maximize(rows,d,max(target,maximum+1));
    if(best.score>maximum) {
        maximum=best.score;
        example={};
        for(int j=0;j<=d;++j)
            for(int u=0;u<L;++u) example[u]^=mul[best.c[j]][K[j][u]];
    }
}

}
int main() {
    setup();
    visit(Basis{},0,0);
    check(maximum>=target && example.back()==1);
    int total=0, empty=0;
    for (auto cycle:orbits) {
        int zeros=0;
        for(int y:cycle) {
            int value=0;
            for(int j=0;j<L;++j) value^=mul[values[y][j]][example[j]];
            zeros+=!value;
        }
        empty+=zeros==9;
        total+=zeros;
    }
    for(int y:triple) {
        int value=0;
        for(int j=0;j<L;++j) value^=mul[values[y][j]][example[j]];
        total+=!value;
    }
    check(empty>=6 && total==maximum);
    cout<<"six orbit sets "<<calls<<"\n";
    cout<<"eight orbit sets "<<eight<<"\n";
    cout<<"eight plus triple "<<with_triple<<"\n";
    cout<<"nine orbit sets "<<nine<<"\n";
    cout<<"maximum threshold "<<target<<"\n";
    cout<<"largest zero count "<<maximum<<"\n";
    for(int i=0;i<L;++i) if(example[i]) cout<<"term "<<exps[i]<<" "<<example[i]<<"\n";
    for(const auto& [k,v]:hist) cout<<"dimension "<<k<<" "<<v<<"\n";
}
