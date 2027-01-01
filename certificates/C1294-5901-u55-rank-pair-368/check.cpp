#include "u24-geometry.hpp"
using namespace u24;
struct Word{int rank,off,d,e,q;string w;vector<int> classes;};
array<int,N> qm,bm;
int endState(const Word&r,int s,vector<int>* cs=nullptr,const Mask* used=nullptr){
 int p=s;auto put=[&](){if(cs)cs->push_back(cls[p]);return used&&contains(*used,cls[p]);};
 if(put())return -1;
 for(char c:r.w){
  if(c=='A'){p=A[Right][p];if(put())return -1;}
  else if(c=='B'){p=bm[p];if(put())return -1;}
  else if(c=='q'){p=qm[p];require(!cs||find(cs->begin(),cs->end(),cls[p])!=cs->end(),"q");}
  else{require(c>='0'&&c<='5',"alphabet");for(int j=0;j<c-'0';++j){p=O[Right][p];if(put())return -1;}}
 }return p;
}
int main(int argc,char**argv){
 require(argc==3,"words cases");geometry();array<int,117649> ids{};for(int i=0;i<N;++i)ids[code(states[i])]=i;
 for(int i=0;i<N;++i){auto s=states[i];qm[i]=ids[code({s[1],s[2],s[3],s[4],s[5],s[6],s[0]})];bm[i]=ids[code({s[2],s[3],s[4],s[5],s[1],s[6],s[0]})];require(cls[qm[i]]==cls[i],"q invariant");}
 // Precompute inverse relabel class maps for the normalized traversal.
 vector<array<uint16_t,C>> inv(N);for(int s=0;s<N;++s)for(int c=0;c<C;++c)inv[s][normalize[s][c]]=c;
 map<int,vector<Word>> words;{ifstream f(argv[1]);string h;getline(f,h);Word w;while(f>>w.rank>>w.off>>w.d>>w.e>>w.q>>w.w){w.classes.clear();endState(w,0,&w.classes);sort(w.classes.begin(),w.classes.end());require(adjacent_find(w.classes.begin(),w.classes.end())==w.classes.end()&&int(w.classes.size())==30+11*w.d-6*w.e+5*w.q,"literal mask");words[w.rank].push_back(w);}require(f.eof(),"words");}
 vector<pair<int,int>> pairs;{ifstream f(argv[2]);string h;getline(f,h);int c,d;while(f>>c>>d){require(c<=d,"rank order");pairs.emplace_back(c,d);}require(f.eof(),"cases");}
 cout<<"c_rank\td_rank\tc_words\td_words\tplacement_checks\tstatus"<<endl;
 for(auto[c,d]:pairs){
  uint64_t checks=0;bool found=false;
  for(const Word& cw:words.at(c)){Mask used{};for(int z:cw.classes)add(used,z);
   for(const Word& dw:words.at(d)){
    for(int s=0;s<N;++s){++checks;
#ifdef LITERAL_ORACLE
     bool disj=endState(dw,s,nullptr,&used)>=0;
#else
     bool disj=true;for(int z:dw.classes)if(contains(used,inv[s][z])){disj=false;break;}
#endif
     if(disj){found=true;break;}
    }if(found)break;
   }if(found)break;
  }
  cout<<c<<'\t'<<d<<'\t'<<words.at(c).size()<<'\t'<<words.at(d).size()<<'\t'<<checks<<'\t'<<(found?"possible":"excluded")<<endl;
 }
}
