#let tensor = $⊗$
#show link: set text(fill:rgb("#00635c"))
#set document(title: "Arithmetic Tensor Geometry • From lengths to local–global proofs", author: ("Ben Krueger (curation)", "OpenAI Codex (text and diagrams)"))
#let teal=rgb("#00635c")
#let ink=rgb("#142f40")
#let rust=rgb("#ab4126")
#let muted=rgb("#415f6c")
#let pale=rgb("#e3f0eb")
#let sans="Segoe UI"
#set page(width: 612pt,height: 754pt,margin:(x:30pt,top:47pt,bottom:55pt),fill:rgb("#fffdf7"))
#set text(font:"Georgia",size:11.1pt,fill:ink,lang:"en")
#set par(leading:.60em,spacing:.68em,justify:false)
#show math.equation.where(block:true): set text(size:11.5pt,fill:teal)
#show heading.where(level:1): set text(font:"Georgia",size:22.5pt,weight:"regular",fill:ink)
#let sub(body)=block(above:10pt,below:6pt,text(fill:teal,size:11.8pt,weight:"bold",body))
#let note(body)=block(width:100%,inset:(left:11pt,y:3pt),stroke:(left:1.6pt+rust),text(size:10.4pt,fill:muted,body))
#let fig(file,h,cap)=block(width:100%,above:6pt,below:9pt)[
#align(center,image("art/"+file,width:100%,height:h,fit:"contain"))
#v(-3pt)
#set par(leading:.4em)
#align(center,text(font:sans,size:9.5pt,fill:muted,cap))]
#let tab(n,..args)=block(width:100%)[
#set text(font:sans,size:10pt)
#table(columns:(1fr,)*n,align:center+horizon,stroke:none,inset:4.6pt,fill:(x,y)=>if y==0 {teal} else if calc.odd(y) {pale} else {rgb("#f4f6ef")},..args.pos().enumerate().map(((i,v))=>if i < n {text(fill:white,weight:"bold",v)} else {v}))]

#let mast(pg,a,au,b,bu)={
 set text(font:sans,size:8.7pt,weight:"bold",fill:teal)
 place(top+left,dy:-27pt,block(width:100%)[ARITHMETIC TENSOR GEOMETRY #h(1fr) COMPACT EDITION   /   #pg #v(-4pt)#line(length:100%,stroke:.6pt+muted)])
 place(bottom+left,dy:30pt,block(width:100%)[#line(length:100%,stroke:.5pt+muted) #v(-4pt)#grid(columns:(1fr,1fr),gutter:24pt,link(au)[#a ↗],link(bu)[#b ↗])])
 place(top+left,dx:276pt,dy:38pt,line(end:(0pt,598pt),stroke:.45pt+rgb("#cdd9d3")))
}
#let topic(n,t,body)=block(width:100%,breakable:false)[
#text(font:sans,fill:rust,size:10pt,weight:"bold",n) #h(3pt)#text(size:14pt,fill:teal,weight:"bold",t)
#v(4pt)
#body]
#let hub=scale(x:66%,y:66%,reflow:true,box(width:393pt,height:117pt)[
#place(top+left,dx:72pt,dy:9pt,line(end:(-53pt,91pt),stroke:1pt+teal))
#place(top+left,dx:72pt,dy:9pt,line(end:(53pt,91pt),stroke:1pt+teal))
#place(top+left,dx:19pt,dy:100pt,line(length:106pt,stroke:1pt+teal))
#for (x,y) in ((0pt,-61pt),(-53pt,30pt),(53pt,30pt)){place(top+left,dx:72pt,dy:70pt,line(end:(x,y),stroke:1.4pt+rust))}
#place(top+left,dx:69pt,dy:67pt,circle(radius:3pt,fill:ink))
#place(top+left,dx:81pt,dy:52pt,text(size:10pt)[$120 degree$])
#place(top+left,dx:164pt,dy:11pt,block(width:212pt)[#set text(font:sans,size:11pt)
Three unit rays #h(1fr) $3$ \
#rect(width:202pt,height:8pt,fill:rust)
Half-perimeter #h(1fr) $3 sqrt(3)/2$ \
#rect(width:174.94pt,height:8pt,fill:teal)])
])
#let budget=align(center,block(width:250pt)[
#set text(font:sans,size:11pt)
Required gaps #h(1fr) Total 9 \
#grid(columns:(3fr,4fr,2fr),gutter:1pt,..(3,4,2).enumerate().map(((i,a))=>block(width:100%,inset:4pt,fill:(teal,ink,rust).at(i),align(center,text(white,str(a)))) ))
Available height #h(1fr) Allowance 8 \
#rect(width:88.89%,height:8pt,fill:muted)
])

#let bars=align(center,grid(columns:2,gutter:12pt,..(1,5).map(r=>block(width:125pt)[
#align(center,text(font:sans,size:10.5pt,weight:"bold",fill:teal,if r==1 {"One factor"} else {"Five factors"}))
#grid(columns:5,gutter:6pt,..range(5).map(j=>align(bottom+center,stack(dir:ttb,spacing:3pt,text(size:9pt,if j==3 {"1"} else if r==1 {"1/2"} else {"1/32"}),rect(width:17pt,height:46pt/(if j==3 {1} else {calc.pow(2,r)}),fill:if j==3 {rust} else {teal}),text(size:10pt,str(j))))))
#align(center,text(font:sans,size:10pt,if r==1 {"Rivals total 2"} else {"Rivals total 1/8"}))
])))
