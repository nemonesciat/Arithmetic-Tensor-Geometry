// Exhaustive regular-point cover, F_2^30 -> F_2^20. Node.js, no packages.
"use strict";
const N=1<<15, M=1<<20, certificate=new Uint32Array(M);
function mul(x,y) {
  let r=(x&1?y:0) ^ (y&1?x&30:0);
  if(x&2) r^=(y&28)>>2;
  if(x&4) r^=y&24;
  return r;
}
function image(x,y,z) {
  const a=mul(x,y);
  return mul(a,z) | mul(mul(y,x),z)<<5 | mul(z,a)<<10 | mul(x,mul(y,z))<<15;
}
const f=new Int32Array(N), next=new Int32Array(N),head=new Int32Array(M).fill(-1);
for(let i=0;i<N;i++){
  const r=image(i&31,(i>>5)&31,i>>10);
  f[i]=r; next[i]=head[r]; head[r]=i;
}
const piv=new Int32Array(20);
function insert(x){
  while(x){
    const k=31-Math.clz32(x);
    if(!piv[k]){piv[k]=x;return 1;}
    x^=piv[k];
  }
  return 0;
}
const J=new Int32Array(N*20), rank=new Int32Array(N);
for(let i=0;i<N;i++){
  piv.fill(0);
  for(let b=1;b<N;b*=2)rank[i]+=insert(f[i]^f[i^b]);
  J.set(piv,20*i);
}
// For each extra coordinate use (x0+x1+x2)y_j + y0 x_j.
function extended(x,y){return mul(x&31,y&31) |
   (((x&32)*(y&1)) ^ ((y&32)*((x^(x>>1)^(x>>2))&1)));}
function tail(x,y,z){
  const p=extended(x,y);
  return (extended(p,z)>>5) | ((extended(extended(y,x),z)>>5)<<1)
    | ((extended(z,p)>>5)<<2) | ((extended(x,extended(y,z))>>5)<<3);
}
const extra=new Int32Array(N*3);
for(let i=0;i<N;i++){
  const x=i&31,y=(i>>5)&31,z=i>>10;
  extra[i*3]=tail(x+32,y,z);
  extra[i*3+1]=tail(x,y+32,z);
  extra[i*3+2]=tail(x,y,z+32);
}
const order=Array.from({length:N},(_,i)=>i).sort((i,j)=>rank[j]-rank[i]);
function regular(i,j){
  if(rank[i]+rank[j]<20)return false;
  {
    piv.fill(0,0,4);
    let s=0;
    for(let k=0;k<3;k++)s+=insert(extra[i*3+k])+insert(extra[j*3+k]);
    if(s<4)return false;
  }
  for(let k=0;k<20;k++)piv[k]=J[20*i+k];
  let r=rank[i];
  for(let k=0;k<20;k++)r+=insert(J[20*j+k]);
  return r===20;
}
let miss=0,empty=0;
const hist=new Int32Array(32);
outer: for(let v=0;v<M;v++){
  let hit=false;
  for(let a=0;a<N;a++){
    const i=order[a];
    for(let j=head[v^f[i]];j>=0;j=next[j]){
      hit=true;
      if(regular(i,j)){certificate[v]=i+(j<<15);continue outer;}
    }
  }
  if(!hit)empty++;
  if(miss<6)console.log('no regular pair',v);
  hist[(v^(v>>10))&31]++;
  miss++;
}
console.log({empty,miss,regular:M-miss});
if(miss)throw Error('missing regular pair');
require('./verify.js')(certificate);
