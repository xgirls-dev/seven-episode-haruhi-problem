#define HARUHI_GIANT_RING_HELPERS_ONLY
#include "verify-residual15-giant-ring.cc"

vector<vector<int>> orbits[7];
vector<int> fixed_phase[7];
int candidates=0, layouts=0, no_owned_shift=0;
map<int,int> row_counts, departure_bounds;
using Rows=vector<vector<int>>;

Rows pack_rows(int final_symbol,int borrowed){
 Rows result;
 for(const auto& orbit:orbits[final_symbol]){
  int gap=-1;
  for(int i=0;i<6;++i)if(used[cls[orbit[i]]]&&cls[orbit[i]]!=borrowed){gap=i;break;}
  if(gap<0){result.push_back(orbit);continue;}
  bool in=false;
  for(int i=1;i<=6;++i){
    int p=orbit[(gap+i)%6];
    if(used[cls[p]]&&cls[p]!=borrowed){in=false;continue;}
    if(!in){result.emplace_back();in=true;}
    result.back().push_back(p);
  }
 }
 return result;
}

void audit_one_kernel(){
 ++candidates;
 Rows best;
 int best_color=-1,best_borrow=-1,best_departures=639;
 for(int color=0;color<7;++color){
  vector<int> no_in,no_out;
  auto owned=[&](int q){return !used[cls[q]]&&ps[q][6]-'0'==color;};
  for(int p:fixed_phase[color])if(owned(p)){
   if(none_of(outgoing_arcs[p].begin(),outgoing_arcs[p].end(),owned))no_out.push_back(p);
   if(none_of(incoming_arcs[p].begin(),incoming_arcs[p].end(),owned))no_in.push_back(p);
  }
  auto covers=[&](int p){
   for(int q:no_out)if(find(outgoing_arcs[q].begin(),outgoing_arcs[q].end(),p)==outgoing_arcs[q].end())return false;
   for(int q:no_in)if(find(incoming_arcs[q].begin(),incoming_arcs[q].end(),p)==incoming_arcs[q].end())return false;
   return true;
  };
  bool free_borrow_found=false;
  for(int p=0;p<5040;++p)if(used[cls[p]]&&covers(p)){
    free_borrow_found=true;
    assert(ps[p][6]-'0'!=color);
  }
  no_owned_shift+=free_borrow_found;
  const int lower=max({int(no_in.size()/2),int(no_out.size()/2),!free_borrow_found?1:0});
  best_departures=min(best_departures,lower);
  for(int p:fixed_phase[color])if(used[cls[p]]){
   ++layouts;
   auto found=pack_rows(color,cls[p]);
   if(best.empty()||found.size()<best.size()){
     best=move(found);best_color=color;best_borrow=cls[p];
   }
  }
 }
 ++departure_bounds[best_departures];
 ++row_counts[best.size()];
 assert(best.size()<=120&&best_borrow>=0);
 while(best.size()<120){
  auto it=find_if(best.begin(),best.end(),[](const vector<int>& row){return row.size()>1;});
  assert(it!=best.end());
  const int block=it->back();it->pop_back();best.push_back({block});
 }
 array<bool,720> present{};
 int blk=0,physical=0,borrowed=0;
 for(const auto& row:best){
  assert(!row.empty()&&row.size()<=6);
  for(size_t i=0;i<row.size();++i){
   const int p=row[i],c=cls[p];
   assert(ps[p][6]-'0'==best_color&&!present[c]);
   if(i)assert(w(row[i-1],p)==2);
   present[c]=true;
   ++blk;
   if(used[c]){assert(c==best_borrow);++borrowed;}else ++physical;
  }
 }
 assert(blk==639&&physical==638&&borrowed==1&&best.size()==120);
}

int main(){
 on_giant_kernel=[](){
  if(candidates==0){
   for(int i=0;i<5040;++i){
    const int color=ps[i][6]-'0';
    fixed_phase[color].push_back(i);
    if(ps[i][0]==*min_element(ps[i].begin(),ps[i].begin()+6)){
      vector<int> orbit;
      for(int q=i,j=0;j<6;++j,q=tau[q])orbit.push_back(q);
      orbits[color].push_back(move(orbit));
    }
   }
   for(int s=0;s<7;++s)assert(fixed_phase[s].size()==720&&orbits[s].size()==120);
  }
  audit_one_kernel();
 };
 setup_giant_kernel();
 assert(kernels_seen==24&&shorter==2&&candidates==22&&layouts==12628);
 assert((row_counts==map<int,int>{{107,16},{112,6}}));
 assert(no_owned_shift==0 && (departure_bounds==map<int,int>{{1,16},{4,6}}));
 cout<<"kernels "<<candidates<<", single-symbol placements "<<layouts
     <<", kernel-symbol pairs with unresolved free-borrow repair "<<no_owned_shift<<"\n";
 for(auto [d,k]:departure_bounds)cout<<"owned phase departures at least "<<d<<" in "<<k<<" kernels\n";
 return 0;
}
