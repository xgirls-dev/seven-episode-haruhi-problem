#include <bits/stdc++.h>
using namespace std;
using Mask=array<uint64_t,12>;
Mask parse(const string&h){
 Mask p{};int n=h.size();
 for(int i=0;n>0;i++,n-=16)p[i]=stoull(h.substr(max(0,n-16),min(n,16)),nullptr,16);
 return p;
}
string hex(const Mask&p){ostringstream s;s<<std::hex;for(int i=11;i>=0;i--){if(i==11)s<<p[i];else s<<setfill('0')<<setw(16)<<p[i];}return s.str();}
int common(const Mask&a,const Mask&b){int z=0;for(int i=0;i<12&&z<2;i++)z+=__builtin_popcountll(a[i]&b[i]);return z;}
int cards(const Mask&a){int z=0;for(auto w:a)z+=__builtin_popcountll(w);return z;}
Mask join(Mask a,const Mask&b){for(int i=0;i<12;i++)a[i]|=b[i];return a;}
using Label=array<uint8_t,7>;
Label labels[5040],reps[720];
int perm[5040][720];
map<Label,int> cl;
Label normal(Label l){rotate(l.begin(),find(l.begin(),l.end(),0),l.end());return l;}
struct Group{int d,u,l;Mask m;};
vector<Group> read(const char*file){
 ifstream is(file);vector<Group> out;string s;
 while(is>>s){replace(s.begin(),s.end(),':',' ');istringstream ss(s);int d,u,l;string h;ss>>d>>u>>l>>h;out.push_back({d,u,l,parse(h)});}
 return out;
}
int main(int argc,char**argv){
 if(argc!=7)return 2;
 const int U=atoi(argv[4]),L=atoi(argv[5]),base=atoi(argv[6]);
 int idx=0;Label a{0,1,2,3,4,5,6};
 do{labels[idx++]=a;auto z=normal(a);auto [it,ins]=cl.emplace(z,cl.size());if(ins)reps[it->second]=z;}while(next_permutation(a.begin(),a.end()));
 for(int i=0;i<5040;i++)for(int k=0;k<720;k++){Label z;for(int j=0;j<7;j++)z[j]=labels[i][reps[k][j]];perm[i][k]=cl.at(normal(z));}
 auto pp=read(argv[1]),cy=read(argv[2]);
 map<pair<int,int>,vector<const Group*>> paths;
 for(const auto &x:pp)paths[{x.u,x.l}].push_back(&x);
 if(pp.empty()||cy.empty())return 3;
 map<tuple<int,int,int>,set<Mask>> uniq;
 for(auto &q:cy){
  auto& us=uniq[{q.d,q.u,q.l}];vector<int> cls;for(int i=0;i<720;i++)if((q.m[i/64]>>(i%64))&1)cls.push_back(i);
  for(int i=0;i<5040;i++){Mask m{};for(int c:cls){int k=perm[i][c];m[k/64]|=1ULL<<(k%64);}us.insert(m);}
 }
 ifstream is(argv[3]);vector<pair<int,Mask>> items;int t;string h;
 while(is>>t>>h)if(t<2)items.emplace_back(t,parse(h));
 long long tests=0,possible=0,raw=0;set<string> hit;
 for(auto &[k,cs]:uniq){
  auto [d,u,l]=k;
  for(int pl=0;pl+l<=L;pl++)for(const auto *ptr:paths[{U-u,pl}]){
   const auto &p=*ptr;
   int D=p.d+d,K=L-l-p.l,C=base-6*D-7*K;
   if(C<0)continue;raw++;
   vector<const Mask*> usable;
   for(auto &[t,r]:items)if((t?K:C)&&common(p.m,r)<=1)usable.push_back(&r);
   Mask optimistic=p.m;
   for(const Mask *r:usable)optimistic=join(optimistic,*r);
   Mask missing{};for(int i=0;i<12;i++)missing[i]=~optimistic[i]; missing[11]&=65535;
   const int nMissing=cards(missing);
   tests+=cs.size();
   if(nMissing>cards(*cs.begin()))continue;
   for(auto &c:cs){
    bool absent=false;
    for(int i=0;i<12;i++)if(missing[i]&~c[i]){absent=true;break;}
    if(absent)continue;
    const int n=common(p.m,c);if(n>1)continue;
    possible++;
    const auto both=join(p.m,c);
    if(720-cards(both)!=5*C+29*K-1+n)abort();
    Mask cover=both;
    for(const Mask *r:usable)if(n?(common(both,*r)<=1):(common(c,*r)<=1))cover=join(cover,*r);
    if(cards(cover)==720)hit.insert(to_string(K)+":"+to_string(D)+":"+hex(p.m)+":"+hex(c));
   }
  }
 }
 cerr<<"buckets "<<raw<<" pairs "<<tests<<" after-optimistic-and-overlap "<<possible<<" coverage "<<hit.size()<<endl;
 for(auto &s:hit)cout<<s<<'\n';
}

