// Exact search for (b,a,D)=(5,2,4), including inverse-only error fibers.
// C++17, no external libraries. Output is deterministic JSON.
// Scalar orbits are generated from every pinned degree <= 2 Boolean flag.
// For each flag, enumerate every target-size subset of its zero set, pruning
// only a finite-field linear contradiction or a fully determined seed.
// Default target 16; recorded targets 15 and 14 determine the exact optimum.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <stdexcept>
#include <vector>

using Row = std::array<unsigned char,12>;
static unsigned char mul[32][32], inv[32];
static std::array<int,31> powers;
static std::array<Row,31> equations;
static uint64_t choose_n[33][33];
static const std::array<int,11> exponents = {1,2,3,4,5,6,8,9,10,17,18};
static uint64_t additions=0, contradictions=0, full_rank_checks=0;

void require(bool b,const char *s) { if(!b) throw std::runtime_error(s); }
int multiply(int x,int y) {
  int z=0;
  while(y) { if(y&1) z^=x; y>>=1; x<<=1; if(x&32) x^=0x25; }
  return z;
}
int power(int x,int e) { int z=1; for(;e;e>>=1,x=mul[x][x]) if(e&1) z=mul[z][x]; return z; }
uint32_t rotate_min(uint32_t w) {
  uint32_t best=w;
  for(int i=1;i<31;++i) { w=(w>>1)|((w&1u)<<30); best=std::min(best,w); }
  return best;
}
template <int Variables> struct LinearSystem {
  using Equation = std::array<unsigned char,Variables+1>;
  std::array<Equation,Variables> rows{};
  uint32_t pivots=0;
  int rank=0;
  bool add(Equation row) {
    ++additions;
    for(int c=0;c<Variables;++c) {
      int v=row[c]; if(!v) continue;
      if(pivots&(1u<<c)) {
        for(int j=c+1;j<=Variables;++j) row[j]^=mul[v][rows[c][j]];
        row[c]=0;
      } else {
        for(int j=c;j<=Variables;++j) row[j]=mul[inv[v]][row[j]];
        rows[c]=row; pivots|=1u<<c; ++rank; return true;
      }
    }
    if(row[Variables]) {++contradictions; return false;}
    return true;
  }
  std::array<int,Variables> solution() const {
    std::array<int,Variables> c{};
    for(int i=Variables-1;i>=0;--i) if(pivots&(1u<<i)) {
      int v=rows[i][Variables];
      for(int j=i+1;j<Variables;++j) v^=mul[rows[i][j]][c[j]];
      c[i]=v;
    }
    return c;
  }
};
using System = LinearSystem<11>;
struct Census {
  uint64_t candidate_covers=0, rejected_covers=0, feasible_covers=0;
  uint64_t terminal_contradictions=0, terminal_full_rank=0, terminal_selected=0;
  bool have_witness=false;
  std::array<int,11> witness{};
};
int evaluate(const std::array<int,11>& c,int j) {
  int z=0; for(int i=0;i<11;++i) z^=mul[c[i]][equations[j][i]]; return z;
}
void search(const std::vector<int>& zeros,int pos,int need,const System& s,Census& count) {
  int remain=int(zeros.size())-pos;
  if(need==0) {
    ++count.feasible_covers; ++count.terminal_selected;
    if(!count.have_witness) {count.have_witness=true;count.witness=s.solution();}
    return;
  }
  if(s.rank==11) {
    ++full_rank_checks; ++count.terminal_full_rank;
    auto c=s.solution(); int good=0;
    for(int j=pos;j<int(zeros.size());++j) good+=(evaluate(c,zeros[j])==1);
    uint64_t feasible=choose_n[good][need];
    count.feasible_covers+=feasible;
    count.rejected_covers+=choose_n[remain][need]-feasible;
    if(feasible && !count.have_witness) { count.have_witness=true;count.witness=c; }
    return;
  }
  for(int j=pos;j<=int(zeros.size())-need;++j) {
    System t=s;
    if(t.add(equations[zeros[j]])) search(zeros,j+1,need-1,t,count);
    else {
      ++count.terminal_contradictions;
      count.rejected_covers+=choose_n[int(zeros.size())-j-1][need-1];
    }
  }
}
int main(int argc,char** argv) {
 try {
  int weight_filter=argc>1?std::stoi(argv[1]):0;
  int success_target=argc>2?std::stoi(argv[2]):16;
  require(1<=success_target && success_target<=31,"invalid success target");
  for(int x=0;x<32;++x) for(int y=0;y<32;++y) mul[x][y]=multiply(x,y);
  for(int x=1;x<32;++x) {inv[x]=power(x,30);require(mul[x][inv[x]]==1,"field inverse");}
  int y=1;
  uint32_t distinct=0;
  for(int j=0;j<31;++j) {
    powers[j]=y; distinct|=1u<<y;
    for(int i=0;i<11;++i) equations[j][i]=power(y,exponents[i]);
    equations[j][11]=1; y=mul[y][2];
  }
  require(y==1 && distinct==0xfffffffeu,"generator not primitive");
  // Acceptance and rejection controls use the same elimination template.
  // 058's degree-five erasure certificate has 20 successes; select 16.
  std::vector<int> allowed_five;
  for(int e=1;e<32;++e) if(2*__builtin_popcount(unsigned(e))+__builtin_ctz(unsigned(e))-1<=5) allowed_five.push_back(e);
  require(allowed_five.size()==20,"degree-five spectrum cardinality");
  const std::array<int,16> control_successes={4,5,6,7,8,9,12,13,18,19,20,21,24,25,26,27};
  LinearSystem<20> degree_five;
  for(int x:control_successes) {
    LinearSystem<20>::Equation row{};
    for(int j=0;j<20;++j) row[j]=power(x,allowed_five[j]);
    row[20]=1;
    require(degree_five.add(row),"degree-five positive control rejected");
  }
  auto positive_coeff=degree_five.solution();
  for(int x:control_successes) {
    int v=0;for(int j=0;j<20;++j) v^=mul[positive_coeff[j]][power(x,allowed_five[j])];
    require(v==1,"degree-five positive-control solution failed");
  }
  System conflict; require(conflict.add(equations[0]),"one row rejected");
  Row opposite=equations[0];opposite[11]=0;
  require(!conflict.add(opposite),"contradictory values accepted");
  additions=contradictions=full_rank_checks=0;
  for(int n=0;n<=32;++n) {choose_n[n][0]=1;for(int j=1;j<=n;++j) choose_n[n][j]=(j==n?1:choose_n[n-1][j-1]+choose_n[n-1][j]);}
  std::vector<uint32_t> monomial_words;
  for(int m=1;m<32;++m) if(__builtin_popcount(unsigned(m))<=2) {
    uint32_t word=0;
    for(int j=0;j<31;++j) if((powers[j]&m)==m) word|=1u<<j;
    monomial_words.push_back(word);
  }
  require(monomial_words.size()==15,"quadratic basis");
  std::map<int,int> histogram;
  std::map<uint32_t,int> orbits;
  uint32_t word=0x7fffffffu;
  for(uint32_t c=0;c<(1u<<15);++c) {
    if(c) word^=monomial_words[__builtin_ctz(c)];
    int weight=1+__builtin_popcount(word); ++histogram[weight];
    if(weight<=32-success_target && (!weight_filter || weight==weight_filter)) ++orbits[rotate_min(word)];
  }
  std::vector<uint32_t> reps;
  for(auto [w,n]:orbits) {require(n==31,"flag scalar orbit size"); reps.push_back(w);}
  std::sort(reps.begin(),reps.end(),[](auto x,auto y){int a=__builtin_popcount(x),b=__builtin_popcount(y);return a<b||(a==b&&x<y);});
  uint64_t total_covers=0,total_rejected=0,total_feasible=0;
  std::cout<<"{\n  \"seed_modulus\":37,\"b\":5,\"a\":2,\"D\":4,\"success_target\":"<<success_target<<",\n  \"flag_histogram\":{";
  bool first=true;
  for(auto [w,n]:histogram) {if(!first)std::cout<<",";first=false;std::cout<<"\""<<w<<"\":"<<n;}
  std::cout<<"},\n  \"elimination_controls\":{\"degree_five_16_successes\":true,\"degree_five_rank\":"<<degree_five.rank<<",\"contradictory_values_rejected\":true},\n  \"orbits\":[\n";
  first=true;
  for(uint32_t flag:reps) {
    std::vector<int> zeros;for(int j=0;j<31;++j) if(!(flag&(1u<<j))) zeros.push_back(j);
    Census count;count.candidate_covers=choose_n[zeros.size()][success_target];
    search(zeros,0,success_target,System{},count);
    require(count.candidate_covers==count.rejected_covers+count.feasible_covers,"coverage accounting");
    total_covers+=count.candidate_covers;total_rejected+=count.rejected_covers;total_feasible+=count.feasible_covers;
    if(!first) std::cout<<",\n";
    first=false;
    std::cout<<"    {\"flag_log_mask\":"<<flag<<",\"weight\":"<<(32-zeros.size())
      <<",\"covers\":"<<count.candidate_covers<<",\"rejected\":"<<count.rejected_covers
      <<",\"feasible\":"<<count.feasible_covers<<",\"contradiction_prefixes\":"<<count.terminal_contradictions
      <<",\"full_rank_prefixes\":"<<count.terminal_full_rank<<",\"selected_terminals\":"<<count.terminal_selected;
    if(count.have_witness) {
      std::cout<<",\"witness_coefficients\":[";
      for(int i=0;i<11;++i) {if(i)std::cout<<",";std::cout<<count.witness[i];}std::cout<<"]";
    }
    std::cout<<"}";
  }
  std::cout<<"\n  ],\n  \"totals\":{\"scalar_orbits\":"<<reps.size()<<",\"candidate_covers\":"<<total_covers
    <<",\"rejected_covers\":"<<total_rejected<<",\"feasible_covers\":"<<total_feasible
    <<",\"row_additions\":"<<additions<<",\"contradictions\":"<<contradictions
    <<",\"full_rank_checks\":"<<full_rank_checks<<"}\n}\n";
 } catch(const std::exception& e) {std::cerr<<e.what()<<"\n";return 1;}
}
