#include "u24-geometry.hpp"
#include <sstream>
using namespace u24;
int main(int argc,char**argv){
 require(argc==2,"census");geometry();
 array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
 ifstream f(argv[1]);string l,w;int id,offset,d,e,q,r;bool found=false;
 while(getline(f,l)){istringstream s(l);string h;if(s>>h>>id>>offset>>d>>e>>q>>r>>w&&h=="root"&&id==232){require(offset==17393861&&d==0&&e==0&&q==0&&r==1,"root identity");found=true;break;}}
 require(found,"root found");int state=0;Mask mask{};add(mask,cls[state]);
 auto place=[&](){require(!contains(mask,cls[state]),"repeat");add(mask,cls[state]);};
 for(char c:w){if(c=='A'){state=A[Right][state];place();}else{require(c>='0'&&c<='5',"rank1 token");for(int i=0;i<c-'0';++i){state=O[Right][state];place();}}}
 require(sizeOf(mask)==30,"rank1 class count");
 cout<<"pattern\tshard\tseam\ttarget\trepresentative\n";
 for(int pat=0;pat<2;++pat){map<pair<int,Mask>,int> groups;int z=0;
  for(int j:{3,pat?4:5})for(int tid=0;tid<N;++tid){auto s=states[state],t=states[tid];bool overlap=true;for(int i=0;i<6-j;++i)if(t[i]!=s[j+i])overlap=false;if(!overlap)continue;
   int stream[12]{};for(int i=0;i<6;++i)stream[i]=s[i];for(int i=0;i<j;++i)stream[6+i]=t[6-j+i];
   bool legal=true;for(int i=1;i<j;++i)if(good(stream+i))legal=false;if(!legal)continue;
   int rep=-1;if(!contains(mask,cls[tid])){Mask relabeled{};for(int c=0;c<C;++c)if(contains(mask,c))add(relabeled,normalize[tid][c]);auto [it,newkey]=groups.emplace(make_pair(j,relabeled),z);rep=it->second;}
   cout<<pat<<'\t'<<z<<'\t'<<j<<'\t'<<tid<<'\t'<<rep<<'\n';++z;
  }
  require(z==(pat?52:304)&&groups.size()==(pat?24:150),"orbit census");
 }
}
