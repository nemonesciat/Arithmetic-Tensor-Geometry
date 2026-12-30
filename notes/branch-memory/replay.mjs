// Usage: node replay.mjs <path-to-TensorScript> [optional frozen run.jsonl]
import {readFileSync} from "node:fs";
import {resolve} from "node:path";
import {pathToFileURL} from "node:url";
import assert from "node:assert/strict";
const {compile,evaluate}=await import(pathToFileURL(resolve(process.argv[2],"src/core.ts")));
const source=readFileSync(new URL("./memory.tsr",import.meta.url),"utf8");
function run(nums,h,p,q,s,a=7,b=5) {
  const inputs={P:p,Q:q,S:s,A:nums[0],B:nums[1],C:nums[2],D:nums[3]};
  const src=source.replace("vector(7,5,1)","vector("+[a,b,h].join(",")+")")
    .replace(/^([PQSABCD]) = scalar\(.*\)$/gm,(_,k)=>k+" = scalar("+inputs[k]+")");
  const {values:v,checks}=evaluate(compile(src));
  assert.deepEqual(checks,[true]);
  assert.deepEqual(v.L,[String(b),String(a),"0"]);
  assert.deepEqual(v.R,[String(b+h),String(a),"0"]);
  assert.equal(+v.H[0],h);
  const [x,y,z,w]=nums;
  assert.equal(+v.answer[0],h?x+p*(y+q*(z+s*w)):x+p*(y+q*z)+s*w);
  return [x,+v.termB[0],+v.termC[0],+v.termD[0]];
}
let n=0;
for(const h of [0,1]) for(const p of [-1,1]) for(const q of [-1,1]) for(const s of [-1,1])
  for(const a of [-1,0,1])for(const b of [-1,0,1]){
    run([2,3,5,7],h,p,q,s,a,b);
    n++;
  }
console.log(n,"native evaluations including every edit subset");
const seeds=[[2,3,5,7],[6,1,4,8],[2,3,7,5],[5,7,2,9]];
if(process.argv[3]){
  let count=0;
  for(const line of readFileSync(process.argv[3],"utf8").trim().split(/\r?\n/)){
    const {j,m,h,g,arm,expr}=JSON.parse(line);
    if(arm!=="bit")continue;
    const terms=run(seeds[j].map(t=>m*t),h,...[1,2,3].map(i=>i===g?1:-1));
    assert.deepEqual(terms,expr.split(" ").map(Number));
    count++;
  }
  assert.equal(count,48);
  console.log(count,"frozen bit-arm prompts matched term for term");
}
