// Run with Node.js. No dependencies, downloads, or browser profile needed.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const html = fs.readFileSync(path.join(__dirname, 'six-shadows.html'), 'utf8');
const script = html.split('<script>')[1].split('</script>')[0];
const ids = new Map();
class Element {
    constructor() { this.attrs = {}; this.children = []; }
    set innerHTML(s) {
        this.markup = s;
        for (const [,id] of s.matchAll(/ id="([^"]+)"/g)) ids.set(id,new Element());
    }
    get innerHTML() { return this.markup; }
    setAttribute(k,v) { this.attrs[k]=v; }
    append(child) { this.children.push(child); }
}
const root = new Element();
root.innerHTML=html.split('<script>')[0];
const document = {getElementById:id=>ids.get(id),createElement:()=>new Element()};
const env = vm.createContext({document});
vm.runInContext(script,env);
const get = document.getElementById;
const read = expr=>vm.runInContext(expr,env);
const list = ()=>Array.from(read('frame.p'));
assert.deepEqual(list(),[1,3,-1,-2,-1,-5]);
const panels = get('tiles').children;
assert.equal(panels.length,6);
for (const panel of panels) {
    panel.onclick();
    assert.equal(panel.attrs['aria-pressed'],'true');
    assert.equal(panels.filter(p=>p.attrs['aria-pressed']==='true').length,1);
    assert.match(panel.attrs['aria-label'],/Signed area/);
}
get('wrong').onclick();
assert.match(get('verdict').textContent,/Impossible/);
get('restore').onclick();
assert.match(get('verdict').textContent,/Possible/);
get('flat').onclick();
assert.equal(list()[5],0);
get('control1').value='-3';
get('control1').oninput();
assert.equal(list()[5],15);
get('guess').value=14;
get('test').onsubmit({preventDefault(){}});
assert.match(get('verdict').textContent,/Impossible/);
get('reset').onclick();
assert.deepEqual(list(),[1,3,-1,-2,-1,-5]);
const {measure,terms,drawing} = env;
let total=0;
for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++)
for(let c=-3;c<=3;c++)for(let d=-3;d<=3;d++){
    const {p,views}=measure([a,b,c,d]);
    const expected=[1,c,d,-a,-b,a*d-b*c];
    expected.forEach((n,i)=>assert.ok(n===p[i]));
    const [x,y,z]=terms(p);
    assert.equal(x-y+z,0);
    assert.equal(x+1-y+z,1);
    for (const v of views) {
        const svg=drawing(v);
        assert.doesNotMatch(svg,/NaN|Infinity|undefined/);
        assert.match(svg,/^<svg.*<\/svg>$/);
    }
    total++;
}
console.log(total+' frames, '+6*total+' SVGs and control logic passed.');
module.exports={panels,measure,drawing};
