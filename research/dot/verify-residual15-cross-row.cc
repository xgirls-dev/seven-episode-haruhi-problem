#define HARUHI_TAIL_HELPERS_ONLY
#include "verify-residual15-optimal-tail.cc"

string spell_suffix(int anchor,const vector<int>& blocks) {
  string word=ps[anchor]+ps[anchor].substr(0,6);
  for(int q:blocks){
    const string& e=ps[q];
    assert(word.substr(word.size()-7)==ps[ie[anchor]]);
    const int w=wt(ps[ie[anchor]],e);
    assert(w>=2);
    const size_t start=word.size()-7+w;
    word+=e.substr(7-w)+e.substr(0,6);
    for(int i=0;i<7;++i)assert(word.substr(start+i,7)==e.substr(i)+e.substr(0,i));
    anchor=q;
  }
  return word;
}

int main(int argc,char**argv) {
  const int startk=argc>1?atoi(argv[1]):1, endk=argc>2?atoi(argv[2]):6;
  if(startk<1||endk>6||startk>endk)return 2;
  controls();
  prep(); plain(0,1,0,9);
  array<array<vector<int>,5>,5040> prev;
  for(int p=0;p<5040;++p)for(int w=2;w<=4;++w)
    for(int q:nexts[ie[p]][w])if(cls[q]!=cls[p])prev[q][w].push_back(p);
  const int expected_total[6][3]={
    {563,2735,12441},{483,2583,11999},{447,2132,9320},
    {417,2006,8552},{399,1542,8573},{0,1197,7580}
  };
  const int expected_saves[]={0,0,0,8,3,1};
  for(int k=startk;k<=endk;++k){
   array<int,5> total{},saved{},phased_saved{};
   for(int h=0;h<4;++h)for(auto es:dear[h]){
    const int s=es.size(), n=s+k;
    Matrix a(n+1,vector<int>(n+1,INF));
    for(int i=k;i<n;++i){
      a[i][n]=0;
      for(int j=k;j<n;++j)if(i!=j)a[i][j]=wt(ps[ie[es[i-k]]],ps[es[j-k]])-2;
    }
    for(int i=0;i<k;++i)a[i][n]=0;
    for(int e:es)used[cls[e]]=true;
    for(int p=0;p<5040;++p){
      if(used[cls[p]]||wt(ps[ie[p]],ps[es[0]])!=5)continue;
      vector<int> arr={p};
      used[cls[p]]=true;
      while(int(arr.size())<k){
       const int last=arr.back(), a0=prev[last][2][0];
       assert(prev[last][2].size()==1);
       if(used[cls[a0]])break;
       used[cls[a0]]=true;arr.push_back(a0);
      }
      if(int(arr.size())==k){
        reverse(arr.begin(),arr.end());
        auto y=arr;y.insert(y.end(),es.begin(),es.end());
        for(int i=0;i<n;++i)for(int j=0;j<n;++j)
          if(i!=j&&(i<k||j<k))a[i][j]=wt(ps[ie[y[i]]],ps[y[j]])-2;
        vector<array<int,7>> phase;
        const auto rem=phase_costs(y,phase);
        for(int w=2;w<=4;++w)for(int q:prev[y[0]][w]){
          if(used[cls[q]])continue;
          for(int j=0;j<n;++j)a[n][j]=wt(ps[ie[q]],ps[y[j]])-2;
          int budget=(s+h)/6+2+w-2;
          ++total[w];
          int prior=a[n][0];
          for(int j=1;j<n;++j)prior+=a[j-1][j];
          assert(prior==budget);
          int phased=INF;
          for(int l=0;l<7;++l)
            phased=min(phased,wt(ps[ie[q]],ps[phase[0][l]])-2+rem[0][l]);
          assert(phased<=budget);
          phased_saved[w]+=phased<budget;
          if(solve(a,budget-1)){
            vector<int> new_order;
            vector<bool> checked(n);
            for(int t=feasible_tour[n];t!=n;t=feasible_tour[t]){
              assert(t>=0&&t<n&&!checked[t]);
              checked[t]=true;
              new_order.push_back(y[t]);
            }
            assert(int(new_order.size())==n);
            const auto before=spell_suffix(q,y), after=spell_suffix(q,new_order);
            assert(before.size()==size_t(13+8*n+budget));
            assert(after.size()<before.size());
            cout<<"shorter "<<k<<" "<<w<<" "<<ps[ie[es.back()]]<<" "<<ps[q]<<" "<<ps[p]
                <<" by "<<before.size()-after.size()<<endl;
            ++saved[w];
          }
        }
      }
      for(int p:arr)used[cls[p]]=false;
    }
    for(int e:es)used[cls[e]]=false;
   }
   for(int w=2;w<=4;++w){
     assert(total[w]==expected_total[k-1][w-2]);
     assert(saved[w]==(w==4?expected_saves[k-1]:0));
     assert(phased_saved[w]==0);
   }
   cout<<"len "<<k;
   for(int w=2;w<=4;++w)cout<<" "<<saved[w]<<"/"<<total[w]<<" phased "<<phased_saved[w];cout<<endl;
  }
}
