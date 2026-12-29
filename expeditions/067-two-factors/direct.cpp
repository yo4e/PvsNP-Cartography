// Direct check in the 10-space of elements with zero top coordinate.
// No trace normalization, no log table, no division by orbit sizes.
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>

namespace {
constexpr int N=1024;
int beta[N][N], inverse_image[N][2048];

int multiply(int x, int y) {
    int result=0;
    while (y) {
        if (y&1) result ^= x;
        x <<= 1;
        if (x & 2048) x ^= 2053;
        y >>= 1;
    }
    return result;
}

void require(bool condition) {
    if (!condition) throw std::runtime_error("inconsistent extension");
}

int top(int x) {
    int p=1;
    while (2*p<=x) p*=2;
    return p;
}
} // namespace

int main() {
    for (int x=1; x<N; ++x) {
        for (int y=1; y<N; ++y) {
            const int t=multiply(x,multiply(y,x^y));
            beta[x][y]=t;
            int &slot=inverse_image[x][t];
            if (t && slot) require((slot^y)==x);
            slot=y;
        }
    }
    std::array<std::int64_t,8> histogram{};
    std::int64_t total=0, triangles=0;
    for (int a=1; a<N; ++a) {
        const int pa=top(a);
        for (int b=2*pa; b<N; ++b) {
            if (b & pa) continue;
            const int pb=top(b);
            for (int c=2*pb; c<N; ++c) {
                if (c & (pa|pb)) continue;
                const int pc=top(c);
                const int points[]={0,a,b,a^b,c,a^c,b^c,a^b^c};
                int used=0;
                int labels[7]={};
                for (int i=1; i<8; ++i) {
                    int p=(i&1) ? b : a, q=(i&3) ? c : b;
                    int y=inverse_image[points[i]][beta[p][q]];
                    if (!y) continue;
                    if (y&pc) y^=c;
                    if (y&pb) y^=b;
                    if (y&pa) y^=a;
                    require(y!=0);
                    for (int j=0; j<used; ++j) {
                        require(labels[j]!=y);
                        for (int k=0; k<j; ++k)
                            triangles+=((labels[j]^labels[k])==y);
                    }
                    labels[used++]=y;
                }
                ++histogram[used];
                ++total;
            }
        }
    }
    require(total==6347715 && triangles==21483);
    std::cout<<"directions "<<total<<"\ntriangles "<<triangles<<"\nhistogram";
    for (auto n:histogram) std::cout<<" "<<n;
    std::cout<<"\n";
}
