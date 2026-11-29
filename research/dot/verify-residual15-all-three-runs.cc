#define HARUHI_TAIL_HELPERS_ONLY
#include "verify-residual15-optimal-tail.cc"
vector<unsigned char> wtab(5040*5040);
inline int w(int a,int b){return wtab[a*5040+b];}
struct Hit {int save,i,j;};
Hit cut(const vector<int>& entries,int anchor){
 const int n=entries.size(),first=entries.front(),last=entries.back(),base=w(anchor,first);
 int val=99,at=-1;Hit out{0,0,0};
 for(int j=2;j<n;++j){
  const int b=entries[j-1],c=entries[j];
  int delta=w(last,b)-w(entries[j-2],b);
  if(delta<val)val=delta,at=j-1;
  int save=base+w(b,c)-w(anchor,c)-w(b,first)-val;
  if(save>out.save)out={save,at,j};
 }
 return out;
}

struct Plan { int gain=-99, i=0,j=0,order=0; };
void extend(Plan& b,int gain,int i,int j,int order){
 if(gain>b.gain)b={gain,i,j,order};
}
// The internal saving is independent of the fixed left anchor. Record
// the best plan for each possible first block before iterating anchors.
vector<Plan> plans(const vector<int>& y){
 int n=y.size(),a=y.front(),c=y.back();
 vector<Plan> b(n);
 b[0].gain=0;
 vector<int> old(n);
 for(int i=1;i<n;++i){
  old[i]=w(y[i-1],y[i]);
  extend(b[i],old[i]-w(c,a),i,n,1); // B,A (also B,C,A or C,A,B)
 }
 for(int i=1;i<n-1;++i){
  int dCA=w(c,y[i]), a0=y[i-1], b0=y[i];
  for(int j=i+1;j<n;++j){
   int b1=y[j-1], c0=y[j], old2=old[i]+old[j];
   const int ac=w(a0,c0);
   extend(b[0],old2-ac-dCA,i,j,2);          // A,C,B
   extend(b[i],old2-w(b1,a)-ac,i,j,3);      // B,A,C
   extend(b[j],old2-dCA-w(b1,a),i,j,4);     // C,B,A
  }
 }
 return b;
}
Plan best(const vector<int>& y,const vector<Plan>& b,int a){
 Plan hit{0,0,0,0};
 const int initial=w(a,y[0]);
 for(size_t f=0;f<y.size();++f){
  int full=initial-w(a,y[f])+b[f].gain;
  if(full>hit.gain){hit=b[f];hit.gain=full;}
 }
 return hit;
}
vector<int> reorder(const vector<int>& y,Plan b){
 vector<int> out;
 auto part=[&](int i,int j){out.insert(out.end(),y.begin()+i,y.begin()+j);};
 const int n=y.size(),i=b.i,j=b.j;
 if(b.order==1){part(i,n);part(0,i);}
 if(b.order==2){part(0,i);part(j,n);part(i,j);}
 if(b.order==3){part(i,j);part(0,i);part(j,n);}
 if(b.order==4){part(j,n);part(i,j);part(0,i);}
 return out;
}
int brute(const vector<int>& y,int a){
 int n=y.size(),n0=w(a,y[0]),out=0;
 for(int i=1;i<n;++i){
  out=max(out,n0+w(y[i-1],y[i])-w(a,y[i])-w(y.back(),y[0]));
  for(int j=i+1;j<n;++j){
   for(int mode=2;mode<=4;++mode){
    auto q=reorder(y,{0,i,j,mode});
    int before=n0,after=w(a,q[0]);
    for(int k=1;k<n;++k){before+=w(y[k-1],y[k]);after+=w(q[k-1],q[k]);}
    out=max(out,before-after);
   }
  }
 }
 return out;
}
string word(int a,const vector<int>& y){
 string t=ps[a]+ps[a].substr(0,6);
 for(int b:y){
   assert(t.substr(t.size()-7)==ps[ie[a]]);
   int z=1;
   while(t.substr(t.size()-(7-z))!=ps[b].substr(0,7-z))++z;
   assert(z==w(a,b)&&z>=2);
   size_t start=t.size()-(7-z);
   t+=ps[b].substr(7-z)+ps[b].substr(0,6);
   for(int i=0;i<7;++i)
     assert(t.substr(start+i,7)==ps[b].substr(i)+ps[b].substr(0,i));
   a=b;
 }
 return t;
}
int main(){
 prep();plain(0,1,0,9);
 for(int a=0;a<5040;++a)for(int b=0;b<5040;++b)wtab[a*5040+b]=wt(ps[ie[a]],ps[b]);
 array<array<vector<int>,5>,5040> prev;
 for(int p=0;p<5040;++p)for(int u=2;u<=4;++u)
   for(int q:nexts[ie[p]][u])if(cls[p]!=cls[q])prev[q][u].push_back(p);
 long long hx[5][5]{},nx[5][5]{},new_cba[5][5]{},checked=0, ptotal[6]{}, pkilled[6]{}, dead[6]{}, full_total[6]{};
 int ti=-1;
 for(int h=0;h<4;++h)for(auto es:dear[h]){
  ++ti;
  for(int e:es)used[cls[e]]=true;
  for(int p=0;p<5040;++p){
   if(used[cls[p]]||w(p,es.front())!=5)continue;
   ++ptotal[ti]; bool any=false,survives=false,full=false;
   vector<int> row={p};used[cls[p]]=true;
   for(int len=1;len<=6;++len){
     int arow=row.back();
     auto process=[&](const vector<int>& earlier,int middle){
       vector<int> y(earlier.rbegin(),earlier.rend());
       y.insert(y.end(),row.rbegin(),row.rend());
       y.insert(y.end(),es.begin(),es.end());
       const auto options=plans(y);
       for(int u=2;u<=4;++u)for(int a:prev[y.front()][u])if(!used[cls[a]]){
         ++nx[middle][u];
         auto hit=best(y,options,a);
         if(middle){
           any=true;
           if(!hit.gain) survives=true;
           if(!hit.gain && len==6 && earlier.size()==6 && u>=3) full=true;
         }
         if((nx[middle][u]%8192)==1){
           assert(hit.gain==brute(y,a));
           ++checked;
         }
         if(hit.gain){
           ++hx[middle][u];
           auto alternative=reorder(y,hit);
           auto check=alternative, sorted=y;
           sort(check.begin(),check.end());sort(sorted.begin(),sorted.end());
           assert(check==sorted);
           assert(word(a,y).size()==word(a,alternative).size()+hit.gain);
           const auto old=cut(y,a);
           if(!old.save)++new_cba[middle][u];
         }
       }
     };
     process({},0);
     for(int middle:{3,4})for(int b:prev[arow][middle]){
       if(used[cls[b]])continue;
       vector<int> earlier={b};used[cls[b]]=true;
       for(int len0=1;len0<=6;++len0){
         process(earlier,middle);
         int e=prev[earlier.back()][2][0];
         if(len0==6||used[cls[e]])break;
         used[cls[e]]=true;earlier.push_back(e);
       }
       for(int e:earlier)used[cls[e]]=false;
     }
     int e=prev[arow][2][0];
     if(len==6||used[cls[e]])break;
     used[cls[e]]=true;row.push_back(e);
   }
   for(int e:row)used[cls[e]]=false;
   if(!any)++dead[ti];
   if(any&&!survives)++pkilled[ti];
   if(full)++full_total[ti];
  }
  for(int e:es)used[cls[e]]=false;

 }
 const long long expected[3][3]={
   {2309,12195,58465},{43937,229304,1126296},{238670,1255754,6045437}
 };
 const int mval[]={0,3,4};
 const int positives[3][3]={{0,0,12},{0,0,582},{0,444,4029}};
 const int new_vs_cba[3][3]={{0,0,0},{0,0,399},{0,444,3169}};
 for(int k=0;k<3;++k)for(int a=2;a<=4;++a){
   int m=mval[k];
   assert(nx[m][a]==expected[k][a-2]);
   assert(hx[m][a]==positives[k][a-2]);
   assert(new_cba[m][a]==new_vs_cba[k][a-2]);


   cout<<m<<" "<<a<<" "<<hx[m][a]<<"/"<<nx[m][a]<<" not CBA "<<new_cba[m][a]<<endl;
 }
 const int phases[]={87,87,107,103,87,103}, full[]={53,53,85,79,53,76};
 for(int i=0;i<6;++i){
   assert(ptotal[i]==phases[i] && dead[i]==0 && pkilled[i]==0 && full_total[i]==full[i]);
   cout<<"phase "<<i<<" "<<ptotal[i]<<" "<<dead[i]<<" "<<pkilled[i]<<" "<<full_total[i]<<endl;
 }
 cout<<"brute controls "<<checked<<endl;
 return 0;
}
