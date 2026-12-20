// Independent count using direct lifts of sample values and Gray code enumeration.
// Run with Node. The reported masks are exact integers with at most 36 bits.
const lines = [[1,0],[1,1],[1,2],[1,3],[0,1],[2,1]]
function cardinal([x,y]) { return [x*x-x*y, y*y-x*y, x*y] }
const rows=lines.flatMap(x=>lines.map(y=>cardinal(x).flatMap(a=>cardinal(y).map(b=>a*b))))
let total=0
const counts=new Map()
for(let n=0;n<3**9;n++){
  const base=Array.from({length:9},(_,i)=>[1,2,0][Math.floor(n/3**i)%3])
  const vals=rows.map(r=>r.reduce((s,v,i)=>s+v*base[i],0))
  const active=vals.flatMap((v,i)=>v%4===0?[i]:[])
  const increment=base.map((v,i)=>active.map(j=>(v===1?2:4)*rows[j][i]))
  const sums=active.map(j=>vals[j]), seen=new Set()
  for(let k=0;k<512;k++){
    if(k){
      const index=31-Math.clz32(k&-k)
      const sign=(k^(k>>1))&(1<<index)?1:-1
      const changes=increment[index]
      for(let j=0;j<sums.length;j++) sums[j]+=sign*changes[j]
    }
    let mask=0
    for(let j=0;j<sums.length;j++) mask=mask*2+Number(sums[j]%8===0)
    seen.add(mask)
  }
  total+=seen.size
  counts.set(seen.size,1+(counts.get(seen.size)??0))
}
console.log([...counts].sort((a,b)=>a[0]-b[0]), total,Math.ceil(Math.log2(total)))
if(total!==2886742) throw Error('disagreement with rank enumeration')
