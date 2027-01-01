#include <algorithm>
#include <array>
#include <charconv>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <string>
#include <tuple>
#include <vector>
using namespace std;
struct P{int d,e,q;uint64_t count;};
constexpr int D=128,E=128,Q=16;
int key(int d,int e,int q){if(d<0||d>=D||e<0||e>=E||q<0||q>=Q)throw 1;return (d*E+e)*Q+q;}
int take(const char *&s,const char*end){int x;auto r=from_chars(s,end,x);if(r.ec!=errc()||r.ptr==s)throw 2;s=r.ptr;if(s!=end&&*s!=' '&&*s!='\t')throw 3;while(s!=end&&(*s==' '||*s=='\t'))++s;return x;}
int main(int argc,char**argv){try{
 if(argc!=7)throw 4;const int width=stoi(argv[5]);const uint64_t expected=stoull(argv[6]);ifstream c(argv[2]);string line;getline(c,line);if(line!="d\te\tq\tcount")throw 5;
 vector<P> ps;int d,e,q;uint64_t n,total=0;set<int> seen;while(c>>d>>e>>q>>n){if(!n||!seen.insert(key(d,e,q)).second)throw 6;ps.push_back({d,e,q,n});total+=n;}if(!c.eof()||total!=expected||(ps.size()!=863&&ps.size()!=994))throw 7;
 sort(ps.begin(),ps.end(),[](auto a,auto b){return tie(a.count,a.d,a.e,a.q)<tie(b.count,b.d,b.e,b.q);});
 vector<int> rid(D*E*Q);for(int i=0;i<(int)ps.size();++i)rid[key(ps[i].d,ps[i].e,ps[i].q)]=i+1;vector<uint64_t> counts(ps.size()+1);vector<bool> need(ps.size()+1);set<vector<int>> cases;
 ifstream scope(argv[3]);getline(scope,line);while(getline(scope,line)){const char*s=line.data(),*end=s+line.size();vector<int> t;for(int i=0;i<width;++i){int z=take(s,end);if(z<1||z>(int)ps.size())throw 8;t.push_back(z);need[z]=true;}if(s!=end||!is_sorted(t.begin(),t.end())||!cases.insert(t).second)throw 9;}
 vector<vector<string>> selected(ps.size()+1);ifstream b(argv[1]);uint64_t off=0;
 while(getline(b,line)){const char*s=line.data(),*end=s+line.size();d=take(s,end);e=take(s,end);q=take(s,end);int rep=take(s,end);(void)take(s,end);if(rep!=0||s==end||find(s,end,' ')!=end||find(s,end,'\t')!=end)throw 10;int r=rid[key(d,e,q)];if(!r)throw 11;++counts[r];if(need[r])selected[r].push_back(to_string(r)+'\t'+to_string(off)+'\t'+to_string(d)+'\t'+to_string(e)+'\t'+to_string(q)+'\t'+string(s,end)+'\n');++off;}
 if(off!=expected||!b.eof())throw 12;for(int i=1;i<(int)counts.size();++i)if(counts[i]!=ps[i-1].count||(need[i]&&selected[i].size()!=counts[i]))throw 13;
 ofstream out(argv[4]);out<<"rank\toffset\td\te\tq\tword\n";uint64_t sw=0;int nr=0;for(int i=1;i<(int)need.size();++i)if(need[i]){++nr;sw+=selected[i].size();for(auto&l:selected[i])out<<l;}if(!out)throw 14;
 cout<<"Complete independently counted rank-word census: "<<off<<" words; "<<nr<<" selected ranks; "<<sw<<" selected words.\n";
 }catch(int t){cerr<<"derive failure "<<t<<'\n';return 1;}}
