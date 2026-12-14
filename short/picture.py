import os, math,sys,subprocess as sp,ctypes as ct
from math import cos,sin,pi
os.environ['XDG_CACHE_HOME']=os.getcwd()+'/cache'
import cairo
from PIL import Image,ImageDraw
fc=ct.CDLL('libfontconfig.so.1')
fc.FcConfigGetCurrent.restype=ct.c_void_p
assert fc.FcConfigAppFontAddFile(ct.c_void_p(fc.FcConfigGetCurrent()), b'../reference/henukit-design/assets/fonts/IBMPlexMono-Regular.ttf')
W=1080; H=1920; FPS=50; SEC=11
P='F2F0EA'; K='161513'; O='FF4D00'; R='BB3800'; M='6B6A66'; CJK='Noto Sans CJK SC'; SG='Space Grotesk'; MO='IBM Plex Mono'
def T(t,a,b):return max(0,min(1,(t-a)/(b-a)))
def S(t,a,b):
 u=T(t,a,b)
 return 0.5-0.5*cos(pi*u)
def E(t,a,b):
 u=T(t,a,b)
 return 1-(1-u)**4
def C(t,a,b):
 u=T(t,a,b)
 return (4*u*u*u if u<.5 else 1-4*(1-u)**3)
def mix(a,b,p):return a+(b-a)*p
def color(col,a=1):
 c.set_source_rgba(*(q/255 for q in bytes.fromhex(col)),a)
def txt(s,x,y,sz,font=MO,col=K,bold=0,track=0,a=1,align='l'):
 c.select_font_face(font,0,bold);c.set_font_size(sz)
 adv=[c.text_extents(ch).x_advance for ch in s]
 if align=='r':x-=sum(adv)+track*(len(adv)-1)
 color(col,a)
 for ch,w in zip(s,adv):
  c.move_to(x,y);c.show_text(ch);x+=w+track
 return x-track
def line(x,y,X,Y,col=K,w=3,a=1,p=1):
 if p<=0 or a<=0:return
 c.move_to(x,y);c.line_to(mix(x,X,p),mix(y,Y,p));c.set_line_width(w);color(col,a);c.stroke()
def rect(x,y,w,h,col=K,a=1):
 c.rectangle(x,y,w,h);color(col,a);c.fill()
def frame(x,y,w,h,col=K,k=3,a=1):
 c.rectangle(x,y,w,h);color(col,a);c.set_line_width(k);c.stroke()
def shape(pts,fill=None,stroke=K,w=4,a=1):
 c.move_to(*pts[0])
 for p in pts[1:]:c.line_to(*p)
 c.close_path()
 if fill:
  color(fill);c.fill_preserve()
 color(stroke,a);c.set_line_width(w);c.stroke()
def clip(x,y,w,h):c.rectangle(x,y,w,h);c.clip()
def hdr(t,neg=False):
 ink=P if neg else K; muted='B4B0A8' if neg else M
 r=txt('henukit',55,195,66,SG,ink,1,-1.65)
 txt('®',r+2,164,36,SG,O,1)
 txt('KEEP IN TOUCH',1020,190,31,MO,muted,0,5,1,'r')
 line(0,246,1080,246,ink,1.5,.15)
 txt('01',60,364,38,MO,O if neg else R,0,6)
 txt('/ LIBRARY',138,364,38,MO,muted,0,6)
 txt('学生自主运营 · 非河南大学官方项目',60,1665,38,CJK,muted)
def titles(t,neg=False):
 # Shared mask. Measurements refer to visible glyph edges.
 ink=P if neg else K
 c.save();clip(0,402,1080,277)
 for start,end,s,sz in [(-.50,1.71,'往年真题',217),(1.925,3.71,'复习讲义',217),(3.925,5.95,'老师不给的，',163),(4.9,8.20,'我们都有。',205),(6.81,30,'资料库',217)]:
  if t<start-.01 or t>end+.45 or (s=='我们都有。')!=neg:continue
  for i,ch in enumerate(s):
   u=E(t,start+.043*i,start+.043*i+.60)
   v=C(t,end+.026*i,end+.026*i+.295)
   val=619 + (1-u)*264 - 276*v
   if sz<210:val-= (217-sz)*.38
   txt(ch,55+i*sz*.977,val,sz,CJK,O if (ch=='。' and neg) else ink,1,a=min(1,u*1.5))
 c.restore()
 # Orange measure ticks slide horizontally from the same baseline.
 s=t%2; shrink=1
 if t<3.99: shrink=E(s,-.03,.52)*(1-C(s,1.66,1.98))
 elif t<7.19:shrink=E(t,3.99,4.40)
 else:shrink=1-S(t,7.18,7.56)
 if t<7.56:line(60,725,60+184*shrink,725,O,5.5)
 if t>7.3 and not neg:
  u=E(t,7.35,7.99);c.save();clip(50,676,1010,90);c.translate(0,(1-u)*92)
  rect(60,684,78,78,O,u)
  line(73,723,121,723,K,4.6,u)
  line(101,702,122,724,K,4.6,u);line(101,744,122,722,K,4.6,u)
  txt('henukit.cn/library',162,746,76,SG,K,1,-1.6,u)
  c.restore()
def grid(t,neg):
 ink=P if neg else K; y0=812; h=720
 for x in range(36,1080,72):line(x,y0,x,y0+h,ink,1.5,.095)
 for y in range(y0,y0+h+1,72):line(0,y,1080,y,ink,1.5,.15 if y==y0 or y==y0+h else .095)
 if t>7.3 and not neg:
  u=E(t,7.38,8.17);txt('FIG.02',60,880+20*(1-u),32,MO,M,0,3,u);txt('书脊',221,880+20*(1-u),32,CJK,M,0,0,u);txt('/ SPINES',309,880+20*(1-u),32,MO,M,0,3,u)
  txt('+',968,1490,47,MO,R,0,0,u)
def exam(t):
 # 380 × 490, centre (540,1172). Back leaves open and fold back into spread.
 u=E(t,-.10,.57)
 p=C(t,1.68,2.03)
 scale=1.03-.03*S(t,0,1.85)
 c.save();c.translate(540+185*p,1172+55*(1-u)-10*S(t,0,1.6));c.scale(scale,scale)
 for i in (2,1,0):
  c.save()
  c.rotate((1-p)*([0.,-.085,.11][i])*(1.4-.4*u)*(1-.55*S(t,.40,1.76)))
  c.translate((-1 if i==1 else 1)*i*22*(1-p),i*5*(1-p))
  rect(-185,-236,370,472,P)
  frame(-185,-236,370,472,K,4,.72)
  c.restore()
 a=1-S(t,1.65,2.03)
 line(-135,-174,52,-174,K,14,a,E(t,-.03,.38))
 line(-135,-129,136,-129,K,3,a*.55,E(t,.02,.52))
 for i,j in enumerate((2,0,3,1)):
  y=-86+i*78;v=E(t,-.09+i*.07,.37+i*.07)*a
  line(-132,y,28+(i%2)*90,y,K,4.8,.64*a,v)
  for k in range(4):
   x=-132+k*72
   frame(x,y+24,41,22,K,2.75,.6*v)
   if k==j:
    f=E(t,.28+.25*i,.51+.25*i)*a
    if f>0:rect(x-1,y+23,43*f,24,O)
 c.restore()
def spread(t):
 # Cover opens on a hinge; the same edge becomes the centre book's spine.
 op=C(t,2.03,2.45); fold=C(t,3.70,4.30)
 shrink=C(t,4.20,4.70)
 centerX=540-21*shrink
 centerY=1162-6*S(t,2.35,3.72)+31*shrink
 w=(370-324*shrink)
 h=236-59*shrink
 c.save();c.translate(centerX,centerY)
 for side in (1,-1):
  c.save();c.scale(side,1)
  mul=(1 if side==1 else op)*(1-fold)+fold
  if side==-1:mul*=1-.975*sin(fold*pi/2)
  if side==1:mul*=1-.975*sin(fold*pi/2)
  wid=w*mul*(1-shrink)+46*shrink
  if wid<1:c.restore();continue
  bend=23*(1-shrink)*op*(1-fold)+51*sin(pi*(1-mul))*(1-shrink)
  c.save()
  c.move_to(0,-h); c.curve_to(wid*.22,-h-bend,wid*.42,-h-bend,wid,-h-bend*.52)
  c.line_to(wid,h-bend*.52);c.curve_to(wid*.42,h-bend,wid*.22,h-bend,0,h);c.close_path()
  color(P);c.fill_preserve();color(K,.75);c.set_line_width(4);c.stroke();c.restore()
  for i in [1,2]:
   v=op*(1-fold)
   c.move_to(wid,-h-bend*.52+i*12);c.line_to(wid+i*10*v,-h-bend*.52+i*12);c.line_to(wid+i*10*v,h-bend*.52+i*12)
   c.curve_to(wid*.42,h-bend+i*12,wid*.22,h-bend+i*12,0,h+i*7)
   color(K,.55*v);c.set_line_width(3);c.stroke()
  if shrink>.25:line(0,-h+3,0,h-3,P,6,S(shrink,.25,.90))
  c.save();c.scale(wid/370,1);c.translate(0,-bend*.52)
  a=E(t,2,2.4)*(1-S(t,3.65,4.04))
  if side==1:
   line(49,-174,198,-174,K,13,a,E(t,2,2.37))
   for i in range(9):
    yy=-119+i*36; L=[312,309,225,294,275,185,308,310,206][i]
    line(49,yy,L,yy,K,4.2,.66*a,E(t,2.06+.054*i,2.46+.054*i))
    if i in (1,5):
     line(49,yy+11,L-5,yy+11,O,6,a,E(t,2.77+.072*i,3.12+.072*i))
  else:
   line(322,-174,139,-174,K,13,a,E(t,2.13,2.54))
   line(319,-113,58,-113,K,4.2,.62*a,E(t,2.20,2.58))
   line(319,-78,153,-78,K,4.2,.62*a,E(t,2.25,2.65))
   line(316,164,44,164,K,3.5,.73*a,E(t,2.25,2.73))
   line(296,186,296,-33,K,3.5,.73*a,E(t,2.35,2.76))
   f=E(t,2.46,3.42)
   c.move_to(286,138)
   for i in range(1,92):
    q=i/91*f;c.line_to(286-219*q,138-157*q*q)
   color(K,.86*a);c.set_line_width(5);c.stroke()
   pp=S(t,2.65,3.22)
   x=286-219*f;y=138-157*f*f
   line(x,y,x,164,O,3,a*.8,pp)
   c.arc(x,y,10,0,2*pi);color(O,a*f);c.fill()
  c.restore();c.restore()
 c.restore()
def spines(t,neg):
 # Geometric proportions and offsets match the library illustration.
 ink=P if neg else K; s=4.02
 heights=[96,116,88,108,98]; base=1400-33*(1-E(t,4.66,5.14))
 cyc=lambda t,i: (1-cos(pi*(t-i*.22)/1.6))*2.5
 c.save();c.translate(540,base);c.scale(s,s);c.translate(-120,0)
 for i,hh in enumerate(heights):
  g=E(t,5.28+.07*abs(i-2),5.95+.09*abs(i-2))
  if i==2:g=E(t,4.47,4.95)
  if g<=0:continue
  x=104+(i-2)*32*g
  y=-cyc(t-4.52,i)*E(t,4.52,5.1)
  if i!=2:y-=6*(1-g)
  if i==2:
   y-=(1-E(t,4.66,4.91))*2
  xw=22
  alpha=1 if i==2 else E(g,.02,.67)
  rect(x,y-hh,xw,hh,K if neg else P,alpha)
  frame(x,y-hh,xw,hh,ink,1,.7*alpha)
  line(x+5,y-hh+10,x+17,y-hh+10,O,1.5,alpha,E(t,4.68,5.10) if i==2 else g)
 v=E(t,4.66,5.35)
 line(120-96*v,0,120+96*v,0,ink,1.5,.65)
 f=(t-5.12)%3.5
 if f<=2.6:
  x=32+266*f/2.6
  line(max(32,x-90),16,min(x,208),16,O,1.5)
 c.restore()
def paint(t,neg):
 rect(0,0,W,H,K if neg else P);hdr(t,neg);titles(t,neg);grid(t,neg)
 c.save();clip(0,812,W,720)
 if t<2.03:exam(t)
 if 2.03<=t<4.66:spread(t)
 if t>=4.66:spines(t,neg)
 c.restore()
def render(t):
 global c
 surf=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(surf)
 fo=c.get_font_options();fo.set_hint_style(cairo.HINT_STYLE_NONE);fo.set_hint_metrics(cairo.HINT_METRICS_OFF);fo.set_antialias(cairo.ANTIALIAS_GRAY); c.set_font_options(fo)
 # Registered orange line crossing reverses paper and ink without a flash.
 if 5.11<t<5.67 or 7.01<t<7.57:
  rev=t>7;d=t-(7.01 if rev else 5.11)
  paint(t,rev)
  x=1080*S(d,0,.52);x2=1080*S(d,.04,.56)
  c.save();clip(0,0,x2,H);paint(t,not rev);c.restore();rect(x2,0,x-x2,H,O)
 else:paint(t,5.67<=t<=7.01)
 surf.flush()
 return surf
if __name__=='__main__':
 if len(sys.argv)>1 and sys.argv[1]=='render':
  cmd=['ffmpeg','-loglevel','error','-y','-f','rawvideo','-vcodec','rawvideo','-pix_fmt','bgr0','-s','1080x1920','-r',str(FPS),'-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709:in_range=full:out_range=tv,format=yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:v','libx264','-crf','15','-threads','3','-profile:v','high','-preset','fast','-movflags','+faststart','vision.mp4']
  proc=sp.Popen(cmd,stdin=sp.PIPE)
  for i in range(FPS*SEC):
   surf=render(i/FPS);proc.stdin.write(surf.get_data())
   if i%50==0:print(i,flush=True)
  proc.stdin.close();assert proc.wait()==0
 else:
  times=[0,.55,1.55,2.02,2.25,3.37,4.02,4.31,4.67,5.03,5.4,5.94,6.82,7.5,8.25,10.25] if len(sys.argv)==1 else list(map(float,sys.argv[1:]))
  board=Image.new('RGB',(1096,math.ceil(len(times)/4)*500),'#EEE8E4');dr=ImageDraw.Draw(board)
  for i,t in enumerate(times):
   surf=render(t);im=Image.frombuffer('RGB',(W,H),surf.get_data(),'raw','BGRX',0,1);x=i%4*274;y=i//4*500;board.paste(im.resize((270,480),Image.Resampling.LANCZOS),(x,y));dr.text((x+5,y+481),f'{t:.2f}',fill='black')
  board.save('proof.jpg',quality=92)
