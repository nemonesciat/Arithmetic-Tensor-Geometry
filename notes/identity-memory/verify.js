// Independent 6-dimensional audited table. Row reduction on the 24 output rows.
// No tail formula, rank routine or packed product from the search is reused.
"use strict";
module.exports=function verify(cert){
  const table=Array.from({length:64},()=>new Uint8Array(64));
  const entries=[[1,2,0],[1,3,1],[1,4,2],[2,3,3],[2,4,4],[1,5,5],[2,5,5]];
  for(let a=0;a<6;a++){
    entries.push([0,a,a]);
    if(a) entries.push([a,0,a]);
  }
  for(let i=0;i<64;i++)for(let j=0;j<64;j++)
    for(const [a,b,c] of entries)
      if((i&(1<<a))&&(j&(1<<b)))table[i][j]^=1<<c;
  function eval3(x,y,z){
    const p=table[x][y];
    return table[p][z]+64*table[table[y][x]][z]+4096*table[z][p]
           +262144*table[x][table[y][z]];
  }
  const image=new Int32Array(32768), rows=new Int32Array(32768*24);
  for(let i=0;i<32768;i++){
    const x=i%32,y=Math.floor(i/32)%32,z=Math.floor(i/1024);
    image[i]=eval3(x,y,z);
    // Each column is a product with one leaf replaced by a basis vector.
    for(let a=0;a<18;a++){
      const u=1<<(a%6);
      const v=a<6?eval3(u,y,z):a<12?eval3(x,u,z):eval3(x,y,u);
      for(let b=0;b<24;b++)if((v>>b)&1)rows[i*24+b]|=1<<a;
    }
  }
  if(cert.length!==1048576)throw Error('length');
  const left=new Int32Array(36),right=new Int32Array(36);
  for(let v=0;v<cert.length;v++){
    const i=cert[v]%32768,j=Math.floor(cert[v]/32768);
    const target=(v%32)+64*((v>>5)%32)+4096*((v>>10)%32)+262144*(v>>15);
    if(j>=32768||(image[i]^image[j])!==target)throw Error('value '+v);
    left.fill(0); right.fill(0);
    for(let b=0;b<24;b++){
      let l=rows[i*24+b],r=rows[j*24+b];
      for(;;){
        if(!(l|r))throw Error('singular '+v);
        const k=l?31-Math.clz32(l&-l):49-Math.clz32(r&-r);
        if(!(left[k]|right[k])){left[k]=l;right[k]=r;break;}
        l^=left[k];r^=right[k];
      }
    }
  }
  console.log('Verified all 1048576 targets and all 24-row ranks.');
};
