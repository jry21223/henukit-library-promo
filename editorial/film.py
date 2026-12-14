from PIL import Image,ImageDraw,ImageFont,ImageColor
from functools import lru_cache
import numpy as np, sys,subprocess as sp
from math import cos,sin,pi,floor,ceil
W,H=1080,1920
IV="#F2F0EA"; IN="#161513"; GR="#6B6A66"; HA="#D3D1CB"; OR="#FF4D00"; DO="#BB3800"; DIM="#686661"; SOFT="#E2E0DA"
FP="../reference/henukit-design/assets/fonts/"
@lru_cache(None)
def font(f,z):
    if f in ("c","C"): return ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSansCJK-"+("Bold" if f=="C" else "Regular")+".ttc",z,index=2)
    a=ImageFont.truetype(FP+dict(m="IBMPlexMono-Regular",M="IBMPlexMono-Medium",b="SpaceGrotesk")[f]+'.ttf',z)
    if f=='b':a.set_variation_by_axes([700])
    return a
@lru_cache(None)
def mask(s,z,f,tracking):
    font1=font(f,z)
    a=Image.new('L',(int((z+tracking)*(2+len(s))),int(2*z)))
    d=ImageDraw.Draw(a); x=round(z*.25)
    for ch in s:
        d.text((round(x),int(z*1.35)),ch,font=font1,fill=255,anchor='ls')
        x+=font1.getlength(ch)+tracking
    return a.crop(a.getbbox())
def text(im,s,x,y,z,f='C',c=IN,tr=0,alpha=1,align='l',limit=None):
    if alpha<=0: return
    a=mask(s,z,f,tr)
    if align=='r': x-=a.width
    elif align=='m':x-=a.width/2
    if limit:
        top,bot=limit
        if y>=bot or y+a.height<top:return
        a=a.crop((0,max(0,round(top-y)),a.width,min(a.height,round(bot-y))))
        y=max(y,top)
    if alpha<1:a=a.point(lambda p:p*alpha)
    im.paste(c,(round(x),round(y),round(x)+a.width,round(y)+a.height),a)
    return x+a.width
def clamp(x):return min(1,max(0,x))
def pct(t,s,d): return clamp((t-s)/d)
def e(t,s,d): return 1-(1-pct(t,s,d))**4
def io(t,s,d):
    x=pct(t,s,d);return (1-cos(pi*x))/2
def lerp(a,b,u):return a+(b-a)*u
def line(d,x,y,x2,y2,c,w=2):d.line((x,y,x2,y2),fill=c,width=w)
def rise(im,s,x,y,z,t,start,c=IN,d=.64,lag=.062,departure=None,extra=False):
    for i,ch in enumerate(s):
        a=e(t,start+i*lag,d);b=io(t,departure+i*lag*.6,.34) if departure!=None else 0
        if a==0 or b==1:continue
        yy=y+z*1.08*(1-a-b)
        if ch in '，。': yy+=z*.67
        m=mask(ch,z,'C',0)
        move=0 if i==0 else (z-m.width)*.5
        if ch in '，。':move=.07*z
        text(im,ch,x+i*z+move,yy,z,'C',OR if extra and ch=='。' else c,alpha=clamp(a*3)*clamp((1-b)*3),limit=(y-2,y+z+2))
def base(t):
    im=Image.new('RGB',(W,H),IV);d=ImageDraw.Draw(im)
    end=text(im,'henukit',60,145,66,'b',IN,-1.65)
    text(im,'®',end+5,139,30,'b',OR)
    text(im,'KEEP IN TOUCH',1020,159,31,'m',GR,8,align='r')
    line(d,0,251,W,251,HA)
    text(im,'01',60,333,37,'M',DO,4);text(im,'/ LIBRARY',143,333,37,'m',GR,6)
    line(d,0,732,W,732,HA)
    for x in range(0,W+1,72):line(d,x,734,x,1439,SOFT)
    for y in range(796,1440,72):line(d,0,y,W,y,SOFT)
    line(d,0,1440,W,1440,HA)
    if t<6:
        # One column per resource, same optical left edge
        rise(im,'往年真题',60,422+round(31*(1-e(t,0,.65))),202,t,-1,departure=2.55)
        rise(im,'复习讲义',60,422,202,t,2.86)
        s=e(t,.24,.54)*(1-io(t,2.4,.4))+e(t,3.13,.54)
        line(d,60,674,60+174*s,674,OR,5)
    else:
        rise(im,'资料库',60,406,226,t,9.08)
        line(d,60,674,60+174*e(t,9.43,.54),674,OR,5)
    dx=60;dy=1518
    d.rectangle((dx,dy,dx+68,dy+68),fill=OR)
    line(d,dx+13,dy+34,dx+55,dy+34,IN,4)
    d.line((dx+36,dy+15,dx+55,dy+34,dx+36,dy+53),fill=IN,width=4,joint='curve')
    text(im,'henukit.cn/library',dx+93,dy+1,66,'b',IN,-1.5)
    text(im,'学生自主运营 · 非河南大学官方项目',60,1634,35,'c','#595852')
    return im
# Engineering plate uses a parametrically drawn sheet, including a moving page turn.
def papers(im,t):
    ss=2
    w,h=1080,706
    area=(0,734,W,1440)
    lay=im.crop(area).resize((w*ss,h*ss),Image.Resampling.NEAREST)
    d=ImageDraw.Draw(lay)
    # paper scroll settles aligned with the axis
    a=e(t,-.06,.91)
    k=.74+.26*a+.022*sin(t*.95)
    theta=.20+.045*cos(t*.86)+.2*(1-a)
    v1=cos(theta);v2=sin(theta)
    def basis(x,y,height):
        return (ss*(540+k*(1.07*v1*(x-200)-1.37*v2*(y-272))),ss*(351+k*(.78*v2*(x-200)+.82*v1*(y-272))-height))
    def render(i,which,el=0,flip=0):
        height=(2-i)*(22+1.25*sin(2*t))+(1-e(t,-.18+(3-i)*.062,.86))*-30+el
        def pp(x,y):
            z=0
            if flip>0:
                # airy bowed page pivoting around the long left edge
                ang=pi*flip
                z=.46*x*sin(ang)*(1+0.28*(1-x/400))
                x=x*cos(ang)+.145*z
            u,v=basis(x,y,height+z)
            return (u-ss*444*io(flip,.5,.49),v)
        def stroke(pts,col=DIM,width=3,closed=False,fill=None):
            xy=[pp(*p) for p in pts]
            if fill:d.polygon(xy,fill=fill)
            if closed:xy=xy+[xy[0]]
            if width>0:d.line(xy,fill=col,width=max(1,round(width*ss)),joint='curve')
        def ln(x,y,u,v,col=DIM,width=3):stroke([(x,y),(u,v)],col,width)
        def box(x,y,w,h,col=DIM,wd=3,fill=None):stroke([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],col,wd,True,fill)
        def circ(x,y,r,filled):stroke([(x+r*cos(k*pi/20),y+r*sin(k*pi/20)) for k in range(40)],OR if filled else DIM,2.8,True,OR if filled else None)
        if not which:
            box(0,0,400,544,DIM,3,IV);return
        crease=74
        stroke([(0,0),(400-crease,0),(400,crease),(400,544),(0,544)],DIM,3.7,True,IV)
        stroke([(400-crease,0),(400-crease,crease),(400,crease)],DIM,3.5,False)
        if flip>.48:return
        ln(40,51,128,51,OR,9)
        ln(40,92,246,92,DIM,5.5)
        ln(40,117,204,117,DIM,3)
        ln(40,155,360,155,'#A6A49F',2.5)
        if which=='EX':
            for j,(width,chosen) in enumerate([(280,1),(312,3),(226,2)]):
                yy=201+j*113
                ln(40,yy,40+width,yy,DIM,3.2)
                for n in range(4):
                    xx=56+57*n
                    circ(xx,yy+47,10.6,False)
                prog=e(t,.5+j*.5,.35)
                if prog>0:circ(56+57*chosen,yy+47,10.6*prog,True)
        else:
            ln(40,342,40,194,DIM,3)
            ln(40,342,360,342,DIM,3)
            count=round(190*e(t,3.06,.92))
            if count>0:stroke([(40+318*u/190,274-50*sin(2*pi*u/190*1.5-1.25)) for u in range(count+1)],OR,5)
            for j,width in enumerate([320,246,277,140]):ln(40,394+j*32,40+width,394+j*32,DIM,3)
    for i in [3,2,1]:render(i,None)
    turn=io(t,2.45,.84)
    if turn>0:render(0,'HO')
    if turn<1:render(0,'EX',0,turn)
    # Animate the following sheet off the pile into the title interlude
    f=io(t,5.38,.52)
    if t>5.11:
        dest=[(-6,-6),(w*ss+6,-6),(w*ss+6,h*ss+6),(-6,h*ss+6)]
        p=io(t,5.11,.31)
        x1=lerp(40,0,p);x2=lerp(128,400,p);y1=lerp(45,0,p);y2=lerp(57,544,p)
        src=[basis(x,y,2*(22+1.25*sin(2*t))) for x,y in [(x1,y1),(x2,y1),(x2,y2),(x1,y2)]]
        corners=[(lerp(x,u,f),lerp(y,v,f)) for (x,y),(u,v) in zip(src,dest)]
        d.polygon(corners,fill=IN)
    im.paste(lay.resize((w,h),Image.Resampling.LANCZOS),area)
    if f:
        d=ImageDraw.Draw(im)
        q=io(t,5.64,.37)
        if q:d.rectangle((0,734*(1-q),1080,1440+482*q),fill=IN)
def black(im,t):
    d=ImageDraw.Draw(im)
    rise(im,'老师不给的，',60,724,147,t,5.88,IV,.66,.06,8.29)
    rise(im,'我们都有。',60,938,200,t,6.96,IV,.64,.075,8.4,True)
    a=io(t,6.21,.8);b=io(t,7.96,.61)
    if a>b:line(d,60+b*942,635,60+a*942,635,OR,5)
def spines(im,t):
    d=ImageDraw.Draw(im)
    unit=4
    x0=60;y0=765
    def p(x,y):return (x0+unit*x,y0+unit*y)
    def st(x,y,xx,yy,c=DIM,width=4):d.line([p(x,y),p(xx,yy)],fill=c,width=width)
    aa=e(t,9.09,.7)
    st(24,132,24+aa*192,132,DIM,6)
    for i,ht in enumerate([96,116,88,108,98]):
        x=40+32*i
        a=e(t,9.17+i*.156,.82)
        b=5*(1-cos((t-9.3-i*.22)*pi/1.6))*.5
        bottom=132-a*b
        top=bottom-a*ht
        if a>.02:
            d.rectangle([p(x,top),p(x+22,bottom)],outline=DIM,width=4)
            st(x+5,top+10,x+5+12*e(t,9.42+i*.156,.45),top+10,OR,5)
    scan=clamp((t-9.45)/2.6)
    # book trace extends, passes across the page and lights the final URL
    if .0<scan<1:st(32+176*max(0,scan*2-1),148,32+176*min(1,scan*2),148,OR,6)
def frame(t):
    if t<6.01:
        im=base(t);papers(im,t)
        if t>=5.88:black(im,t)
        return im
    if t<=8.56:
        im=Image.new('RGB',(W,H),IN);black(im,t);return im
    im=base(t);spines(im,t)
    if t<9.26:
        k=io(t,8.56,.7)
        dark=Image.new('RGB',(W,H),IN);black(dark,t)
        y=round(H*(1-k))
        im.paste(dark.crop((0,0,W,y)),(0,0))
        if y>4:ImageDraw.Draw(im).rectangle((0,y-6,W,y),fill=OR)
    return im
if __name__=='__main__':
    times=[float(x) for x in sys.argv[1:]] or [0,.37,2.2,2.79,3.25,4.88,5.45,5.8,6.67,7.5,8.56,8.94,9.4,10.22,11.52,13.5]
    sheet=Image.new('RGB',(4*286,ceil(len(times)/4)*502),'#b2ada0')
    for i,t in enumerate(times):
        im=frame(t)
        sheet.paste(im.resize((279,496),Image.Resampling.LANCZOS),(i%4*286,i//4*502))
    sheet.save('sheet.png')
