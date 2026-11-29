#include <bits/stdc++.h>
using namespace std;
int O[720],A[720],U,L,first; bool gate[25][58][3][3];
bool vis[720];
int best[32];
char steps[721];
long long calls=0;
void dfs(int x,int u,int len){
  ++calls;int v=x,p=0,marked[5];
  for(int l=0;l<=5;l++,v=O[v]){
    if(l&&vis[v])break;
    if(l){vis[v]=true;marked[p++]=v;}
    if(!len&&l!=first)continue;
    int d=u+5-l;
    if(d>U)continue;
    best[d]=max(best[d],len);int loss=4+2*d-len;steps[len]='0'+l;
    auto w=[](int z){return z==5?0:z==4?4:5;};
    const int f=5-(steps[0]-'0'),b=5-l,e=2*d+loss-w(5-f)-w(l);
    if(e>=47&&e<=L&&gate[d][e][min(f,2)][min(b,2)])
      cout<<d<<' '<<loss<<' '<<string_view(steps,len+1)<<' '<<(A[v]==0)<<'\n';
    if(!vis[A[v]]){vis[A[v]]=true;dfs(A[v],d,len+1);vis[A[v]]=false;}
  }
  for(int i=0;i<p;i++)vis[marked[i]]=false;
}
int main(int argc,char**argv){
 if(argc!=5)return 2; first=atoi(argv[3]);
 ifstream input(argv[4]);int d,e,f,b;while(input>>d>>e>>f>>b)gate[d][e][f][b]=true;
 U=atoi(argv[1]);L=atoi(argv[2]);if(U<0||U>24||L<47||L>57)return 2;
 vector<string>a;string s="123456";do{a.push_back(s);}while(next_permutation(s.begin(),s.end()));
 for(int i=0;i<720;i++){s=a[i];O[i]=lower_bound(a.begin(),a.end(),s.substr(1)+s[0])-a.begin();A[i]=lower_bound(a.begin(),a.end(),s.substr(2)+s[1]+s[0])-a.begin();}
 fill(best,best+32,-1);vis[0]=true;dfs(0,0,0);
 cerr<<"calls "<<calls<<" maxima";for(int i=0;i<=U;i++)cerr<<' '<<best[i];cerr<<'\n';
}
