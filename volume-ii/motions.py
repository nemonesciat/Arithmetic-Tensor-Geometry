"""Vector illustrations for the interlude after Chapter 34."""
from math import cos, sin, pi, hypot, exp

motion_sizes = dict(meters34b=148, powers34b=128, field34b=151,
                    frames34b=150, trace34b=133, tangent34b=158,
                    slots34b=142, probes34b=142, valley34b=164,
                    paths34b=139)


def draw_motion(name,d,line,box,dot,label,table,ink,teal,rust,pale,cream,gold,gray):
    def arrow(x,y,X,Y,color):
        length = hypot(X-x,Y-y)
        a,b = (X-x)/length,(Y-y)/length
        line(x,y,X,Y,color,1.5)
        for i in (-1,1):
            line(X,Y,X-5*a+2.5*i*b,Y-5*b-2.5*i*a,color,1.5)

    def curve(f,a,b,k):
        p = f(a)
        for i in range(1,81):
            q=f(a+(b-a)*i/80)
            line(*p,*q,k,1.8)
            p=q

    if name=='meters34b':
        for j,x in enumerate((108,322)):
            label(x,16,('Area','Sum of squared sides')[j],ink,12)
            line(x-89,110,x+89,110,gray,.65)
            line(x,30,x,114,gray,.65)
            curve(lambda t:(x+95*t,88-(30*(exp(2*t)+exp(-2*t)-2) if j else 0)),-.63,.63,teal)
            line(x-29,88,x+29,88,rust,1.2)
            dot(x,88,rust,3.2)
            label(x,131,'Time 0')
    elif name=='powers34b':
        table([['Apply','Result at x','Value at 2','Term at 2'],
               ['Identity','x³','8','8'],['D','3x²','12','12t'],
               ['D twice','6x','12','6t²'],['D three times','6','6','t³']],[115,105,105,105])
    elif name=='field34b':
        for x in (41,86,131,176):
            for y in (39,70,101):arrow(x-11,y,x+11,y,gray)
        line(30,70,141,70,teal,2)
        for x in (30,85,140):dot(x,70,teal,3)
        for i in range(12):
            a=i*pi/6
            x,y=322+46*cos(a),69-46*sin(a)
            arrow(x+8*sin(a),y+8*cos(a),x-8*sin(a),y-8*cos(a),gray)
        curve(lambda t:(322+46*cos(t),69-46*sin(t)),0,pi/2,teal)
        for a in (0,pi/4,pi/2):dot(322+46*cos(a),69-46*sin(a),teal,3)
        label(106,139,'Translation')
        label(322,139,'Rotation')
    elif name=='frames34b':
        for j,r in enumerate((.5,1,2)):
            x=73+142*j
            w,h=46*r,46/r
            box(x-w/2,60-h/2,w,h,pale)
            for s in (-1,1):
                line(x-w/2,60+s*h/2,x+w/2,60+s*h/2,teal,2)
                line(x+s*w/2,60-h/2,x+s*w/2,60+h/2,rust,2)
            label(x,130,('1/2 by 2','1 by 1','2 by 1/2')[j],ink,12)
    elif name=='trace34b':
        table([['Velocity on (x, y)','Trace','Area at time t'],
               ['(x, −y)','0','1'],['(y, 0)','0','1'],['(x, y)','2','exp(2t)']],[179,87,164])
    elif name=='tangent34b':
        curve(lambda t:(108+54*cos(t),69-54*sin(t)),0,2*pi,gray)
        line(108,69,162,69,teal,2)
        arrow(162,69,162,19,rust)
        dot(108,69,ink,3)
        dot(162,69,teal,3)
        curve(lambda t:(322+54*cos(t),69-54*sin(t)),0,2*pi,gray)
        for i in range(5):
            a=i*pi/8
            x,y=322+54*cos(a),69-54*sin(a)
            line(322,69,x,y,teal,1.2)
            dot(x,y,teal,2.8)
        dot(322,69,ink,3)
        label(108,144,'Initial velocity',rust)
        label(322,144,'Successive positions',teal)
    elif name=='slots34b':
        for j in range(3):
            x=70+145*j
            for i,t in enumerate('xyz'):
                box(x-57+39*i,35,36,40,teal if i==j else pale)
                label(x-39+39*i,60,'ABC'[i]+t if i==j else t,cream if i==j else ink,13)
            label(x,109,('First slot','Second slot','Third slot')[j])
        for x in (142,287):label(x,60,'+',rust,15)
    elif name=='probes34b':
        table([['Initial velocities','Slope of S','What it detects'],
               ['(U, −V)','2(a − c)','Unequal weights'],
               ['(V, U)','4b','Overlap'],
               ['(−V, U)','0','Rotation']],[150,108,172])
    elif name=='valley34b':
        # S(t) = 2 exp(2t) + exp(-2t), tangent at the origin.
        from math import log
        def point(t,s):return (227+277*t,124-52*(s-2.8))
        def graph(t):return point(t,2*exp(2*t)+exp(-2*t))
        m=-log(2)/4
        for t in (m,0):line(*graph(t),*point(t,2.65),gray,.65)
        line(22,132,395,132,gray,.65)
        curve(graph,-.7,.34,teal)
        line(*point(-.135,3-.27),*point(.34,3+.68),rust,1.3)
        dot(*graph(0),rust,3.4)
        dot(*graph(m),teal,3.4)
        label(177,151,'Best',teal)
        label(227,151,'0')
        label(381,151,'Time')
        label(194,20,'Squared length',ink,12)
        label(350,95,'Tangent',rust)
    elif name=='paths34b':
        label(215,16,'Determinant',ink,12)
        line(22,67,206,67,rust,2)
        line(224,67,408,67,teal,2)
        for x,v,k in [(91,'−1',rust),(339,'+1',teal)]:
            dot(x,67,k,4)
            label(x,51,v,k)
        for sign in (-1,1):line(209,67-sign*6,221,67+sign*6,ink,1.6)
        label(91,97,'Reflection',rust)
        label(339,97,'Identity',teal)
        label(215,97,'0')
        label(215,119,'Singular',gray)
