fn main(){
let mut sets=[0u64;16];for x in 0u32..16{for s in 0u32..16{let k=x.count_ones()/2+s.count_ones()/2+(x&s).count_ones()+s.count_ones();if k%2==0{sets[s as usize]|=1u64<<(4*x)}}}
let mut count=0;
fn rec(j:usize,d:usize,e:u64,s:&[u64;16],count:&mut usize){
 if d==0{
 if (0..16).all(|j| ((e>>(4*j))&15)>=4){*count+=1;println!("{:016x}",e-0x4444444444444444)}return}
 for i in j..16{rec(i,d-1,e+s[i],s,count)}
}
let n:usize=std::env::args().nth(1).unwrap().parse().unwrap();assert!((43..=47).contains(&n));rec(0,n-32,0,&sets,&mut count);
}
