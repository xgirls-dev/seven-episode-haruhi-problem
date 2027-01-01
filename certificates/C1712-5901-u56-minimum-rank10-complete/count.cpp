#include <bits/stdc++.h>
using namespace std;
static unsigned long long dp[7][17][5][57];
int main(int argc,char**argv){if(argc!=2)return 1;ifstream f(argv[1]);vector<array<int,5>> rs;array<int,5>x;while(f>>x[0]>>x[1]>>x[2]>>x[3]>>x[4])rs.push_back(x);if(!f.eof()||rs.size()!=994)return 2;
 sort(rs.begin(),rs.end(),[](auto&a,auto&b){return tie(a[4],a[0],a[1],a[2])<tie(b[4],b[0],b[1],b[2]);});
 set<int> wanted{1,2,3,4,5,7,9,10,11,13,14,15,16,18,19,20,24,28,30,31,56,59,60,62,64,72};dp[0][0][0][0]=1;
 for(int k=rs.size();k>=1;--k){auto a=rs[k-1];int d=a[0],e=a[1],q=a[2];if(wanted.count(k)){unsigned long long total=0;for(int m=1;m<=6;++m)if(56>=m*d&&16>=m*e&&4>=m*q)for(int z=0;z<=4-m*q;++z)total+=dp[6-m][16-m*e][z][56-m*d];cout<<k<<" "<<total<<"\n";}
  for(int i=1;i<=6;++i)for(int j=e;j<=16;++j)for(int z=q;z<=4;++z)for(int u=d;u<=56;++u)dp[i][j][z][u]+=dp[i-1][j-e][z-q][u-d];
 }
}
