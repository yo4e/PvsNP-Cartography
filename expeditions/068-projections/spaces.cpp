// RREF through 1. Count output spaces admitting an adjacent quartic term.
#include <algorithm>
#include <array>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>
using namespace std;
using Row = array<int,4>;
int xp[4094], lg[2048], frob[2048][11];
void require(bool ok) { if (!ok) throw logic_error("census invariant"); }
int mul(int x,int y) { return x && y ? xp[lg[x]+lg[y]] : 0; }
int rank_of(const Row& d, const vector<int>& shifts) {
    Row pivots[4]{};
    int r=0;
    for (int i:shifts) {
        Row v{};
        for (int j=0;j<4;j++) v[j]=frob[d[j]][i];
        for (int j=0;j<4;j++) if (v[j]) {
            if (!pivots[j][j]) {
                int c=xp[2047-lg[v[j]]];
                for (int k=j;k<4;k++) pivots[j][k]=mul(c,v[k]);
                if (++r==4) return r;
                break;
            }
            int c=v[j];
            for (int k=j;k<4;k++) v[k]^=mul(c,pivots[j][k]);
        }
    }
    return r;
}
int rot(int x) { return ((x<<1)&2047)|(x>>10); }
int main() {
    int z=1;
    for (int i=0;i<2047;i++){
        require(!frob[z][0]);
        lg[z]=i; xp[i]=xp[i+2047]=z;
        frob[z][0]=z;
        z=(z<<1)^(z>=1024?2053:0);
    }
    require(z==1);
    for (int x=1;x<=2047;x++) for(int i=1;i<11;i++)
        frob[x][i]=mul(frob[x][i-1],frob[x][i-1]);
    vector<int> masks;
    vector<vector<int>> tests;
    for(int m=1;m<2048;m++) {
        if (__builtin_popcount(unsigned(m))!=4 || !(m&rot(m))) continue;
        int least=m;
        for(int x=rot(m);x!=m;x=rot(x)) least=min(least,x);
        if (m!=least) continue;
        vector<int> s;
        for(int i=0;i<11;i++) if(!(m&(rot(1<<i)|(1<<i)))) s.push_back(i);
        require(s.size()>=4);
        masks.push_back(m);
        tests.push_back(s);
    }
    require(masks.size()==25);
    vector<int> needed;
    for(int j=0;j<int(tests.size());j++) {
        int a=0;
        for(int t:tests[j]) a|=1<<t;
        if(!(a&rot(a)&rot(rot(a))&rot(rot(rot(a))))) needed.push_back(j);
    }
    map<vector<int>,int> counts;
    map<int,Row> examples;
    int total=0;
    for (int a=2;a<2048;a<<=1)
    for (int b=a*2;b<2048;b<<=1)
    for (int c=b*2;c<2048;c<<=1)
    for (int x=a;x<2*a;x+=2)
    for (int y=b;y<2*b;y+=2) if(!(y&a))
    for (int t=c;t<2*c;t+=2) if(!(t&(a|b))) {
        Row d{1,x,y,t};
        vector<int> possible;
        for(int j:needed) {
            int r=rank_of(d,tests[j]);
            require(r>=3);
            if (r<4) {
                possible.push_back(masks[j]);
                examples.emplace(masks[j],d);
            }
        }
        counts[possible]++;
        total++;
    }
    require(total==6347715);
    cout<<"planes through 1 "<<total<<" scaling classes "<<total/15<<"\n";
    int remaining=total-counts[{}];
    cout<<"survivors "<<remaining<<" scaling classes "<<remaining/15<<"\n";
    for(const auto& [key,n]: counts) {
        require(n%15==0);
        cout<<"classes "<<n/15<<" adjacent masks";
        for(int m:key) cout<<" "<<m;
        cout<<"\n";
    }
    for (auto [m,d]:examples) {
        cout<<"witness "<<m;
        for (int x:d) cout<<" "<<x;
        cout<<"\n";
    }
}
