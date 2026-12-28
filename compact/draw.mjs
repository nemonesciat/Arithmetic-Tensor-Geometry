import {figure} from '../tensor-space/src/publication/figure.ts'
import fs from 'node:fs'
for (const [id,a,b,view] of [
 ['product','1,2,0,0,1,0,0,0,1','2,0,0,-1,1,0,0,0,1','components'],
 ['iterate','1,1,0,0,1,0,0,0,1','1,0,0,0,1,0,0,0,1','dynamics'],
 ['rankone','1,0,0,2,0,0,0,0,0','2,1,0,0,0,0,0,0,0','components'],
 ['balance','2,0,0,0,0.5,0,0,0,1','1,0,0,0,1,0,0,0,1','dynamics']]){
 const scene={format:'tensor-space.schematic/1',source:'A = matrix('+a+')\nB = matrix('+b+')\nC[i,k] = A[i,j] B[j,k]',t:0,layout:{}}
 const out=figure(scene,{node:'C',view,style:'color',title:{product:'One output from three slices',iterate:'Iterating a shear',rankone:'One surviving channel',balance:'Stretch and compensation'}[id]})
 for (const ext of ['pdf','json','svg'])fs.writeFileSync('art/'+id+'.'+ext,out[ext])
}
