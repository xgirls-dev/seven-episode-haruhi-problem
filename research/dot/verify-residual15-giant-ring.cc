#define HARUHI_WHOLE_KERNEL_HELPERS_ONLY
#include "verify-residual15-whole-kernel.cc"

array<vector<int>,5040> outgoing_arcs,incoming_arcs;
array<int,5040> outgoing_mark{},incoming_mark{},stack_store{};
array<int,720> class_mark{};
long long tested=0,degree_fail=0,scc_fail=0,passing=0,borrowed_class_pass=0;
int stamp=0,kernels_seen=0,shorter=0;
vector<int> backward_kernel;

void reach(int source,const array<vector<int>,5040>& arcs,array<int,5040>& seen){
 int n=1;stack_store[0]=source;seen[source]=stamp;
 while(n){
   const int p=stack_store[--n];
   for(const int q:arcs[p])if(!used[cls[q]]&&seen[q]!=stamp){
     seen[q]=stamp;stack_store[n++]=q;
   }
 }
}

void check_rest(){
 // 'used' is the exact set of kernel classes, including the dear suffix.
 const int known=count(used.begin(),used.end(),true);
 assert(known==82);
 array<bool,720> accepted{};
 for(int p=0;p<5040;++p)if(used[cls[p]]){
  ++tested;
  const auto has_interior=[](const vector<int>& neighbors){
    return any_of(neighbors.begin(),neighbors.end(),[](int q){return !used[cls[q]];});
  };
  if(!has_interior(outgoing_arcs[p])||!has_interior(incoming_arcs[p])){
    ++degree_fail;continue;
  }
  ++stamp;
  reach(p,outgoing_arcs,outgoing_mark);
  reach(p,incoming_arcs,incoming_mark);
  int represented=0;
  for(int q=0;q<5040;++q){
    int c=cls[q];
    if(used[c]||class_mark[c]==stamp)continue;
    if(outgoing_mark[q]==stamp&&incoming_mark[q]==stamp){
      class_mark[c]=stamp;
      ++represented;
    }
  }
  if(represented!=720-known){++scc_fail;continue;}
  ++passing;
  accepted[cls[p]]=true;
 }
 const int n=count(accepted.begin(),accepted.end(),true);
 assert(n==82);
 borrowed_class_pass+=n;
}

void (*on_giant_kernel)()=check_rest;

void enumerate_kernels(int last,int rows){
 const size_t size0=backward_kernel.size();
 for(int j=0;j<6&&!used[cls[last]];++j,last=unt[last]){
   used[cls[last]]=true;backward_kernel.push_back(last);
 }
 if(backward_kernel.size()==size0+6){
   if(rows==5){
     vector<int> full(backward_kernel.rbegin(),backward_kernel.rend());
     full.insert(full.end(),es.begin(),es.end());
     ++kernels_seen;
     if(freecut(full))++shorter;
     else on_giant_kernel();
   }else
     for(int q:backward[backward_kernel.back()][3])if(!used[cls[q]])enumerate_kernels(q,rows+1);
 }
 while(backward_kernel.size()>size0){
   used[cls[backward_kernel.back()]]=false;
   backward_kernel.pop_back();
 }
}

void setup_giant_kernel(){
 prep();
 plain(0,1,0,9);
 for(const auto& suf:dear[2])if(suf.size()==52){
   assert(es.empty());
   es=suf;
 }
 assert(es.size()==52 && ps[ie[es.back()]]=="6213540");
 for(int a=0;a<5040;++a){
   unt[tau[a]]=a;
   for(int b=0;b<5040;++b)wtab[a*5040+b]=wt(ps[ie[a]],ps[b]);
   for(int z=2;z<=3;++z)for(int b:nexts[ie[a]][z])if(cls[a]!=cls[b]){
     outgoing_arcs[a].push_back(b);
     incoming_arcs[b].push_back(a);
     if(z==3)backward[b][z].push_back(a);
     else assert(b==tau[a]);
   }
 }
 for(int p:es)used[cls[p]]=true;
 for(int p=0;p<5040;++p)if(!used[cls[p]]&&w(p,es.front())==5)enumerate_kernels(p,1);
}

#ifndef HARUHI_GIANT_RING_HELPERS_ONLY
int main(){
 setup_giant_kernel();
 assert(kernels_seen==24 && shorter==2);
 assert(tested==12628 && degree_fail==3168 && scc_fail==4 && passing==9456);
 assert(borrowed_class_pass==1804);
 cout<<"kernel candidates "<<kernels_seen-shorter<<"\n"
     <<"borrow phases "<<tested<<" degree reject "<<degree_fail
     <<" component reject "<<scc_fail<<" pass "<<passing<<"\n";
 return 0;
}
#endif
