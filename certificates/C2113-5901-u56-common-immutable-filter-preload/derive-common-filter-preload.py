#!/usr/bin/env python3
"""Reproduce the relocation of initialization for identical multi-filter jobs."""
from pathlib import Path
import sys
src,out=map(Path,sys.argv[1:3]);out.mkdir(parents=True,exist_ok=True)
for prefix,table in [('', 'prefixNext'),('oracle-','orderedPrefixes')]:
 p=src/(prefix+'rank-adj-multi-cpu-strand-dual-gated-mapped.cpp');s=p.read_text()
 start=s.index('void anchorMultiFilterFork(');end=s.index('    require(ok&&next==jobs.size(),"anchor partition child failed");',start)
 a=s[:start];b=s[start:end];c=s[end:]
 marker='    cout.flush();cerr.flush();map<pid_t,size_t> children;'
 assert b.count(marker)==1
 b=b.replace(marker,'''    // All jobs may use identical, immutable filter data. Load once before
    // fork so the read-only maps/vectors are shared by copy-on-write.
    const bool common=getenv("PRELOAD_COMMON_FILTERS")!=nullptr;
    if(common){
        require(!useAllowed&&TABLE.empty(),"common filter precondition");
        for(const auto& x:jobs)require(x.allowed==jobs.front().allowed&&x.prefix==jobs.front().prefix,"common filter paths differ");
        loadAllowed(jobs.front().allowed.c_str());
        if(jobs.front().prefix!="-")loadOrdered(jobs.front().prefix.c_str());
        for(const auto& [p,ks]:profileGroups){require(is_sorted(ks.begin(),ks.end()),"rank words sorted");rankWords.emplace(rankOf[ks.front()],&ks);}
        cout<<"preloaded identical immutable resource and prefix filters for "<<jobs.size()<<" jobs"<<endl;
    }
'''.replace('TABLE',table)+marker)
 old=f'''                require(!useAllowed&&{table}.empty(),"multi filter parent must not carry resource filter");
                loadAllowed(x.allowed.c_str());
                if(x.prefix!="-")loadOrdered(x.prefix.c_str());
                for(const auto& [p,ks]:profileGroups){{require(is_sorted(ks.begin(),ks.end()),"rank words sorted");rankWords.emplace(rankOf[ks.front()],&ks);}}'''
 new=f'''                if(!common){{
{old}
                }}else require(useAllowed&&x.allowed==jobs.front().allowed&&x.prefix==jobs.front().prefix,"shared filter identity");'''
 assert b.count(old)==1
 b=b.replace(old,new)
 (out/(prefix+'rank-adj-multi-cpu-mapped-preloaded.cpp')).write_text(a+b+c)
