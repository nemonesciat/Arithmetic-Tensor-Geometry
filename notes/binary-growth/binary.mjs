// Run with Node 22+ using node binary.mjs. BigInt coefficients in ascending X-degree.
import assert from 'node:assert/strict';
import {pathToFileURL} from 'node:url';

function v(x,p) {
  if (!x) return Infinity;
  if (p===2n) return (x & -x).toString(2).length-1;
  let n=0;
  while (x%p===0n) { x/=p; ++n; }
  return n;
}
function content(row,p) { return Math.min(...row.map(x=>v(x,p))); }
function mod(x,m) { return (x%m+m)%m; }
function inv(a,m) {
  let [b,u,w]=[m,1n,0n];
  a=mod(a,m);
  while(b) { let q=a/b; [a,b,u,w]=[b,a%b,w,u-q*w]; }
  assert.equal(a,1n);
  return mod(u,m);
}
// Nonzero Sylvester determinant by integer row operations.
export function regular([P,R]) {
  let d=P.length-1;
  assert(d>=2 && R.length===P.length);
  let rows=[];
  for(let r of [P,R]) for(let i=0;i<d;i++)
    rows.push([...Array(i).fill(0n),...r,...Array(d-1-i).fill(0n)]);
  for(let k=0;k<2*d;k++) {
    let j=rows.findIndex((r,i)=>i>=k && r[k]!==0n);
    if(j<0) return false;
    [rows[j],rows[k]]=[rows[k],rows[j]];
    for(let i=k+1;i<2*d;i++) if(rows[i][k]!==0n) {
      let t=rows[i][k];
      for(let l=k;l<2*d;l++) rows[i][l]=rows[i][l]*rows[k][k]-t*rows[k][l];
    }
  }
  return true;
}
function translate(row,c,h,chart) {
  let a=chart ? row.slice().reverse() : row.slice();
  for(let i=a.length-2;i>=0;i--)
    for(let j=i;j<a.length-1;j++) a[j]+=c*a[j+1];
  return a.map((x,i)=>x*h**BigInt(i));
}
function step(Q,p,{chart,c,h}) {
  let [n,b]=Q.map(r=>translate(r,c,h,chart));
  let swap=content(n,p)<content(b,p);
  if(swap) [n,b]=[b,n];
  let e=content(b,p), i=b.findIndex(x=>v(x,p)===e);
  let D=content(n.map((x,j)=>x*b[i]-n[i]*b[j]),p)-2*e;
  assert(Number.isSafeInteger(D) && D>=0);
  let scale=p**BigInt(e), m=p**BigInt(D);
  let t=m===1n ? 0n : mod(n[i]/scale*inv(b[i]/scale,m),m);
  let safe=i===0 && content(b.slice(1),p)>e;
  return {e,safe,state:{chart:+swap,c:t,h:m}};
}
function gcd(a,b) { while(b) [a,b]=[b,a%b]; return a; }
function result(type,seq,i,d) {
  let prefix=0n,block=0n;
  for(let x of seq.slice(0,i)) prefix=prefix*d+BigInt(x);
  for(let x of seq.slice(i)) block=block*d+BigInt(x);
  let k=d**BigInt(seq.length-i)-1n;
  let a=prefix*k+block,b=d**BigInt(i)*k,g=gcd(a,b);
  return {type,pre:i,period:seq.length-i,L:(a/g)+'/'+(b/g),seq};
}
// Assume p prime and Q regular. The bit cap never certifies periodicity.
export function run(Q,p,steps=96,bits=1024) {
  let s={chart:0,c:0n,h:1n}, old=[],seq=[],start=0;
  const d=BigInt(Q[0].length-1);
  for(let n=0;n<=steps;n++) {
    for(let i=n-1;i>=0;i--) {
      let t=old[i];
      if(s.chart!==t.chart || s.h<t.h || s.c%t.h!==t.c) continue;
      if(s.h===t.h) return result('repeat',seq,i,d);
      if(i>=start) return result('inclusion',seq,i,d);
    }
    if(n===steps || s.h>1n<<BigInt(bits)) return {type:'unresolved',seq};
    old.push(s);
    let r=step(Q,p,s);
    if(!r.safe) start=n+1;
    seq.push(r.e);
    s=r.state;
  }
}
function mul(a,b) {
  let r=Array(a.length+b.length-1).fill(0n);
  a.forEach((x,i)=>b.forEach((y,j)=>r[i+j]+=x*y));
  return r;
}
function brute(Q,p,n) {
  let X=[0n,1n],Y=[1n,0n],a=0,out=[];
  for(let k=0;k<n;k++) {
    [X,Y]=Q.map(row=>{
      let t=[row.at(-1)],y=[1n];
      for(let j=row.length-2;j>=0;j--) {
        y=mul(y,Y);
        t=mul(t,X).map((x,i)=>x+row[j]*y[i]);
      }
      return t;
    });
    let next=Math.min(content(X,p),content(Y,p));
    out.push(next-(Q[0].length-1)*a);
    a=next;
  }
  return out;
}
// Restart at a coarser ball after a known prefix. All later steps must be safe.
function enclose(Q,p,steps=768,delay=0) {
  const d=BigInt(Q[0].length-1);
  for(let cap of [4,8,16,32,64,6,10,12,14,18,20,24,28,40,48]) {
    let m=p**BigInt(cap),s={chart:0,c:0n,h:1n},seq=[],seen=new Map(),coarse=false;
    for(let j=0;j<steps;j++) {
      if(!coarse && s.h>1n<<2048n) break;
      if(j>=delay && s.h>=m) {
        s={chart:s.chart,h:m,c:s.c%m};
        coarse=true;
      }
      if(coarse) {
        let key=[s.chart,s.c,s.h].join(':');
        if(seen.has(key)) return {...result('enclosed',seq,seen.get(key),d),cap};
        seen.set(key,j);
      }
      let r=step(Q,p,s);
      if(coarse && !r.safe) break;
      seq.push(r.e);
      s=r.state;
    }
  }
}
export function prove(Q,p) {
  let r=run(Q,p);
  return r.type==='unresolved' ? enclose(Q,p) ?? enclose(Q,p,2048,128) ?? enclose(Q,p,32768) ?? run(Q,p,512,2048) : r;
}
function survey(name,maps,p) {
  let misses=[];
  let stats={repeat:0,inclusion:0,enclosed:0,unresolved:0},checked=0,max=0,record;
  for(let Q of maps) {
    if(!regular(Q)) continue;
    let r=prove(Q,p);
    stats[r.type]++;
    if(r.type==='unresolved') misses.push(Q.map(row=>row.map(String)));
    if(r.seq.length>max) { max=r.seq.length;record=[Q.map(row=>row.map(String)),r.L]; }
    if(checked<80 && (stats.repeat+stats.inclusion+stats.enclosed+stats.unresolved)%17===1) {
      let predicted=Array.from({length:3},(_,i)=>i<r.seq.length?r.seq[i]:
        r.seq[r.pre+(i-r.pre)%r.period]);
      assert.deepEqual(predicted,brute(Q,p,3));
      checked++;
    }
  }
  console.log(name,String(p),JSON.stringify({stats,checked,max,record,misses}));
}
export function* quartics(p) {
  for(let i=0;i<3**10;i++) {
    let t=i, a=Array.from({length:10},()=>{ let u=t%3;t=Math.floor(t/3);return [0n,1n,p][u]; });
    yield [a.slice(0,5),a.slice(5)];
  }
}
// Move the Gauss point into the critical residue ball z=1+mX/Y.
export function* dyadic() {
  for(let S=4;S<=12;S++) for(let b=1n;b<16n;b+=2n)
  for(let A of new Set([1,2,S])) for(let u=1n;u<16n;u+=2n)
  for(let D of new Set([2,3,S-1,S,S+1])) {
    let a=(1n<<BigInt(A))*u,h=(1n<<BigInt(S))*b-2n,m=1n<<BigInt(D);
    yield [[a*(2n+h)-1n,m*(a*(2n+h)-1n),a*m*m],[m,m*m,0n]];
  }
}
if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href) {
  for(let p of [2n,3n,5n]) survey('quartics',quartics(p),p);
  survey('critical balls',dyadic(),2n);
}
