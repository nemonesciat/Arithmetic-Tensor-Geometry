// Independent exact replay of the finite lower envelope. No dependencies.
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
const data = JSON.parse(readFileSync(new URL('./cuts.json', import.meta.url), 'utf8'))
function rational(s) {
  const [a, b = 1n] = s.split('/').map(BigInt)
  assert(b > 0n)
  return [a, b]
}
function replay({schema,base,limit,costs,corners,priceUnit}) {
  assert.equal(schema, 'atg-cut-1')
  assert.equal(priceUnit, 'per block')
  assert.equal(base, 8)
  assert.equal(limit, 480)
  assert.equal(costs.length, limit+1)
  const powers = costs.map((_,i) => 8n**BigInt(i))
  // Iterate the unnormalized three valuations directly, bypassing the phase clock.
  let x = [6n,18n,180n]
  const min = (...xs) => xs.reduce((a,b)=>a<b?a:b)
  const m = costs.map((s,i) => {
    const v = i===0 ? 0n : 53n*powers[i]-41n+min(x[0]+4n,x[1]-13n,x[2]-14n)
    assert.equal(s,String(v))
    const u = x.map((z,j)=>min(z+6n,x[(j+2)%3]))
    x = x.map((z,j)=>z+u[j]+2n*(u[0]+u[1]+u[2]))
    return v
  })
  let n=0, a=0n, b=1n
  const records=[]
  for (const c of corners) {
    const k=c.right
    assert.equal(c.left,n)
    assert(Number.isInteger(k) && n<k && k<=limit)
    const [p,q]=rational(c.price)
    assert(p*b>a*q)
    // At each crossing all other lines must be above the two advertised ones.
    const y=m[n]*q+p
    for(let j=0;j<=limit;j++) {
      const diff=(m[j]*q+p)*powers[n]-y*powers[j]
      assert(diff>=0n)
      if(j===k) assert.equal(diff,0n)
    }
    if(n===8 || n===43) {
      const grid=(784n*p+q)/(2n*q)
      assert.equal(String(grid),c.grid)
      const [u,v]=rational(c.candidate)
      assert.equal(u*392n*powers[n],(392n*m[n]+grid)*v)
      records.push({left:n,right:k,grid:String(grid),candidate:c.candidate})
    }
    n=k; a=p; b=q
  }
  assert.equal(n,limit)
  assert.equal(records.length,2)
  return records
}
console.log(replay(data))
for(const mutate of [
  f=>{f.costs[301]='1'},
  f=>{f.corners[4].grid='38881'},
  f=>{f.corners[0].right=4},
  f=>{f.corners.pop()}
]) {
  const bad=structuredClone(data)
  mutate(bad)
  assert.throws(()=>replay(bad))
}
console.log('Finite replay passed. Four corrupted fixtures rejected.')
