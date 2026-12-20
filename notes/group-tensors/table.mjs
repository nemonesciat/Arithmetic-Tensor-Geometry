// Node 24. The first argument is the Tensor Space checkout.
import {writeFileSync} from 'node:fs'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'
import assert from 'node:assert/strict'
const {Plate,svg,pdf}=await import(pathToFileURL(resolve(process.argv[2],'src/publication/vector.ts')))
const p=new Plate(false)
p.w=720;p.h=340
const ink='182F49', teal='006B70', rust='9D411D'
const label=(x,y,s,n=17,c=ink)=>p.label(x,y,String(s),n,c,'sans')
label(360,24,'Which labels square to the identity?',21)
for (let k=0;k<2;k++) {
 const x=108+350*k
 const op=k?(a,b)=>a^b:(a,b)=>(a+b)%4
 const diag=[]
 label(x+72,55,k?'Klein four group  /  bitwise XOR':'Cyclic group  /  addition mod 4',17)
 for(let a=0;a<4;a++){
   label(x+42*a+19,82,a,15)
   label(x-20,116+42*a,a,15)
   for(let b=0;b<4;b++){
     const u=x+42*b,v=92+42*a,z=op(a,b)
     if(a===b)diag.push(z)
     const c=a===b?(z===0?teal:rust):'EBF0F5'
     p.line('M '+u+' '+v+' L '+(u+39)+' '+v+' L '+(u+39)+' '+(v+39)+' L '+u+' '+(v+39)+' Z',c,0.1,c)
     label(u+19,v+25,z,19,a===b?'FFFFFF':ink)
   }
 }
 assert.deepEqual(diag,k?[0,0,0,0]:[0,2,0,2])
 label(x+72,286,diag.filter(i=>!i).length+' of 4 labels square to 0',17,teal)
}
label(360,322,'Read row times column. On the diagonal, teal gives 0 and rust gives 2.',15)
const desc='Diagonal outputs are 0, 2, 0, 2 for the cyclic group and all zero for the Klein group.'
writeFileSync(new URL('table.svg',import.meta.url),svg(p,'Two groups of order four',desc))
writeFileSync(new URL('table.pdf',import.meta.url),pdf(p))
