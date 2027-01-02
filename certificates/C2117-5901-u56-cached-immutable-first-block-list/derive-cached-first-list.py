#!/usr/bin/env python3
from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:3]);out.mkdir(parents=True,exist_ok=True)
for pre in ['', 'oracle-']:
 s=(src/(pre+'rank-adj-multi-cpu-mapped-preloaded.cpp')).read_text()
 start=s.index('void anchorPartitionRun(');end=s.index('\n}',start)+2
 # The first closing brace at column zero is the function end.
 a,b,c=s[:start],s[start:end],s[end:]
 marker='    while(!queue.empty()){'
 assert b.count(marker)==1
 b=b.replace(marker,'''    // Reuse only the immediately preceding, immutable, fully validated list.
    const bool cacheList=getenv("CACHE_FIRST_BLOCK_LIST")!=nullptr;
    string cachedListPath;
    struct stat cachedListStat{};
'''+marker)
 old='''        firstBlockListActive=false;firstBlockIndices.clear();
        if(const char* dir=getenv("FIRST_BLOCK_LISTS_DIR")){
            require(useAllowed,"first block list requires ordered resource mode");
            string fn=string(dir)+"/r"+to_string(i)+"p"+to_string(pattern)+"j"+to_string(pos)+"-z"+to_string(z)+".bin";
            ifstream in(fn,ios::binary);require(bool(in),"first block index list");
            uint32_t index;while(in.read(reinterpret_cast<char*>(&index),sizeof(index))){
                require(index<kept.size()&&(firstBlockIndices.empty()||firstBlockIndices.back()<int(index)),"first block index sorted");
                firstBlockIndices.push_back(index);
            }
            require(in.eof()&&in.gcount()==0,"first block binary format");
            firstBlockListActive=true;
        }'''
 new='''        firstBlockListActive=false;
        if(const char* dir=getenv("FIRST_BLOCK_LISTS_DIR")){
            require(useAllowed,"first block list requires ordered resource mode");
            string fn=string(dir)+"/r"+to_string(i)+"p"+to_string(pattern)+"j"+to_string(pos)+"-z"+to_string(z)+".bin";
            struct stat now{};
            if(cacheList)require(stat(fn.c_str(),&now)==0&&S_ISREG(now.st_mode),"first list stat");
            const bool same=cacheList&&fn==cachedListPath&&now.st_dev==cachedListStat.st_dev&&now.st_ino==cachedListStat.st_ino&&now.st_size==cachedListStat.st_size&&now.st_mtim.tv_sec==cachedListStat.st_mtim.tv_sec&&now.st_mtim.tv_nsec==cachedListStat.st_mtim.tv_nsec&&now.st_ctim.tv_sec==cachedListStat.st_ctim.tv_sec&&now.st_ctim.tv_nsec==cachedListStat.st_ctim.tv_nsec;
            if(!same){
                firstBlockIndices.clear();
                ifstream in(fn,ios::binary);require(bool(in),"first block index list");
                uint32_t index;while(in.read(reinterpret_cast<char*>(&index),sizeof(index))){
                    require(index<kept.size()&&(firstBlockIndices.empty()||firstBlockIndices.back()<int(index)),"first block index sorted");
                    firstBlockIndices.push_back(index);
                }
                require(in.eof()&&in.gcount()==0,"first block binary format");
                if(cacheList){cachedListPath=fn;cachedListStat=now;}
            }
            firstBlockListActive=true;
        }else{firstBlockIndices.clear();cachedListPath.clear();}'''
 assert b.count(old)==1
 b=b.replace(old,new)
 (out/(pre+'rank-adj-multi-cpu-mapped-cached-list.cpp')).write_text(a+b+c)
