// Exercise the self-contained replay on plain data objects without a browser.
import {readFileSync} from 'node:fs'
import {runInNewContext} from 'node:vm'
import assert from 'node:assert/strict'
const html=readFileSync(new URL('learning.html',import.meta.url),'utf8')
const script=html.split('<script>')[1].split('</script>')[0]
const parts={}
const part=()=>({children:[],setAttribute(k,v){this[k]=v},append(v){this.children.push(v)},replaceChildren(){this.children=[]}})
runInNewContext(script,{document:{getElementById:id=>parts[id]??=part(),createElement:part}})
for(let i=0;i<=8;i++){
 const cells=parts.queries.children
 assert.equal(cells.length,49)
 assert.equal(cells.filter(c=>c.className==='paid').length,9+i)
 assert.equal(parts.map.children.filter(c=>c.className==='live').length,256>>i)
 assert.equal(cells.filter(c=>c.className==='deduced').length,[15,15,15,16,17,18,18,18,19][i])
 if(i<8)parts.next.onclick()
}
assert(parts.next.disabled)
parts.map.children.find(c=>c.className==='out').onclick()
assert.match(parts.inspect.textContent,/Excluded/)
parts.back.onclick()
assert.equal(parts.range.value,16)
parts.range.oninput({target:{value:12}})
assert.equal(parts.map.children.filter(c=>c.className==='live').length,32)
parts.reset.onclick()
assert(parts.back.disabled)
console.log('All nine states, navigation, profile inspection and reset passed.')
