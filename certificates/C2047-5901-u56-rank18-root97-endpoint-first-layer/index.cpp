#include <iostream>
#include <fstream>
#include <string>
#include <charconv>
#include <map>
#include <array>
#include <vector>
#include <cstdint>
#include <limits>
#include <bit>
#include <filesystem>
struct Entry{uint32_t line,offset;};
static_assert(sizeof(Entry)==8);
static_assert(std::endian::native==std::endian::little,"index is little-endian");
int main(int argc,char** argv){
 if(argc!=4)return 1;
 std::ifstream f(argv[1],std::ios::binary);if(!f)return 2;
 std::string l;std::map<std::array<int,3>,std::vector<Entry>> p;uint64_t total=0,offset=0;
 while(std::getline(f,l)){
  std::array<int,3> a;const char* q=l.data();const char* e=q+l.size();
  for(int& x:a){auto r=std::from_chars(q,e,x);if(r.ec!=std::errc{}||r.ptr>=e||*r.ptr!=' ')return 3;q=r.ptr+1;}
  int repeat=0,count=0;auto rr=std::from_chars(q,e,repeat);if(rr.ec!=std::errc{}||rr.ptr>=e||*rr.ptr!=' '||repeat!=0)return 4;q=rr.ptr+1;
  auto cc=std::from_chars(q,e,count);if(cc.ec!=std::errc{}||cc.ptr>=e||*cc.ptr!=' ')return 4;q=cc.ptr+1;
  if(q>=e)return 4;for(;q<e;++q)if(!(*q=='A'||*q=='B'||*q=='q'||(*q>='0'&&*q<='5')))return 4;
  if(total>UINT32_MAX||offset>UINT32_MAX)return 4;
  p[a].push_back({uint32_t(total),uint32_t(offset)});++total;offset+=l.size()+1;
 }
 if(total!=18150641||!f.eof()||offset!=std::filesystem::file_size(argv[1]))return 5;
 std::ofstream data(argv[2],std::ios::binary),meta(argv[3]);if(!data||!meta)return 6;
 uint64_t count=0;
 for(auto &[k,v]:p){meta<<k[0]<<" "<<k[1]<<" "<<k[2]<<" "<<count<<" "<<v.size()<<"\n";data.write(reinterpret_cast<const char*>(v.data()),v.size()*sizeof(Entry));count+=v.size();}
 if(count!=total||!data||!meta)return 7;
 std::cerr<<total<<" lines, "<<p.size()<<" profiles, "<<offset<<" bytes\n";
}
