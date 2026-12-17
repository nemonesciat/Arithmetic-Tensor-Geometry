"""Chapter 40. Rates and supporting planes."""
from math import cos, sin, pi, sqrt
from reportlab.graphics.shapes import Polygon

sizes40=dict(clocks40=145,budget40=162,late40=143,ruler40=169,pin40=169,
             idle40=120,race40=125,face40=133,turn40=145,stages40=143,
             limit40=128,marked40=134,band40=153)

def draw40(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def shape(points):
        d.add(Polygon([z for x,y in points for z in (x,d.height-y)],fillColor=pale,strokeColor=None))
        for a,b in zip(points,points[1:]+points[:1]):
            line(*a,*b,teal,1.5)
    def ray(x,y,r,a,color):
        end=x+r*cos(a),y-r*sin(a)
        line(x,y,*end,color,2)
        dot(*end,color,3.5)
    if name=='clocks40':
        table([['Operator','Start','Tick 1','Tick 2','Tick 3'],['First','1','1/2','1/4','1/8'],
               ['Second','1','1/4','1/16','1/64']],[106,68,85,85,86])
    elif name=='budget40':
        line(92,83,270,83,gray)
        line(172,7,172,158,gray)
        for i in range(100):
            def pt(j):return 172+64*cos(j*pi/50),83-64*sin(j*pi/50)
            line(*pt(i),*pt(i+1),teal,1)
        for angle in (0,pi/4):ray(172,83,64,angle,rust)
        dot(172,83,ink,3)
        label(158,100,'O')
        label(286,42,'(1/√2, 1/√2)')
        label(283,100,'(1, 0)')
    elif name=='late40':
        table([['Lamp','Start','Tick 6','Tick 7'],['First','100','25/1024','25/4096'],
               ['Second','1','16/1024','32/4096']],[100,80,125,125])
    elif name in ('ruler40','pin40'):
        pin=name=='pin40'
        pts=[(190,79),(210,19),(360,38),(338,139),(213,149)]
        shape(pts)
        for z in pts:dot(*z,teal,3)
        for x in (59,190):line(x,7,x,160,gray,1)
        line(59,79,190,79,rust,2)
        for x in (59,190):dot(x,79,ink,3.5)
        label(43,83,'O')
        label(170,96,'p' if pin else 'A')
        label(122,66,'Distance' if pin else 'First contact',rust)
        if pin:
            line(180,79,180,69,ink)
            line(180,69,190,69,ink)
            label(274,86,'u · v ≥ ‖p‖',teal,13)
        else:
            line(88,124,148,124,ink)
            for dy in (-4,4):line(140,124+dy,148,124,ink)
            label(118,143,'u')
    elif name=='idle40':
        table([['Speed','At −1','At 1','Least'],['+1','−1','+1','−1'],['−1','+1','−1','−1'],
               ['0','0','0','0']],[110,106,106,108])
    elif name=='race40':
        table([['Direction','211','121','112'],['(1, 1, 1) / √3','1/√3','1/√3','1/√3'],
               ['(2, 2, 1) / 3','1/3','1/3','1']],[160,90,90,90])
    elif name=='face40':
        line(46,68,386,68,gray)
        for x,t,b,k in [(60,'O','0',ink),(160,'211, 121, 112','1/√3',teal),(360,'111','√3',rust)]:
            line(x,53,x,83,k,1)
            dot(x,68,k,4)
            label(x,38,t,k)
            label(x,102,b,k)
    elif name=='turn40':
        for c in (104,326):
            for a in (-40,40):
                line(c+a,31,c+a,111,gray,.7)
                line(c-40,71+a,c+40,71+a,gray,.7)
                for b in (-40,40):dot(c+a,71+b,teal if c==104 or (a,b)==(40,-40) else gray,4 if c==104 or (a,b)==(40,-40) else 1.6)
            dot(c,71,ink,3)
            label(c-12,87,'O')
        line(326,71,366,31,rust,1.7)
        label(104,137,'Distance 0',teal)
        label(326,137,'Distance √2',rust)
        label(215,61,'Turn both')
        line(178,75,252,75,ink)
        for y in (70,80):line(243,y,252,75,ink)
    elif name=='stages40':
        for c,w,h,a,t in [(64,30,30,0,'Input frame'),(207,50,18,0,'Stretch'),(360,50,18,.48,'Output turn')]:
            shape([(c+x*cos(a)+y*sin(a),62-x*sin(a)+y*cos(a)) for x,y in [(-w,-h),(w,-h),(w,h),(-w,h)]])
            label(c,133,t)
    elif name=='limit40':
        line(64,108,229,108,gray)
        for a in (.08,.27,.38):ray(64,108,136,a,teal)
        ray(64,108,136,.49,rust)
        dot(64,108,ink,3)
        label(48,112,'O')
        label(266,44,'Limiting axis',rust)
        label(276,86,'Earlier choices',teal)
    elif name=='marked40':
        table([['Address','Limiting score','Multiplier'],['11','3','1/8'],['12','1','1/2'],['22','0','8']],[113,167,150])
    elif name=='band40':
        line(65,8,65,127,ink)
        line(65,127,385,127,ink)
        shape([(65,19),(335,86),(335,116),(65,49)])
        label(153,22,'log length')
        label(210,144,'Budget')
        label(370,92,'−D',rust)
        label(370,119,'−D',rust)
