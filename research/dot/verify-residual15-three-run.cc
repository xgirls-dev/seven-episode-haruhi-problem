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
Hit brute_cut(const vector<int>& y,int a){
 Hit out{0,0,0};
 for(int i=1;i+1<int(y.size());++i)
  for(int j=i+1;j<int(y.size());++j){
   int save=w(a,y[0])+w(y[i-1],y[i])+w(y[j-1],y[j])
           -w(a,y[j])-w(y.back(),y[i])-w(y[j-1],y[0]);
   if(save>out.save)out={save,i,j};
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
 long long hx[5][5]{},nx[5][5]{},fresh[5][5]{},checked=0;
 for(int h=0;h<4;++h)for(auto es:dear[h]){
  for(int e:es)used[cls[e]]=true;
  for(int p=0;p<5040;++p){
   if(used[cls[p]]||w(p,es.front())!=5)continue;
   vector<int> row={p};used[cls[p]]=true;
   for(int len=1;len<=6;++len){
     int arow=row.back();
     auto process=[&](const vector<int>& earlier,int middle){
       vector<int> y(earlier.rbegin(),earlier.rend());
       y.insert(y.end(),row.rbegin(),row.rend());
       y.insert(y.end(),es.begin(),es.end());
       for(int u=2;u<=4;++u)for(int a:prev[y.front()][u])if(!used[cls[a]]){
         ++nx[middle][u];
         auto hit=cut(y,a);
         if((nx[middle][u]%1024)==1 || hit.save){
           assert(hit.save==brute_cut(y,a).save);
           ++checked;
         }
         if(hit.save){
           ++hx[middle][u];
           vector<int> reorder(y.begin()+hit.j,y.end());
           reorder.insert(reorder.end(),y.begin()+hit.i,y.begin()+hit.j);
           reorder.insert(reorder.end(),y.begin(),y.begin()+hit.i);
           const auto before=word(a,y),after=word(a,reorder);
           assert(before.size()==after.size()+hit.save);
           if(middle){
             const vector<int> one(y.begin()+earlier.size(),y.end());
             if(!cut(one,earlier.front()).save)++fresh[middle][u];
           }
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
  }
  for(int e:es)used[cls[e]]=false;

 }
 const long long expected[3][3]={
   {2309,12195,58465},{43937,229304,1126296},{238670,1255754,6045437}
 };
 const int mval[]={0,3,4};
 for(int k=0;k<3;++k)for(int a=2;a<=4;++a){
   int m=mval[k];
   assert(nx[m][a]==expected[k][a-2]);
   assert(hx[m][a]==(a==4?(m==0?12:m==3?183:860):0));
   assert(fresh[m][a]==(a==4 ? (m==3 ? 183 : m==4 ? 850 : 0) : 0));
   cout<<m<<" "<<a<<" "<<hx[m][a]<<"/"<<nx[m][a]<<" new "<<fresh[m][a]<<endl;
 }
 cout<<"quadratic controls "<<checked<<endl;
 return 0;
}
