"""Pass both known realizations through the actual pruning kernels.
The control harness substitutes only the main function in search.rs."""
from pathlib import Path
from faces import *
from moments import write
from check_counts import build
import subprocess
harness="""
 let mut raw=String::new();io::stdin().read_to_string(&mut raw).unwrap();let mut s=raw.split_whitespace();
 let _cases:usize=s.next().unwrap().parse().unwrap();
 let mut rows:Vec<Row>=(0..256).map(|_|Row{a:s.next().unwrap().parse().unwrap(),w:s.next().unwrap().parse().unwrap(),b:0}).collect();
 for row in &mut rows{row.b=s.next().unwrap().parse().unwrap();}
 let support:Set=s.next().unwrap().parse().unwrap();
 let root:Set=s.next().unwrap().parse().unwrap();
 let mut d=Data{rows:rows.clone(),idx:(0..128).map(|i|(0..256).filter(|&j|rows[j].a>>i&1==1).collect()).collect(),nodes:0,leaves:0,live:0};
 let mut n=!support;
 for (r,b) in d.rows.iter_mut().zip(rows.iter()){
   if b.a&root!=0{r.b-=2;if b.w==3{n|=b.a;}}
 }
 visit(&mut d,0,n,!0,root);
 assert_eq!(d.live,1);
}
"""
Path('control.rs').write_text(Path('search.rs').read_text().split('fn main(){')[0]+'fn main(){'+harness)
exe=build('control')
for name in ['det','shared']:
    a=[int(x) for x in Path(name+'.txt').read_text().strip()]
    support=sum(1<<i for i,x in enumerate(a) if x)
    sat=sum(1<<i for i,x in enumerate(a) if x==3)
    y=[sum((a[i]>0)+(a[i]==3) for i,(s,c) in enumerate(P) if c^(s&x)==b) for x in R for b in R]
    write([y])
    subprocess.run([exe],input=Path('targets.txt').read_text()+f' {support} {sat}',text=True,check=True)
    print(name,'support recovered')
