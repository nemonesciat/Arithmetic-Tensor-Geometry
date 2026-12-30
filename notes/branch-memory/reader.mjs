// Read a CVIII compact record on stdin. The algebraic bit channel is native TensorScript.
// Endpoints are decoded by the host with the CVIII stack algorithm.
import {readFileSync} from "node:fs";
import {resolve} from "node:path";
import {pathToFileURL} from "node:url";
const {compile,evaluate}=await import(pathToFileURL(resolve(process.argv[2],"src/core.ts")));
const kernel=readFileSync(new URL("./memory.tsr",import.meta.url),"utf8").split("# Signs for")[0];
function readBit(b){
  const {values,checks}=evaluate(compile(kernel.replace("vector(7,5,1)","vector(7,5,"+b+")")));
  if(checks.length!==1||checks[0]!==true)throw Error("not a bit");
  return Number(values.H[0]);
}
function readHint(x,n){
  if(!Number.isSafeInteger(x)||x<2||x>n)throw Error("endpoint out of range");
  let value=0;
  for(let i=0;i<Math.ceil(Math.log2(n));i++)value+=readBit(((x-1)>>i)&1)<<i;
  return value+1;
}
function decode({record:{leaves,signs,hints},plus=[]}){
  if(!Array.isArray(leaves)||leaves.length<2||leaves.length>128||
    !leaves.every(v=>typeof v==="string"&&/^(?:[0-9]+|[A-Za-z_]\w*)$/.test(v))||
    typeof signs!=="string"||!/^\+[+-]+$/.test(signs)||signs.length!==leaves.length||
    !Array.isArray(hints)||!Array.isArray(plus))throw Error("invalid record");
  const n=leaves.length,depth=[...signs].map(c=>Number(c==="-"));
  if(plus.some(i=>!Number.isInteger(i)||i<1||i>=n))throw Error("invalid gap");
  const ones=depth.slice(1,-1).reduce((a,b)=>a+b,0);
  const colour=2*ones<n-2?1:0;
  const known=new Map(),stack=[],ends=new Array(n-1);
  for(let i=1;i<n-1;i++)if(depth[i]===colour)known.set(i,readHint(hints[known.size],n));
  if(known.size!==hints.length)throw Error("hint count");
  for(let j=1;j<n;j++){
    const candidates=[];
    for(let c=1-depth[j];c<=stack.length;c+=2){
      if(stack.every((i,k)=>!known.has(i)||(k<c?known.get(i)>j:known.get(i)===j)))candidates.push(c);
    }
    if(candidates.length!==1)throw Error("ambiguous or inconsistent record");
    while(stack.length>candidates[0])ends[stack.pop()-1]=j;
    stack.push(j);
  }
  for(const i of stack)ends[i-1]=n;
  for(const [i,e] of known)if(ends[i-1]!==e)throw Error("invalid endpoint");
  const edits=[...new Set(plus)];
  return {endpoints:ends,terms:leaves.map((v,j)=>[(-1)**(depth[j]+edits.filter(i=>i<=j&&j<ends[i-1]).length),v])};
}
for(const line of readFileSync(0,"utf8").trim().split(/\r?\n/))console.log(JSON.stringify(decode(JSON.parse(line))));
