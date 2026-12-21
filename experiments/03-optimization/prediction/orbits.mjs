// Product Fourier transform for U(m), m dividing 120. Each factor has order 2 or 4.
import assert from 'node:assert/strict';
function factors(m) {
  const units = [1 % m], sizes = [];
  const all = [...new Set(Array.from({length:120}, (_,i)=>i)
    .filter(i=>i%2 && i%3 && i%5).map(i=>i%m))];
  for (const size of [4,2]) for (const g of all) {
    if (g**size%m !== 1%m || units.includes(g**(size/2)%m)) continue;
    const base = units.slice();
    for(let j=1;j<size;j++) units.push(...base.map(u=>u*g**j%m));
    sizes.push(size);
  }
  assert.deepEqual(new Set(units),new Set(all));
  return {units,sizes};
}
function transform(input,sizes,sign=-1) {
  const a=input.slice();
  let stride=1;
  for(const d of sizes){
    for(let i=0;i<a.length;i++) if(Math.floor(i/stride)%d===0){
      const xs=Array.from({length:d},(_,k)=>a[i+k*stride]);
      for(let j=0;j<d;j++){
        let re=0, im=0;
        xs.forEach(([x,y],k)=>{
          const t=sign*2*Math.PI*j*k/d;
          re+=x*Math.cos(t)-y*Math.sin(t);
          im+=y*Math.cos(t)+x*Math.sin(t);
        });
        a[i+j*stride]=[re,im];
      }
    }
    stride*=d;
  }
  return a;
}
export function batch(f,start,r,eta){
  const walks=f.map((_,s)=>s).filter(s=>s<60 && s%2 && s%3 && s%5);
  const out=new Map(walks.flatMap(s=>[s,120-s]).map(s=>[s,f[0].map(()=>0)]));
  for(let m=1;m<=120;m++) if(120%m===0){
    const {units,sizes}=factors(m);
    const ts=units.map(u=>u*(120/m));
    const signals=f[0].map((_,k)=>transform(ts.map(t=>[f[(start+t)%120][k],0]),sizes));
    for(const rev of [false,true]){
      const kernel=transform(ts.map(t=>[eta*r**(rev?t:119-t),0]),sizes);
      signals.forEach((signal,k)=>{
        const corr=transform(signal.map(([x,y],i)=>{
          const [a,b]=kernel[i];
          return [a*x+b*y,a*y-b*x];
        }),sizes,1);
        const values=new Map(units.map((u,i)=>[u,corr[i][0]/units.length]));
        for(const s of walks) out.get(rev?120-s:s)[k]+=values.get(s%m);
      });
    }
  }
  return out;
}
