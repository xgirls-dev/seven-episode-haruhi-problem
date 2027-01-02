#define main haruhi_geometry_main
#include "oracle-rank-adj-dynamic-prune.cpp"
#undef main
int main(int argc,char**argv){
 require(argc==6,"usage: resources adjacency triples pattern position");
 loadAllowed(argv[1]);loadAdj(argv[2]);loadTriple(argv[3]);pattern=stoi(argv[4]);dynamicPos=stoi(argv[5]);
 rankOf.resize(10000);for(int i=0;i<int(rankOf.size());++i)rankOf[i]=i;
 require(!allowedFull.empty(),"allowed full");int r0=allowedFull.begin()->at(0);RankSignature start{};start[0]=r0;auto a=allowedNext.at(start);
 vector<int> js{3,pattern?4:5};set<OrderedPrefix> table;
 for(int r1:a)for(int j1:js){trace={{0,r0}};seamTrace.clear();if(!dynamicPrefixAllowed(r1,j1))continue;
  OrderedPrefix key{};key[0]=r0;key[1]=r1;key[4]=j1;key[7]=1;table.insert(key);
  RankSignature sig{};sig[0]=min(r0,r1);sig[1]=max(r0,r1);auto it=allowedNext.find(sig);if(it==allowedNext.end())continue;
  for(int r2:it->second)for(int j2:js){trace={{0,r0},{0,r1}};seamTrace={j1};if(!dynamicPrefixAllowed(r2,j2))continue;
   OrderedPrefix k{};k[0]=r0;k[1]=r1;k[2]=r2;k[4]=j1;k[5]=j2;k[7]=2;table.insert(k);}
 }
 for(auto t:table)for(int i=0;i<8;++i)cout<<t[i]<<(i==7?'\n':'\t');
 cerr<<"dynamic depth-two table entries "<<table.size()<<endl;
}
