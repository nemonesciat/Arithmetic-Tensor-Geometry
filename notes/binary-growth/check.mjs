import assert from 'node:assert/strict';
import {prove,regular} from './binary.mjs';

assert(!regular([[1n,0n,1n],[1n,0n,1n]]));
assert(!regular([[1n,2n,0n],[0n,1n,0n]]));
let tests=0;
for(let A=1;A<=10;A++) for(let u=0;u<=5;u++)
for(let alpha of [1n,3n,5n,7n]) for(let t of [-3n,-1n,1n,3n,5n]) {
  const a=2n**BigInt(A)*alpha,m=2n**BigInt(u);
  const r=prove([[a*m,a*t,a*m],[0n,m,0n]],2n);
  assert(r.L);
  let [n,d]=r.L.split('/').map(BigInt);
  if(u===0) assert.equal(n*3n,d*BigInt(A));
  else if(A<2*u) assert.equal(n*2n,d*BigInt(A+u));
  else {
    let bound=A===2*u?3*2**(u-1):2**(u+1);
    assert(r.type==='repeat' && r.pre===0 && r.period<=bound);
  }
  tests++;
}
const quartic=[[1n,4n,-6n,-4n,1n],[1n,-4n,-6n,4n,1n]];
assert.equal(prove(quartic,2n).L,'1/6');
console.log(tests,'normal forms checked and the scaled Gaussian quartic passed.');
