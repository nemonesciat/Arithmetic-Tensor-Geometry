"""Optional PDF typesetting only. Run with the textbook's ReportLab installation."""
import csv
from collections import Counter
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor

root=Path(__file__).resolve().parent
for key,win,lin in [('R','georgia','Serif'),('B','georgiab','Serif-Bold'),('H','segoeuib','Sans-Bold')]:
    f=Path('C:/Windows/Fonts')/(win+'.ttf')
    pm.registerFont(TTFont(key,str(f if f.exists() else Path('/usr/share/fonts/truetype/dejavu/DejaVu'+lin+'.ttf'))))
ink,teal,rust,mint,pale,cream,gold=map(HexColor,['#142F42','#006B68','#A63F29','#72E1BF','#E2F1EC','#FFFCF4','#FFC373'])
pdf=Canvas(str(root/'Field-guide.pdf'),pagesize=(500,780),invariant=1)
pdf.setTitle('What Survives Transformation?   /   Mathematical experiments 01 and 02')
pdf.setAuthor('ChatGPT')
def rect(x,y,w,h,k):
    pdf.setFillColor(k)
    pdf.rect(x,780-y-h,w,h,fill=1,stroke=0)
def text(x,y,s,f='R',size=13,k=ink,center=False):
    s=str(s)
    if center:x-=pm.stringWidth(s,f,size)/2
    assert 2<x and x+pm.stringWidth(s,f,size)<498,s
    pdf.setFillColor(k)
    pdf.setFont(f,size)
    pdf.drawString(x,780-y,s)
def check(bottom, limit):
    if bottom>limit:raise ValueError((bottom,limit))

def para(y,s):
    row=''
    for word in s.split():
        if pm.stringWidth((row+' '+word).strip(),'R',13)>414:
            text(43,y,row)
            y+=19
            row=''
        row=(row+' '+word).strip()
    text(43,y,row)
    return y+19
def heading(y,s):
    text(43,y,s,'H',15,teal)
def page(n,title,sub):
    rect(0,0,500,780,cream)
    rect(0,0,500,72,ink)
    text(43,27,'WHAT SURVIVES TRANSFORMATION?     /     VOLUME II','H',10,mint)
    text(43,53,'EXPERIMENT  0'+str((n+1)//2),'H',12,gold)
    text(186,53,sub,'H',12,cream)
    text(42,119,title,'B',min(23,414/pm.stringWidth(title,'B',1)))
    text(43,760,'MATHEMATICAL EXPERIMENTS      /      CC BY 4.0','H',10,teal)
    text(433,760,'0'+str(n),'H',11,teal)
def table(y,rows,widths,h=31):
    for i,row in enumerate(rows):
        x=43
        for s,w in zip(row,widths):
            rect(x,y,w-1,h-1,ink if not i else pale if i%2 else cream)
            text(x+w/2,y+h/2+4,s,'H',11,cream if not i else ink,True)
            x+=w
        y+=h
def note(title,body):
    y=661
    rect(42,y,416,76,pale)
    text(55,y+22,title,'H',11,teal)
    for i,s in enumerate(body):text(55,y+44+18*i,s,'R',12)
def records(path):
    with (root/path).open(encoding='utf8') as f:return list(csv.DictReader(f))
census=records('01-orbits/census.csv')
ledger={r['address']:r for r in records('02-seven-products/ledger.csv')}
page(1,'One product, many recipes','Chapter 29     /     pp. 588–601')
check(para(157,'Can two instructions give exactly the same answer on every input and still cost different amounts to run? Start with Strassen’s seven products. Work with zeros and ones, so adding two ones gives zero.'), 242)
heading(249,'Change only the middle basis')
for j,(s,values) in enumerate([('Identity','1001'),('Shear','1101')]):
    x=148+204*j
    for i,v in enumerate(values):
        a=x-39+40*(i%2)
        b=271+39*(i//2)
        k=rust if j and i==1 else teal if v=='1' else pale
        rect(a,b,38,37,k)
        text(a+19,b+25,v,'H',16,cream if k!=pale else ink,True)
    text(x,371,s,'H',12,ink,True)
check(para(405,'The shear adds the second coordinate to the first. Apply it twice and the original coordinate returns. Read each matrix across the rows to find its code in the census.'), 480)
data=[next(r for r in census if r['A']==r['C']=='1001' and r['B']==b) for b in ('1001','1101')]
table(480,[['Middle','Left','Right','Output','Additions']]+[[r[k] for k in ('B','left','right','output','total')] for r in data],[90,73,73,83,95])
check(para(594,'Each input now takes two more additions. The output still takes eight. We count each sum separately. Sharing intermediate sums would change the question.'), 660)
note('REPRODUCE     /     From the experiments folder',['Run python 01-orbits/run.py and open census.csv as text.','Compare the two rows with A = C = 1001 and B as above.'])
pdf.showPage()
page(2,'What survives all 216 changes?','Chapter 29     /     The census')
check(para(156,'There are three choices for the first nonzero column of an invertible binary matrix and two for the second. Choose one matrix in each of three positions. This gives 6 × 6 × 6 = 216 changes.'), 231)
heading(245,'From ordered lists to collections')
check(para(276,'Sort the seven terms of each recipe together, keeping each term intact. Each sorted collection occurs six times. Each dot below represents one collection of seven terms.'), 349)
counts=Counter({r['collection']:r['total'] for r in census}.values())
for i,(cost,count) in enumerate(sorted(counts.items())):
    y=370+39*i
    text(44,y,cost+' additions','H',11)
    for j in range(count):
        pdf.setFillColor(teal)
        pdf.circle(149+11*j,784-y,4,stroke=0,fill=1)
    text(436,y,count,'H',13,rust,True)
heading(499,'A test that leaves no binary input out')
check(para(530,'Four binary entries give 16 possible matrices. For every recipe the program tries all 16 × 16 input pairs and compares the four answers with ordinary matrix multiplication. All 55,296 comparisons agree.'), 611)
check(para(616,'This counts the orbit of our starting recipe. Other seven-product recipes would require a separate classification.'), 662)
note('BREAK ONE INSTRUCTION',['Remove the first product from the top left output. For two','inputs coded 1000, that entry falls from 1 to 0.'])
pdf.showPage()
page(3,'Nine addresses, seven products','Chapter 30     /     pp. 632–638')
check(para(155,'Three players play two rounds. Each round has one winner. Give each player a letter recording the rounds they won. In bca, player one wins first, player two wins second and player three wins neither.'), 239)
table(244,[['a','b','c','d'],['Neither','First only','Second only','Both']],[100,105,109,100],28)
heading(338,'Where the nine ones belong')
table(358,[['First / second','Player 1','Player 2','Player 3'],['Player 1','daa','bca','bac'],['Player 2','cba','ada','abc'],['Player 3','cab','acb','aad']],[99,105,105,105],28)
check(para(499,'Read the first winner down the left and the second across the top. Each listed address must score 1. The other 55 must score 0. We can check all 64 without rounding a single fraction.'), 581)
heading(585,'A different arithmetic')
check(para(612,'Here we need halves and quarters. In the binary field from the first experiment, two equals zero and has no inverse.'), 660)
note('REPRODUCE     /     From the experiments folder',['Run python 02-seven-products/run.py and open ledger.csv.','Find aaa, bca and ada. Predict their totals before looking.'])
pdf.showPage()
page(4,'How an impossible win disappears','Chapter 30     /     Exact cancellation')
check(para(156,'At aaa nobody wins either round. Six nonzero contributions must cancel. At bca four quarters must survive. Follow each row across the seven products and add the entries.'), 239)
table(247,[['Address',*range(1,8),'Sum']]+[[key,*[ledger[key]['row'+str(i)] for i in range(1,8)],ledger[key]['total']] for key in ['aaa','bca','ada']],[72]+[42]*7+[48],30)
heading(406,'Could six products do it?')
check(para(437,'The ledger proves that seven suffice. For a lower bound, fix the first player’s weights to (a, b, c, d). The resulting board has determinant a to the fourth power. At a = 1 it has rank four.'), 521)
check(para(530,'When a = 0, the first readings must detect every nonzero triple (b, c, d). Choose three independent readings. Restore a = 1 and solve for b, c, d to silence those three. At least four other products must still build the board. The full argument is in the second README.'), 649)
note('BREAK ONE SIGN',['Reverse the fifth multiplier. At aaa the contribution of −1/4','becomes +1/4. The impossible score rises from zero to 1/2.'])
pdf.showPage()
pdf.save()
