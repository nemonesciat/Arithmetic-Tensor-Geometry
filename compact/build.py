from pathlib import Path
import sys, re, json

import typst
import pymupdf as fitz
for name in ('product','rankone','iterate','balance'):
 src=fitz.open('art/'+name+'.pdf')
 w,h=src[0].rect.width,src[0].rect.height
 clip=fitz.Rect(0,h*.093,w,h*(.706 if name in ('product','rankone') else .750))
 new=fitz.open()
 new.new_page(width=w,height=clip.height).show_pdf_page(fitz.Rect(0,0,w,clip.height),src,0,clip=clip)
 new.save('art/'+name+'-panel.pdf')
 new.close();src.close()
pages=Path("course.txt").read_text("utf8").strip().split("\n\n")
base='https://github.com/nemonesciat/Arithmetic-Tensor-Geometry/'
o=Path("layout.typ").read_text("utf8")
titles="""Lengths and hidden coordinates
Rank and the cost of multiplication
Exact recovery from approximate data
Arithmetic and waves on a grid
How a lattice exchanges scales
The symmetry of the zeta function
Two ways to count a product
What survives a change of basis
When can a tensor disappear?
Compression and communication
From spectral prices to a sharp exponent
Local errors and global bounds
Counting across primes
Labels and orders of vanishing
Power equations and elliptic curves
From tensor powers to prime fibers""".splitlines()
topics="""Gram matrices
Contraction
A shared label
Strassen’s seven products
Border rank
Minkowski’s theorem
Gaussian integers
Fourier inversion
Poisson summation
The theta identity
The Mellin transform
Analytic continuation
Frequency collisions
Prime-adic distance
Heights of planes
Smith factors
Tensor scaling
Separating weights
Singular values
Planar wires
The spectrum
The exponent 2/√3
Two kinds of error
Adelic comparison
Multiple targets
Riemann hypothesis
The abc inequality
Periods
Beal’s conjecture
Birch and Swinnerton-Dyer
The register test
Prime fibers and gluing""".splitlines()
links=[];blocks=[]
for i,page in enumerate(pages,1):
 title,ref,*items=page.splitlines()
 label,url=ref.split('|')
 if url.startswith('oa:'):url='https://github.com/openai/math/tree/main/preprints/'+url[3:]+'-2026'
 elif url.startswith('wiki/'):url=base+url
 elif not url.startswith('https'):url=base+'blob/main/'+url
 if i==22:label='Alman et al.   /   Universal rank exponent'
 if i>=23:label=('OpenAI   /   '+topics[i-1] if i<32 else 'Volume III   /   Frobenius and reconstruction')
 links.append(f'"{label}","{url}"')
 part=''
 for item in items:
  if item.startswith('@'):
   file,h,cap=item[1:].split('|');s=f'#fig("{file}",{round(float(h)*.79)}pt,[{cap}])'
  elif item.startswith('!'):
   a=item[1:].split('|');s='#tab('+a[0]+','+','.join('['+x+']' for x in a[1:])+')'
  elif item.startswith('>'):s='#note['+item[1:]+']'
  elif item.startswith(':'):s='#sub['+item[1:]+']'
  elif item.startswith('='):s='$ '+item[1:]+' $'
  else:s=item
  part+=s+'\n\n'
 blocks.append(f'#topic("{i:02}","{topics[i-1]}")[\n'+part+']')
for j,title in enumerate(titles):
 if j:o+='\n#pagebreak()\n'
 o+=f'#mast("{j+1:02}",{links[2*j]},{links[2*j+1]})\n= {title}\n'
 o+='#grid(columns:(1fr,1fr),gutter:24pt,['+blocks[2*j]+'],['+blocks[2*j+1]+'])\n'
Path('ATG.typ').write_text(o,'utf8')
try:typst.compile("ATG.typ",output="ATG-16.pdf")
except typst.TypstError as e:print(e.diagnostic[:1250]);raise SystemExit(1)
