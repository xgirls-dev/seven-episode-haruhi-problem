#!/usr/bin/env python3
from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:3]);out.mkdir(parents=True,exist_ok=True)
for pre,need in [('', 'needSpecial'),('oracle-','needZero')]:
 s=(src/(pre+'rank-adj-multi-cpu-mapped-cached-list.cpp')).read_text()
 if pre:s='#include <unordered_map>\n'+s
 marker='void anchorDfs(int state,const Mask& mask,'
 assert s.count(marker)==1
 s=s.replace(marker,'''// Exact bounded cache of combinatorial readiness. Geometry is not part
// of the readiness predicate; all of its inputs are included in the key.
using ReadyKey=array<int,22>;
struct ReadyKeyHash{size_t operator()(const ReadyKey& k)const{uint64_t h=1469598103934665603ULL;for(int v:k){h^=uint32_t(v);h*=1099511628211ULL;}return h;}};
unordered_map<ReadyKey,vector<int>,ReadyKeyHash> readyCache;
uint64_t readyHits=0,readyMisses=0;
ReadyKey readyKey(int n,int d,int e,int q,int need,int prev,int prev2,int prevJ,int j){
    ReadyKey k{minRank,n,d,e,q,need,prev,prev2,prevJ,j,int(trace.size())};
    require(trace.size()<=6&&seamTrace.size()<=5,"ready key dimensions");
    for(size_t a=0;a<trace.size();++a)k[11+a]=rankOf[trace[a].second];
    for(size_t a=0;a<seamTrace.size();++a)k[17+a]=seamTrace[a];
    return k;
}
'''+marker)
 # Keep exact original per-mode eligibility checks, replacing only production of the vector.
 start=s.index('        vector<int> readyRanks;',s.index(marker));end=s.index('        map<pair<Mask,int>,array<uint64_t,MaxBn>> firstMemo;',start)
 block=s[start:end]
 assert block.startswith('        vector<int> readyRanks;\n        if(useAllowed){\n')
 condition='            if(readyRanks.empty()){++left[j];continue;}\n        }\n'
 assert block.endswith(condition)
 original=block[len('        vector<int> readyRanks;\n        if(useAllowed){\n'):-len(condition)]
 original=original.replace('readyRanks.push_back(r);','localReady.push_back(r);')
 new='''        vector<int> localReady;
        const vector<int>* ready=&localReady;
        if(useAllowed){
            const bool memo=getenv("CACHE_READY_RANKS")&&!specialAnchorMode&&n<=4;
            ReadyKey k{};
            auto hit=readyCache.end();
            if(memo){k=readyKey(n,d,e,q,NEED,previousRank,twicePreviousRank,previousSeam,j);hit=readyCache.find(k);}
            if(memo&&hit!=readyCache.end()){ready=&hit->second;++readyHits;}
            else{
                if(memo)++readyMisses;
ORIGINAL
                if(memo&&readyCache.size()<100000){auto [it,ok]=readyCache.emplace(k,std::move(localReady));require(ok,"ready cache insertion");ready=&it->second;}
            }
            if(ready->empty()){++left[j];continue;}
        }
        const auto& readyRanks=*ready;
'''.replace('NEED',need).replace('ORIGINAL',original)
 if pre:new=new.replace('!specialAnchorMode','!zeroAnchorMode')
 s=s[:start]+new+s[end:]
 # Reset for each child partition run. No erasure while recursive references are live.
 start=s.index('void anchorPartitionRun(');end=s.index('\n}',start)
 b=s[start:end]
 marker='    require(0<=pos'
 assert marker in b
 b=b.replace(marker,'    readyCache.clear();readyHits=readyMisses=0;\n'+marker,1)
 b+='\n    if(getenv("CACHE_READY_RANKS"))cerr<<"ready-cache hits "<<readyHits<<" misses "<<readyMisses<<" entries "<<readyCache.size()<<endl;'
 s=s[:start]+b+s[end:]
 (out/(pre+'rank-adj-multi-cpu-mapped-ready-cache.cpp')).write_text(s)
