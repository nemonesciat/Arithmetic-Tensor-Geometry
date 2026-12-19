import assert from 'node:assert/strict'
import {readFileSync} from 'node:fs'
import {pathToFileURL} from 'node:url'
import {resolve} from 'node:path'
const source = process.argv[2]
if (!source) throw Error("Pass the Tensor Space 0.2 source directory")
const lib = name => import(pathToFileURL(resolve(source,name+'.ts')).href)
const {chain} = await lib('math')
const {validate} = await lib('lab')
const {maps,compose,fieldInfo} = await lib('spaces')
for (const file of ['equal','ordered','return','stopping']) {
  const scene = JSON.parse(readFileSync(new URL(file+'.json', import.meta.url)))
  validate(scene.spaces)
  const ns=scene.nodes
  assert.ok(ns.some(n=>n.id===scene.selected))
  assert.equal(new Set(ns.map(n=>n.id)).size,ns.length)
  for(const n of ns) {
    assert.ok(/^[A-Z]$/.test(n.id))
    assert.ok([n.x,n.y,n.z].every(a=>Number.isFinite(a)&&Math.abs(a)<10000))
    assert.ok([1,3].includes(n.m.length)&&[1,3].includes(n.m[0].length))
    assert.ok(n.m.every(row=>row.length===n.m[0].length&&row.every(z=>z.length===2&&z.every(Number.isSafeInteger))))
    assert.ok(!n.next||ns.some(t=>t.id===n.next&&t.m[0].length===3))
    assert.ok(ns.filter(t=>t.next===n.id).length<=1)
  }
  const get = i=>chain(ns,ns[i]).m.flat().map(z=>z[0])
  if(file==='return'){
    for(const [id,expected] of [['A',[3,1,0]],['C',[3,1,1]]]){
      const ms=maps(ns,id)
      assert.deepEqual([0,1,2].map(k=>fieldInfo(compose(ms.slice(0,k),2),2).rank),expected)
    }
  } else if(file==='stopping') assert.deepEqual(get(0),[1,21,42])
  else assert.deepEqual([...get(0),...get(3)],file==='equal'?[18,18]:[2,3])
  console.log(file,'OK')
}
