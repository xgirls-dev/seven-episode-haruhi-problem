#include <bits/stdc++.h>
using namespace std;
using Mask=array<uint64_t,12>;
struct Shape{string w;Mask normal{},atSeam{};};
vector<string> states;
int O[720],A[720],inverseRelabel[720][720];
vector<Shape> bins[15][15];
void put(Mask &m,int x){m[x/64]|=1ULL<<(x%64);}
bool disjoint(const Mask&a,const Mask&b){
 for(int i=0;i<12;i++)if(a[i]&b[i])return false;
 return true;
}
int main(int argc,char**argv){
 if(argc!=2)return 2;
 string s="123456";do{states.push_back(s);}while(next_permutation(s.begin(),s.end()));
 auto id=[](const string &s){return int(lower_bound(states.begin(),states.end(),s)-states.begin());};
 for(int i=0;i<720;i++){
  s=states[i];O[i]=id(s.substr(1)+s[0]);A[i]=id(s.substr(2)+s[1]+s[0]);
  string inverse="123456";for(int j=0;j<6;j++)inverse[s[j]-'1']='1'+j;
  for(int x=0;x<720;x++){
   string q=states[x];for(char& c:q)c=inverse[c-'1'];
   inverseRelabel[i][x]=id(q);
  }
 }
 ifstream in(argv[1]);int d,m,closes;string w;
 int count=0,retained=0;
 while(in>>d>>m>>w>>closes){
  count++;
  if(d<5)continue;retained++;
  if(d>14||m<0||m>14)return 3;
  vector<int> pts{0};int x=0,def=0;
  for(int j=0;j<(int)w.size();j++){
   def+=5-(w[j]-'0');
   if(j){x=A[x];pts.push_back(x);}
   for(int k=0;k<w[j]-'0';k++){x=O[x];pts.push_back(x);}
  }
  if(def!=d||5+2*d-(int)w.size()!=m)return 4;
  Shape a{w};int seam=A[x];
  for(int x0:pts){
   if(a.normal[x0/64]>>(x0%64)&1)return 5;
   put(a.normal,x0);put(a.atSeam,inverseRelabel[seam][x0]);
  }
  bins[d][m].push_back(move(a));
 }
 if(count!=530866)return 6;
 set<tuple<int,int,string>> words;uint64_t pairs=0,nonoverlap=0;
 for(int d=5;d<=14;d++)for(int e=max(5,19-d);e<=14&&d+e<=24;e++)
 for(int m=0;m<=14;m++)for(int l=max(0,5-m);m+l<=14;l++){
   const auto &a=bins[d][m],&b=bins[e][l]; pairs+=uint64_t(a.size())*b.size();
   for(const auto &x:a)for(const auto &y:b)if(disjoint(x.atSeam,y.normal)){
    nonoverlap++;
    words.emplace(d+e,m+l-5,x.w+y.w);
   }
 }
 for(const auto &[d,m,w]:words)cout<<d<<' '<<m<<' '<<w<<'\n';
 cerr<<"halves "<<count<<" retained "<<retained<<" pairs "<<pairs<<" disjoint "<<nonoverlap<<" words "<<words.size()<<'\n';
}
