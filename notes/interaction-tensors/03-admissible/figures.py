from pathlib import Path
navy='#142f40';green='#006965';red='#a54020';gray='#b3c3bd'
def start(h):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="1080" height="{h}" viewBox="0 0 1080 {h}" font-family="Georgia,serif" fill="{navy}"><rect width="1080" height="{h}" fill="#f7f6f0"/>']
def text(x,y,t,z=23,c=navy):
    S.append(f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="middle" fill="{c}">{t}</text>')
def line(x,y,a,b,c=gray,w=2):
    S.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{w}"/>')
def node(x,y,t,c):
    S.append(f'<circle cx="{x}" cy="{y}" r="23" fill="{c}"/>')
    text(x,y+7,t,20,"white")
def save(f):Path(f+'.svg').write_text(''.join(S+['</svg>']),encoding='utf8')
S=start(286)
line(540,18,540,268)
for i in range(2):
    x=82+534*i
    text(x+187,38,('I    Two consistent rows','II    A transposition')[i],25)
    for j,name in enumerate(('AB','BC','CA','AB')):
        text(x+125*j,80,name,20)
    for j in range(3):
        for b in range(2):
            line(x+125*j,121+68*b,x+125*(j+1),121+68*(b^(i and j==2)),green if not b else red,4)
    for j in range(4):
        for b in range(2):
            node(x+125*j,121+68*b,str(b)+str(b^(i and j==2)),green if not b else red)
    text(x+187,256,('Two rows return to their origin','Neither row returns to its origin')[i],21)
save("holonomy")
S=start(301)
for i in range(3):
    m=180+360*i
    if i:line(m-180,12,m-180,289)
    text(m,40,('Star','Two blocks','Clique')[i],26)
    for j in range(2):
        for k in range(2):
            line(m-80,90+100*j,m+80,90+100*k,red if j*k else green,4)
    for j in range(2):
        node(m-80,90+100*j,('0','1')[j] if not i else ('00','11')[j],navy)
        node(m+80,90+100*j,('00','11')[j] if i!=0 else ('000','111')[j],navy)
    text(m,242,('one-bit neighbour','no one-bit neighbour','one selected square')[i],20)
    text(m,274,('K = 16,  D = 32','K = D = 32','positive cycle sign')[i],20)
# Reverse the four drawn signs for the last pair as needed by vertex switching.
for j,v in enumerate(S):
    if 'x1="820"' in v and 'stroke=' in v:S[j]=v.replace(red,green)
save("signs")
