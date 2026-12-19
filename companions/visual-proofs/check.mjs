// Independent check using evaluations at basis vectors and their pairwise sums.
// Usage: node check.mjs [file.json]
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
const s = JSON.parse(readFileSync(process.argv[2] ?? new URL('./diagonal.json', import.meta.url), 'utf8'))
assert.equal(s.format, 'atg.diagonal/1')
assert.ok(['ordered','diagonal'].includes(s.question))
assert.ok(['0','2','3','4','5'].includes(s.modulus))
const p = BigInt(s.modulus)
const reduce = x => p ? (x % p + p) % p : x
for (const a of [s.left,s.right]) {
  assert.ok(Array.isArray(a) && a.length === 9)
  assert.ok(a.every(x => typeof x === 'string' && /^(0|-?[1-9][0-9]{0,59})$/.test(x)))
}
const paired = s.question === 'diagonal'
const I = [[1n,0n,0n],[0n,1n,0n],[0n,0n,1n]]
function evaluate(a,x,y) {
  return reduce(a.reduce((sum,v,k) => sum + x[Math.floor(k/3)]*BigInt(v)*y[k%3],0n))
}
function difference(x,y) { return reduce(evaluate(s.right,x,y)-evaluate(s.left,x,y)) }
const obligations = new Map()
let witness
for(const i of [0,1,2]) for(const j of [0,1,2]) {
  if(paired && j<i) continue
  const x=I[i], y=I[j], z=x.map((v,k)=>v+y[k])
  const cross=paired && i!==j
  const key=cross ? [1+3*i+j,1+3*j+i] : [1+3*i+j]
  obligations.set(JSON.stringify(key), cross ?
    reduce(difference(z,z)-difference(x,x)-difference(y,y)) : difference(x,y))
  const u=cross?z:x, v=cross?z:y
  if(!witness && difference(u,v)!==0n)
    witness={x:u,y:v,left:evaluate(s.left,u,v),right:evaluate(s.right,u,v)}
}
assert.ok(Array.isArray(s.moves))
for(const move of s.moves) {
  const k=JSON.stringify(move)
  assert.equal(obligations.get(k),0n,'Invalid, repeated or nonzero group '+k)
  obligations.delete(k)
}
if(witness) console.log('Refuted by',witness)
else if(obligations.size) {
  console.log('Incomplete. Unused groups:',[...obligations.keys()])
  process.exitCode=2
} else console.log('Verified. Every coefficient group is present exactly once and vanishes.')
