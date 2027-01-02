#define main haruhi_geometry_main
#include "oracle-rank-adj-dynamic.cpp"
#undef main
int main(int argc,char**argv){
 require(argc==7,"usage: resources adjacency triples pattern position depth-two-prefix-file");
 loadAllowed(argv[1]);loadAdj(argv[2]);loadTriple(argv[3]);pattern=stoi(argv[4]);dynamicPos=stoi(argv[5]);loadOrdered(argv[6]);require(prefixDepth==2,"depth two input");
 rankOf.resize(10000);for(int i=0;i<int(rankOf.size());++i)rankOf[i]=i;
 vector<int> js{3,pattern?4:5};set<OrderedPrefix> table(orderedPrefixes.begin(),orderedPrefixes.end());
 uint64_t checked=0,added=0;
 for(auto t:orderedPrefixes)if(t[7]==2){
  RankSignature sig{};for(int i=0;i<3;++i)sig[i]=t[i];sort(sig.begin(),sig.begin()+3);auto at=allowedNext.find(sig);require(at!=allowedNext.end(),"input prefix subset");
  trace={{0,t[0]},{0,t[1]},{0,t[2]}};seamTrace={t[4],t[5]};
  for(int r:at->second)for(int j:js){++checked;if(!dynamicPrefixAllowed(r,j))continue;OrderedPrefix u=t;u[3]=r;u[6]=j;u[7]=3;require(table.insert(u).second,"unique extended prefix");++added;}
 }
 for(auto t:table)for(int i=0;i<8;++i)cout<<t[i]<<(i==7?'\n':'\t');
 cerr<<"checked extensions "<<checked<<" depth3 accepted "<<added<<" total table "<<table.size()<<endl;
}
