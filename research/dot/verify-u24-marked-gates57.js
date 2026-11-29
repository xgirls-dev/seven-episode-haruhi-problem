const z=require("fs").readFileSync(process.argv[2],"utf8").trim().split("\n").map(s=>s.split(" "));
const cap=+process.argv[3],goal=+(process.argv[4]||24),a=[0,1,2].map(i=>z.filter(p=>+p[0]===i));
for(let d=0;d<=24;d++)for(let e=47;e<=cap;e++)for(let f=0;f<=2;f++)for(let b=0;b<=2;b++)
 if(a[f].some(l=>a[b].some(r=>d+ +l[1]+ +r[1]===goal&&e+ +l[2]+ +r[2]<=cap&&(l[5]!=="-"||r[5]!=="-"))))console.log(d,e,f,b);
