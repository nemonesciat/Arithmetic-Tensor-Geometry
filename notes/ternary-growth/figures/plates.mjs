// Node 24. Pass the Tensor Space checkout as the first argument.
import {readFileSync,writeFileSync} from 'node:fs'
import {resolve} from 'node:path'
import {pathToFileURL} from 'node:url'
import assert from 'node:assert/strict'
const ts=f=>import(pathToFileURL(resolve(process.argv[2],f)))
const {Plate,svg,pdf}=await ts('src/publication/vector.ts')
const {interpolate,biquad,capped}=await ts('src/proofs/memory.ts')
const put=(name,data)=>writeFileSync(new URL(name,import.meta.url),data)
const navy='182F49',teal='006B70',rust='9D411D',gray='485E72',pale='D7EEEA',warm='FCE3CE',fog='ECF1F6',white='FFFFFF'
let p
function start(h){p=new Plate(false);p.w=720;p.h=h}
function label(x,y,s,size=17,c=navy,font='sans'){p.label(x,y,String(s),size,c,font)}
function line(x,y,u,v,c=gray,w=1){p.line('M '+x+' '+y+' L '+u+' '+v,c,w)}
function poly(pts,c,stroke=white,w=1){p.line(pts.map(([x,y],i)=>(i?'L ':'M ')+x+' '+y).join(' ')+' Z',stroke,w,c)}
function rect(x,y,w,h,c){poly([[x,y],[x+w,y],[x+w,y+h],[x,y+h]],c,c,0.1)}
function arrow(x,y,u,v,c=gray){
 const d=Math.hypot(u-x,v-y),a=(u-x)/d,b=(v-y)/d
 line(x,y,u-6*a,v-6*b,c,1.8)
 poly([[u,v],[u-9*a-4*b,v-9*b+4*a],[u-9*a+4*b,v-9*b-4*a]],c,c)
}
function save(name,title,desc){
 put(name+'.svg',svg(p,title,desc))
 put(name+'.pdf',pdf(p))
}
// VII. Compare the congruence trees at p=3, H=4.
start(282)
for(const [k,fan] of [[0,[3,3,3]],[1,[3,9]]]){
 const x=12+360*k,c=k?rust:teal
 const pos=(i,n)=>x+336*(i+.5)/n
 label(x+168,22,k?'Two digits together':'One digit at a time',19,c)
 let n=1
 const step=144/fan.length
 for(const [j,b] of fan.entries()){
   const y=48+j*step
   for(let i=0;i<n*b;i++){
     line(pos(Math.floor(i/b),n),y,pos(i,n*b),y+step,c,1.1)
   }
   for(let i=0;i<n;i++)rect(pos(i,n)-4,y-4,8,8,c)
   n*=b
 }
 assert.equal(n,27)
 for(let i=0;i<n;i++)rect(pos(i,n)-4,188,8,8,c)
 label(x+168,227,fan.map(b=>b-1).join(' + ')+' = '+fan.reduce((a,b)=>a+b-1,0)+' calls',19)
}
line(360,8,360,238,'C6D3DE')
label(360,265,'Each tree has 27 leaves. A split into b children costs b - 1 questions in the worst case.',17,gray,'roman')
save('branches','The same 27 profiles in number, different query costs','Three ternary levels require six questions. A ternary level followed by a nine-way split requires ten.')
// I. Align start orbits by their shared tail.
start(243)
const next=B=>{let r=0;while(2**r+r+1<B)r++;return 2**r+(B-r)*(B-r-1)/2}
let Bs=[30],ns=[3]
for(let i=0;i<3;i++){ns.push(ns[i]+Bs[i]+1);Bs.push(next(Bs[i]))}
assert.deepEqual(ns,[3,34,367,52883])
label(88,24,'Start',16,gray);label(420,24,'Successive nonzero digits of the complement',17,gray)
for(let j=0;j<2;j++){
 const y=77+96*j
 label(84,y+6,'B = '+Bs[j],20,navy,'italic')
 for(let i=j;i<4;i++){
  const x=198+145*i
  if(i<3){arrow(x+46,y,x+98,y);label(x+72,y-12,'+'+(Bs[i]+1),14,gray)}
  rect(x-44,y-21,88,42,i?pale:warm)
  label(x,y+7,ns[i]-(j?31:0),21,i?teal:rust)
  if(!j&&i)arrow(x,y+24,x,y+68,teal)
 }
}
label(194,179,'31 places earlier',15,teal)
label(360,233,'Columns align the shared tail. Horizontal spacing counts events, not digit distance.',16,gray,'roman')
save('digits','A shared tail of two digit sequences','The ones at positions 34, 367 and 52883 move to 3, 336 and 52852 for start 332.')
// II. Critical locus in a real projective chart.
start(294)
for(const [k,d] of [0,1].entries()){
 const cx=180+360*k,cy=157,S=76
 label(cx,24,d?'d = 1     Line and conic':'d = 0     Three lines',19)
 // Y+Z=1, u=X, v=Y-Z. 4YZ=1-v^2.
 const at=(x,y)=>[cx+S*x,cy-S*y]
 line(...at(-1.86,0),...at(1.86,0),'BACAD2')
 label(cx+151,cy+5,'X',16,gray,'italic')
 line(...at(0,-1.36),...at(0,1.36),teal,3)
 if(d){
  let pts=Array.from({length:121},(_,i)=>at(Math.cos(i*Math.PI/60),Math.sin(i*Math.PI/60)))
  p.line(pts.map((q,i)=>(i?'L ':'M ')+q.join(' ')).join(' '),rust,3)
 }else for(const v of [1,-1])line(...at(-1.72,v),...at(1.72,v),rust,3)
 for(const v of [1,-1]){rect(cx-4,cy-S*v-4,8,8,navy);label(cx+20,cy-S*v-10,v==1?'+1':'-1',15)}
 label(cx-30,cy-104,'X = 0',15,teal)
 if(!d){label(cx+105,cy-85,'Z = 0',15,rust);label(cx+105,cy+96,'Y = 0',15,rust)}
 if(d)label(cx+117,cy-62,'4YZ = X^2',15,rust)
}
line(360,10,360,260,'CFD9E0')
label(360,286,'Real chart Y + Z = 1. The vertical coordinate is Y - Z. Squares mark the two shared intersections.',16,gray,'roman')
save('critical','Changing the critical divisor','The fixed line crosses the residual pair of lines or the conic at the same two points.')
// III. Clip the simplex using the ordered threshold rule.
start(298)
const mu=.44,base=[[1,0,0],[0,1,0],[0,0,1]]
function clip(pts,k,high){
 const out=[]
 pts.forEach((a,i)=>{
 const b=pts[(i+1)%pts.length],inA=(a[k]>=mu)==high,inB=(b[k]>=mu)==high
 if(inA)out.push(a)
 if(inA!=inB)out.push(a.map((v,j)=>v+(b[j]-v)*(mu-a[k])/(b[k]-a[k])))
 })
 return out
}
function xy([x,y,z]){return [196*x+39*y+353*z,38*x+263*(y+z)]}
let region=base
for(let k=0;k<3;k++){
 poly(clip(region,k,true).map(xy),[pale,'DCE5FA','E5E7ED'][k],navy,1.3)
 region=clip(region,k,false)
}
poly(region.map(xy),warm,rust,2)
assert(region.every(x=>Math.abs(Math.min(...x)-.12)<1e-8))
for(const [x,y,s] of [[196,25,'(1,0,0)'],[49,286,'(0,1,0)'],[346,286,'(0,0,1)'],[196,127,'1'],[118,235,'2'],[275,235,'3'],[196,202,'4']])label(x,y,s,s.length==1?21:15,s=='4'?rust:navy)
label(545,46,'First coordinate reaching 0.44',18)
for(const [i,s] of ['First slot','Second slot, if the first misses','Third slot, if both others miss','No slot reaches the threshold'].entries()){
 const y=83+i*44
 rect(390,y-21,30,30,[pale,'DCE5FA','E5E7ED',warm][i]);label(405,y,i+1,17);label(562,y,s,16,i==3?rust:navy)
}
label(540,264,'In region 4 every coordinate exceeds 0.12.',16,rust,'roman')
save('cover','The fourth rectangle on the simplex','The residual central triangle remains after three ordered tests at threshold 0.44.')
// IV. Observe identical leaf values with two different rules.
start(275)
for(const [k,s] of ['Left pair is zero','Either pair is zero'].entries()){
 const x=180+360*k
 label(x,25,s,20)
 for(let j=0;j<2;j++){
 const y=65+106*j
 const bits=j?[1,0,0,0]:[0,0,1,0]
 for(let a=0;a<2;a++){
 const cx=x-130+a*112
 line(x-74,y,cx,y+24,navy,2)
 if(k||!a)rect(cx-44,y+38,88,38,a==j?pale:fog)
 for(let b=0;b<2;b++){
 const bx=cx-20+b*40
 line(cx,y+24,bx,y+39,navy,2);label(bx,y+64,bits[2*a+b],19)
 }
 rect(cx-4,y+20,8,8,navy)
 }
 rect(x-78,y-4,8,8,navy)
 label(x+107,y+39,j&&!k?'NO':'YES',19,j&&!k?rust:teal)
 }
}
line(360,8,360,264,'C9D8DE')
label(358,267,'The second row swaps the two subtrees. Shading marks the leaf pairs tested.',16,gray,'roman')
save('siblings','Which question sees a swap?','Swapping 00 and 10 changes the answer to the left-only question while the symmetric event survives.')
// V. One primitive direction over Z/8.
start(250)
label(120,26,'Allowed additions',16,gray)
label(471,26,'Odd multiplier u of the array (1, 2, 0, 0)',18)
for(let j=0;j<3;j++){
 const y=57+j*64
 label(115,y+24,['Multiples of 4','Multiples of 2','All integers'][j],18)
 for(let i=0;i<2**j;i++){
 const w=118*4/2**j
 rect(236+w*i,y,w-6,40,[pale,warm,'DCE5FA',fog][i])
 }
 for(const [i,u] of [1,5,3,7].entries())label(292+118*i,y+27,u,21)
}
label(465,244,'One band groups multipliers with indistinguishable readings.',16,gray,'roman')
save('reference','A direction splits as references become finer','Multipliers 1 and 5 stay together modulo four, as do 3 and 7. All four separate with arbitrary references.')
// VI. The replay fixes a pivot and removes two invisible top bits.
const {steps,sampleValues}=JSON.parse(readFileSync(new URL('../../../companions/visual-proofs/adaptive-17.json',import.meta.url)))
const cost=(C,{x,y})=>capped(biquad(C,x,y),2,3)
const E=[[1,0],[1,1],[1,2],[1,3],[0,1],[2,1]],grid=E.flatMap(x=>E.map(y=>({x,y})))
const candidates=Array.from({length:256},(_,id)=>{
 const V=sampleValues.map((s,i)=>i?((s%2?1:2)*(1+2*((id>>(i-1))&1))):1)
 const C=interpolate(V)
 assert(steps.slice(0,9).every(q=>cost(C,q)==q.answer))
 return {id,V,P:grid.map(q=>cost(C,q)),answers:steps.map(q=>cost(C,q))}
})
assert.equal(new Set(candidates.map(c=>c.P.join(''))).size,256)
const stages=Array.from({length:9},(_,k)=>{
 const group=candidates.filter(c=>steps.slice(9,9+k).every((q,i)=>c.answers[9+i]==q.answer))
 assert.equal(group.length,256>>k)
 return group
})
assert.deepEqual(stages[8][0].V,sampleValues)
start(275)
for(const [j,k] of [0,2,4,8].entries()){
 const x=9+j*180
 label(x+80,22,'After '+(k+9)+' calls',17)
 for(let i=0;i<256;i++){
 const a=x+i%16*10,b=42+Math.floor(i/16)*10
 const hit=stages[k].some(c=>c.id==i)
 rect(a,b,8,8,hit?(k===8?rust:teal):fog)
 if(hit&&k===8)p.box(a-3,b-3,15,15,rust)
 if(hit&&k===8)rect(a,b,9,9,rust)
 }
 label(x+80,231,stages[k].length+(k===8?' profile':' profiles'),19,k===8?rust:teal)
}
label(360,263,'Each square keeps its address. Pale squares have been ruled out by the answers so far.',16,gray,'roman')
save('learning','An evolving set of possible profiles','After 9, 11, 13 and 17 calls, 256, 64, 16 and one possible profile remain.')
start(235)
const B=[0,0,1,0,1,0,1,0,-2],Bp=B.slice();Bp[8]+=2
for(let k=0;k<2;k++){
 const x=86+355*k
 label(x+112,23,k?"B' = B + 2tz":"B = t + z + tz(tz - 2)",19,navy,'italic')
 for(let i=0;i<2;i++){
 label(x+54+i*114,51,'z = '+(2+4*i),15,gray)
 label(x-29,96+i*68,'t = '+(2+4*i),15,gray)
 for(let j=0;j<2;j++){
 const a=x+j*114,b=60+i*68,n=biquad(k?Bp:B,[1,i*4+2],[1,j*4+2]),v=capped(n,2,4)
 assert.equal(v,i==j?2:4-k)
 rect(a,b,110,64,i==j?pale:warm)
 label(a+55,b+26,'cost '+v,19,i==j?teal:rust)
 label(a+55,b+49,'residue '+n%16,15,gray)
 }
 }
}
label(360,223,'Here x = y = 1. The residues are modulo 16. Only the off-diagonal costs change.',17,navy,'roman')
save('corners','The diagonal witness','The off-diagonal costs fall from four to three. Both diagonal costs remain two.')
const template=readFileSync(new URL('replay.template.html',import.meta.url),'utf8')
put('replay.json',JSON.stringify({candidates,steps,grid})+'\n')
put('learning.html',template.replace('DATA24',JSON.stringify({candidates,steps,grid})))
for(const [k,group] of stages.entries()){
 const q=steps[k+9]
 if(q){
  assert.equal(q.answer,2)
  assert(group.every(c=>[2,3].includes(c.answers[9+k])))
  assert.equal(group.filter(c=>c.answers[9+k]===2).length,group.length/2)
 }
 const forced=grid.filter((_,i)=>group.every(c=>c.P[i]===group[0].P[i])).length
 assert.equal(forced,[24,25,26,28,30,32,33,34,36][k])
 console.log('Calls',k+9,'profiles',group.length,'known readings',forced)
}
