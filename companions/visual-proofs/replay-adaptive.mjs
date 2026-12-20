// Node 24. Pass a local Tensor Space checkout as the first argument.
import {readFileSync} from 'node:fs'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'
import assert from 'node:assert/strict'
const {biquad,interpolate,capped} = await import(pathToFileURL(
  resolve(process.argv[2], 'src/proofs/memory.ts')))
const record=JSON.parse(readFileSync(new URL('adaptive-17.json',import.meta.url)))
const {sampleValues,coefficients,steps,cap}=record
assert.equal(cap,3)
assert.deepEqual(interpolate(sampleValues),coefficients)
assert.equal(steps.length,17)
const cost=(C,x,y)=>capped(biquad(C,x,y),2,cap)
for (const s of steps) assert.equal(cost(coefficients,s.x,s.y),s.answer)
const lines=[[1,0],[1,1],[1,2],[1,3],[0,1],[2,1]]
function profile(C) {
  let s=''
  for (const x of lines) for (const y of lines) s+=cost(C,x,y)
  return s
}
const target=profile(coefficients)
console.log('Tensor Space replay, 17 calls. Grid in row order:',target.match(/.{6}/g))
// One hard mask with pivot 00 normalized to one. No rank reduction.
const freq=new Map()
let consistent=0
for(let n=0;n<65536;n++){
  const samples=Array.from({length:9},(_,i)=>i===0?1:
    2*((n>>(2*(i-1)))&3)+Number(i===1||i===5))
  const C=interpolate(samples)
  const key=profile(C)
  freq.set(key,(freq.get(key)??0)+1)
  if(steps.every(s=>cost(C,s.x,s.y)===s.answer)){
    assert.equal(key,target)
    consistent++
  }
}
assert.equal(freq.size,16384)
assert.equal(consistent,4)
assert([...freq.values()].every(n=>n===4))
console.log('65536 normalized arrays, 16384 profiles, four arrays each. Transcript leaves four.')
