use std::io::{self,Read};
type Set=u128;
#[derive(Clone,Copy)]struct Row{a:Set,b:i32,w:i32}
struct Data {rows:Vec<Row>, idx:Vec<Vec<usize>>, nodes:u64,leaves:u64,live:u64}

fn feasible(r:&[Row],s:Set)->bool{
 let mut uf=[(0usize,0i32,0i32);129];
 for i in 0..129{uf[i]=(i,1,0);}
 fn get(u:&[(usize,i32,i32);129],mut i:usize)->(usize,i32,i32){
   let (mut a,mut b)=(1,0);
   while u[i].0!=i {let (j,c,d)=u[i];b+=a*d;a*=c;i=j;}
   (i,a,b)
 }
 loop{
 let mut change=false;
 for row in r{
    let mut m=row.a&s;
    let mut ids=[0usize;10];let mut co=[0i32;10];let mut n=0;
    let mut k=2*row.w;
    while m!=0{
      let i=m.trailing_zeros() as usize;m&=m-1;
      let (j,c,d)=get(&uf,i);k-=d;
      if j==128{continue}
      let mut h=0;while h<n&&ids[h]!=j{h+=1;}
      if h==n{ids[h]=j;n+=1;}co[h]+=c;
    }
    let mut i=0;while i<n{if co[i]==0{n-=1;co[i]=co[n];ids[i]=ids[n];}else{i+=1;}}
    if n==0{if k!=0{return false}}
    if n==1&&k%co[0]==0{let v=k/co[0];if v<=0||v>6{return false}uf[ids[0]]=(128,0,v);change=true;}
    if n==2&&co[0].abs()==1&&co[1].abs()==1{uf[ids[0]]=(ids[1],-co[1]*co[0],k*co[0]);change=true;}
 }
 if !change{return true}
 }
}
fn visit(d:&mut Data,mut y:Set,mut n:Set, mut check:Set, sat:Set){
 d.nodes+=1;
 while check!=0{
 let i=check.trailing_zeros() as usize;check&=check-1;
 for &j in &d.idx[i]{
    let r=d.rows[j];let m=r.a&!(y|n);let k=r.b-(r.a&y).count_ones() as i32;
    let count=m.count_ones() as i32;
    if k<0||k>count{return}
    if count==0{continue}
    if k==0{n|=m;check|=m;}
    if k==count{y|=m;check|=m;}
 }
 }
 let todo=!(y|n);
 if todo==0{
    d.leaves+=1;
    if feasible(&d.rows,y|sat){d.live+=1;if d.live<=40{println!("candidate {} {}",y|sat,sat);}}
    return
 }
 let mut score=[0u16;128];
 for row in &d.rows{
   let mut m=row.a&todo;if m==0{continue}
   let w=match m.count_ones(){2=>90,3=>12,4=>4,5=>2,_=>1};
   while m!=0{score[m.trailing_zeros() as usize]+=w;m&=m-1;}
 }
 let mut i=todo.trailing_zeros() as usize;
 for j in i+1..128{if score[j]>score[i]{i=j}}
 let b=1u128<<i;
 visit(d,y|b,n,b,sat);visit(d,y,n|b,b,sat);
}
fn main(){
 let mut raw=String::new();io::stdin().read_to_string(&mut raw).unwrap();let mut s=raw.split_whitespace();
 let cases:usize=s.next().unwrap().parse().unwrap();
 let mut rows:Vec<Row>=(0..256).map(|_|Row{a:s.next().unwrap().parse().unwrap(),w:s.next().unwrap().parse().unwrap(),b:0}).collect();
 for t in 0..cases{
  for row in &mut rows{row.b=s.next().unwrap().parse().unwrap();}
  let mut d=Data{rows:rows.clone(),idx:(0..128).map(|i|(0..256).filter(|&j|rows[j].a>>i&1==1).collect()).collect(),nodes:0,leaves:0,live:0};
  let total=rows.iter().map(|r| r.b).sum::<i32>() / 16;
  for a in 0..if total==47{128}else{129}{
   let sat=if a==128{0}else{1u128<<a};let mut n=sat;
   for (r,b) in d.rows.iter_mut().zip(rows.iter()){
      r.b=b.b;if b.a&sat!=0{r.b-=2;if b.w==3{n|=b.a;}}
   }
   if sat!=0 && d.rows.iter().any(|r| r.w==3 && r.a&sat!=0 && r.b!=0) {continue} visit(&mut d,0,n,!0,sat);

  }
  println!("case {} combined {} {} {}",t,d.nodes,d.leaves,d.live);
 }
}
