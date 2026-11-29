#define main previous_main
#include "verify-residual15.cc"
#include <numeric>
#include <random>
#undef main
const int INF=10000;
using Matrix=vector<vector<int>>;
struct Assignment {int sum;vector<int> u,v,match;};
Assignment hung(const Matrix &a) {
  int n=a.size();
  vector<int> u(n+1),v(n+1),p(n+1),way(n+1);
  for(int i=1;i<=n;++i) {
    p[0]=i; vector<int> d(n+1,INF*4); vector<char> used(n+1);
    int j=0;
    do {
      used[j]=1;
      int l=p[j],delta=INF*4,k=0;
      for(int t=1;t<=n;++t)if(!used[t]){
        int val=a[l-1][t-1]-u[l]-v[t];
        if(val<d[t])d[t]=val,way[t]=j;
        if(d[t]<delta)delta=d[t],k=t;
      }
      for(int t=0;t<=n;++t) {
        if(used[t])u[p[t]]+=delta,v[t]-=delta;
        else d[t]-=delta;
      }
      j=k;
    }while(p[j]);
    do {int k=way[j];p[j]=p[k];j=k;}while(j);
  }
  vector<int> match(n);
  for(int j=1;j<=n;++j)match[p[j]-1]=j-1;
  int cost=0;
  for(int i=0;i<n;++i) {
    cost+=a[i][match[i]];
    assert(a[i][match[i]]==u[i+1]+v[match[i]+1]);
    for(int j=0;j<n;++j)assert(a[i][j]>=u[i+1]+v[j+1]);
  }
  assert(cost==-v[0]);
  return {cost,u,v,match};
}

int calls;
vector<int> feasible_tour;
bool solve(Matrix &a,int b) {
  ++calls;
  auto d=hung(a);
  if(d.sum>b)return false;
  int n=a.size();
  vector<int> cyc;
  vector<bool> seen(n);
  int floor=0;
  for(int v=0;v<n;++v){
    if(seen[v])continue;
    vector<int> c;
    for(int p=v;!seen[p];p=d.match[p]){
      seen[p]=true; c.push_back(p);
    }
    if(int(c.size())==n){feasible_tour=d.match;return true;}
    vector<bool> part(n);
    for(int p:c)part[p]=true;
    int gap=INF;
    for(int p:c)for(int q=0;q<n;++q)if(!part[q])
      gap=min(gap,a[p][q]-d.u[p+1]-d.v[q+1]);
    floor+=gap;
    if(d.sum+floor>b)return false;
    if(cyc.empty()||c.size()<cyc.size())cyc=c;
  }
  sort(cyc.begin(),cyc.end(),[&](int l,int r){
    auto num=[&](int p){int cnt=0;for(int q=0;q<n;++q)
      if(q!=d.match[p]&&a[p][q]-d.u[p+1]-d.v[q+1]<=b-d.sum)++cnt;return cnt;};
    return num(l)<num(r);
  });
  vector<vector<int>> saved;
  bool found=false;
  for(int p:cyc){
    int q=d.match[p],old=a[p][q]; a[p][q]=INF;
    found=solve(a,b);
    a[p][q]=old;
    if(found)break;
    saved.push_back(a[p]);
    for(int t=0;t<n;++t)if(t!=q)a[p][t]=INF;
  }
  for(int k=0;k<int(saved.size());++k)a[cyc[k]]=move(saved[k]);
  return found;
}
int brute(const Matrix& a) {
  const int n=int(a.size());
  vector<int> p(n-1);
  iota(p.begin(),p.end(),0);
  int best=INF;
  do {
    int at=n-1,cost=0;
    for(int to:p) { cost+=a[at][to]; at=to; }
    best=min(best,cost+a[at][n-1]);
  } while(next_permutation(p.begin(),p.end()));
  return best;
}

void controls() {
  mt19937 gen(6102534);
  for(int i=0;i<300;++i) {
    int n=3+i%6;
    Matrix a(n,vector<int>(n,INF));
    for(int p=0;p<n;++p) for(int q=0;q<n;++q) if(p!=q)
      a[p][q]=q==n-1?0:(gen()%6==0?INF:int(gen()%6));
    const Matrix original=a;
    int exact=brute(a);
    for(int b: {min(20,exact-1),min(20,exact)}) {
      calls=0;
      assert(solve(a,b)==(exact<=b));
      assert(a==original);
    }
  }
}

// Allows every phase of every class, but fixes their original order.
vector<array<int,7>> phase_costs(const vector<int>& es,
                                vector<array<int,7>>& phase) {
  const int n=es.size();
  phase.resize(n);
  vector<array<int,7>> rem(n);
  for(int i=0;i<n;++i) {
    const string& s=ps[es[i]];
    for(int k=0;k<7;++k) phase[i][k]=id.at(s.substr(k)+s.substr(0,k));
  }
  for(int i=n-1;i>=0;--i) for(int k=0;k<7;++k) {
    rem[i][k]=i+1==n?0:INF;
    if(i+1<n) for(int l=0;l<7;++l)
      rem[i][k]=min(rem[i][k],wt(ps[ie[phase[i][k]]],ps[phase[i+1][l]])-2+rem[i+1][l]);
  }
  return rem;
}

#ifndef HARUHI_TAIL_HELPERS_ONLY
int main() {
  controls();
  prep();
  plain(0,1,0,9);
  const vector<int> expected={87,87,107,103,87,103};
  vector<int> counts;
  for(int h=0;h<4;++h) for(const auto& es:dear[h]) {
    const int n=es.size(), budget=(n+h)/6+2;
    vector<array<int,7>> phase;
    const auto rem=phase_costs(es,phase);
    int tested=0, most_nodes=0;
    for(int e:es) used[cls[e]]=true;
    Matrix a(n+1,vector<int>(n+1,INF));
    for(int i=0;i<n;++i) {
      a[i][n]=0;
      for(int q=0;q<n;++q) if(i!=q) {
        a[i][q]=wt(ps[ie[es[i]]],ps[es[q]])-2;
        assert(a[i][q]>=0);
      }
    }
    for(int p=0;p<5040;++p) {
      if(used[cls[p]]||wt(ps[ie[p]],ps[es[0]])!=5) continue;
      for(int q=0;q<n;++q) a[n][q]=wt(ps[ie[p]],ps[es[q]])-2;
      int base=a[n][0];
      for(int i=1;i<n;++i) base+=a[i-1][i];
      assert(base==budget);
      const Matrix original=a;
      calls=0;
      assert(!solve(a,budget-1));
      most_nodes=max(most_nodes,calls);
      assert(a==original);
      assert(solve(a,budget));
      assert(a==original);
      int phased=INF;
      for(int l=0;l<7;++l)
        phased=min(phased,wt(ps[ie[p]],ps[phase[0][l]])-2+rem[0][l]);
      assert(phased==budget);
      ++tested;
    }
    for(int e:es) used[cls[e]]=false;
    cout<<ps[ie[es.back()]]<<" "<<tested<<" "<<most_nodes<<"\n";
    counts.push_back(tested);
  }
  assert(counts==expected);
  return 0;
}
#endif
