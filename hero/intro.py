import cffi, math, subprocess, sys, os
from math import sin,cos,pi,exp
from PIL import Image
from functools import lru_cache
ffi=cffi.FFI()
ffi.cdef("""
int FT_Init_FreeType(void **);
int FT_New_Face(void *,const char*,long,void **);
void *cairo_image_surface_create_for_data(unsigned char *,int,int,int,int);
void *cairo_create(void *);
void cairo_destroy(void *);
void cairo_surface_flush(void *);
void cairo_surface_destroy(void *);
void cairo_set_source_rgb(void *,double,double,double);
void cairo_set_source_rgba(void *,double,double,double,double);
void cairo_paint(void *);
void cairo_rectangle(void *,double,double,double,double);
void cairo_move_to(void *,double,double);
void cairo_line_to(void *,double,double);
void cairo_translate(void *,double,double);
void cairo_scale(void *,double,double);
void cairo_rotate(void *,double);
void cairo_transform(void *,double *);
void cairo_arc(void *,double,double,double,double,double);
void cairo_set_line_width(void *,double);
void cairo_stroke(void *);
void cairo_fill(void *);
void cairo_clip(void *);
void cairo_save(void *);
void cairo_restore(void *);
void *cairo_ft_font_face_create_for_ft_face(void *, int);
void cairo_set_font_face(void *,void *);
void cairo_set_font_size(void *,double);
void cairo_text_extents(void *,const char *,double *);
void cairo_show_text(void *,const char *);
void cairo_text_path(void *,const char *);
void *cairo_font_options_create(void);
void cairo_font_options_set_hint_style(void *, int);
void cairo_font_options_set_hint_metrics(void *, int);
void cairo_set_font_options(void *,void *);
void cairo_set_antialias(void *,int);
""")
c=ffi.dlopen("libcairo.so.2");ft=ffi.dlopen("libfreetype.so.6")
lib=ffi.new("void **"); assert ft.FT_Init_FreeType(lib)==0
def face(name,idx=0):
 p=ffi.new("void **");assert ft.FT_New_Face(lib[0],name.encode(),idx,p)==0
 return c.cairo_ft_font_face_create_for_ft_face(p[0],2)
root='../reference/henukit-design/assets/fonts/'
B=face('Space-Bold.ttf');M=face(root+'IBMPlexMono-Regular.ttf');D=face(root+'IBMPlexMono-Medium.ttf')
Z=face('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc',2)
R=face('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',2)
W,H=1080,1920
buf=ffi.new("unsigned char[]",W*H*4)
surface=c.cairo_image_surface_create_for_data(buf,1,W,H,W*4)
ctx=c.cairo_create(surface)
opts=c.cairo_font_options_create()
c.cairo_font_options_set_hint_style(opts,1)
c.cairo_font_options_set_hint_metrics(opts,1)
c.cairo_set_font_options(ctx,opts)
c.cairo_set_antialias(ctx,6)
P='F2F0EA';K='161513';O='FF4D00';A='BB3800';G='6B6A66'
def save(): c.cairo_save(ctx)
def restore(): c.cairo_restore(ctx)
def pos(x,y): c.cairo_translate(ctx,x,y)
def scale(s,t=None): c.cairo_scale(ctx,s,s if t==None else t)
@lru_cache(None)
def col(h): return tuple(int(h[i:i+2],16)/255 for i in [0,2,4])
def src(h,a=1): c.cairo_set_source_rgba(ctx,*col(h),a)
def stroke(w): c.cairo_set_line_width(ctx,w);c.cairo_stroke(ctx)
def rect(x,y,w,h,z=K,a=1,l=0):
 if a<=0 or min(w,h)<.01:return
 src(z,a); c.cairo_rectangle(ctx,x,y,w,h)
 if l:stroke(l)
 else:c.cairo_fill(ctx)
def clip(x,y,w,h):c.cairo_rectangle(ctx,x,y,w,h);c.cairo_clip(ctx)
def line(x,y,u,v,z=K,a=1,l=2):
 if a<=0:return
 src(z,a);c.cairo_move_to(ctx,x,y);c.cairo_line_to(ctx,u,v);stroke(l)
def circ(x,y,r,z=K,a=1,l=0):
 src(z,a);c.cairo_move_to(ctx,x+r,y);c.cairo_arc(ctx,x,y,r,0,pi*2)
 if l:stroke(l)
 else:c.cairo_fill(ctx)
def draw(s,x,y,face,size,z=K,a=1,tracking=0,l=0):
 if a<=0:return x
 src(z,a);c.cairo_set_font_face(ctx,face);c.cairo_set_font_size(ctx,size)
 for ch in (s if tracking else [s]):
  ch=ch.encode()
  ext=ffi.new('double[6]');c.cairo_text_extents(ctx,ch,ext)
  c.cairo_move_to(ctx,x,y)
  if l:c.cairo_text_path(ctx,ch);stroke(l)
  else:c.cairo_show_text(ctx,ch)
  x+=ext[4]+tracking
 return x
def cap(x):return min(1,max(0,x))
def step(t,start,end):return cap((t-start)/(end-start))
def ease(p):return p*p*p*(p*(p*6-15)+10)
def s(t,start,end):return ease(step(t,start,end))
def out(t,start,end):return 1-(1-step(t,start,end))**4
def mix(a,b,q):return a+(b-a)*q
def title(text,x,y,size,t,at,a=1,z=K,shift=0):
 save();clip(x-16,y-size,size*len(text)+42,size*1.14)
 for i,ch in enumerate(text):
  q=out(t,at+i*.052,at+i*.052+.64)
  draw(ch,x+i*size*.985,y+(1-q)*size*1.08+shift,Z,size,z,a*min(1,q*2))
 restore()
def masthead(t,light=0):
 z=P if light else K
 x=draw('henukit',65,206,B,68,z,1,-2.1)
 draw('®',x+4,175,B,37,O)
 draw('KEEP IN TOUCH',646,199,M,32,P if light else G,1,8)
 line(0,258,1080,258,z,.14,2)
def tag(t,a=1,sh=0,light=False):
 draw('01',68,372+sh,D,40,O if light else A,a,5)
 draw('/ LIBRARY',150,372+sh,M,40,P if light else G,a,6)
def grid(t,top,bottom,a=1,z=K):
 save();clip(0,top,W,bottom-top)
 for i in range(-14,15):line(540+i*72,top,540+i*72,bottom,z,.075*a,1.5)
 for i in range(-14,15):line(0,960+i*72,1080,960+i*72,z,.075*a,1.5)
 restore();line(0,top,1080,top,z,.14*a,2);line(0,bottom,1080,bottom,z,.14*a,2)
def figure(y,bottom,a,light=False):
 z=P if light else G
 draw('FIG.02',69,y+62,M,31,z,a,3)
 draw('书脊',225,y+62,R,32,z,a)
 draw('/ SPINES',305,y+62,M,31,z,a,4)
 draw('+',958,bottom-35,D,43,O if light else A,a)
def books(t,y,sc,a=1,focus=0,op=0,sel=1,light=False,base=0):
 # Reference: 240x160 vector, lifted in sequence like the source animation.
 save();pos(540,y);scale(sc);pos(-120,-80)
 z=P if light else K
 start=out(t,base-.25,base+.4)
 line(24,132,24+192*start,132,z,.66*a*(1-focus),1.5)
 for i,(x,h) in enumerate(zip([40,72,104,136,168],[96,116,88,108,98])):
  q=out(t,base+i*.093,base+i*.093+.80)
  ride=5*(1-cos(pi*cap((t-base-.35-i*.22)/1.6)))/2
  ride*=1-s(t,base+1.10,base+1.86)
  yy=132-h*q-ride
  if i==sel and op>0:continue
  if q<=0:continue
  if i!=sel:x+=(-1 if i<sel else 1)*focus*224
  rect(x,yy,22,h*q,z,a*.66*q,1.1)
  marker=out(t,base+i*.093+.16,base+i*.093+.74)
  if h*q>12:line(x+5,yy+10,x+5+12*marker,yy+10,O,q*a,1.55)
 scan=step(t,base+.22,base+2.46)
 l=32+176*ease(cap(1.51*scan-.51));r=32+176*ease(cap(1.51*scan))
 line(l,148,r,148,O,a*(1-focus),1.5)
 restore()
def card(kind,t,w,h):
 # A category jacket, original ink drawings referencing exam bubbles / annotation.
 ex=kind=='EX'; color='F2F5F8' if ex else 'FAF6EE';spine='2C4A6E' if ex else '8B5E34'; ink='233D5C' if ex else '6B4423'
 rect(0,0,w,h,color);rect(0,0,22,h,spine,.18)
 rect(0,0,w,h,K,.75,3)
 draw(kind,80,185,B,170,ink,1,-7)
 draw('+',w-121,143,M,85,ink)
 line(84,242,w-72,242,spine,.28,2)
 if ex:
  # Four lines of exam answer fields, one mobile dry mark.
  for i in range(3):
   q=out(t,2.28+i*.15,3.12+i*.15)
   line(86,318+i*70,86+202*q,318+i*70,ink,.74,4)
   for j in range(4):
    x=371+90*j;y=318+70*i
    f=out(t,2.43+i*.11+j*.035,2.95+i*.11+j*.035)
    if f>0:circ(x,y,17*f,ink,.78,3)
    if [1,3,0][i]==j:
     f=out(t,3.08+i*.17,3.38+i*.17)
     if f>0:circ(x,y,11*f,O)
 else:
  for i,width in enumerate([585,476,525]):
   y=311+i*70; q=out(t,4.88+.10*i,5.54+.1*i)
   for j in range(2):line(85,y+j*15,85+q*(width-40*j),y+j*15,ink,.85 if not j else .39,4)
   if i!=1:
    l=85+[35,0,218][i];line(l,y+26,l+out(t,5.34+i*.2,5.92+i*.2)*(177-i*24),y+26,O,1,7)
 line(84,540,w-72,540,spine,.28,2)
 draw('往年' if ex else '复习',70,785,Z,218,K,1,-6)
 draw('真题' if ex else '讲义',70,1024,Z,218,K,1,-6)
 line(599,1004,599+109*out(t,3.4 if ex else 5.84,3.93 if ex else 6.41),1004,O,1,8)
def flap(t,kind,left,top,wide,high,shear,flip=0):
 if wide<1:return
 save();pos(left,top)
 c.cairo_transform(ctx,ffi.new('double[6]',[wide/780,shear/780,0,high/1120,0,0]))
 card(kind,t,780,1120)
 restore()
def hinge(t,op,sel,y,sc):
 # From a single 22-unit SVG spine into a 780x1120 archive cover.
 startx=540+([83,147][sel==3]-120)*sc
 starth=(116 if sel==1 else 108)*sc
 starty=y+52*sc-starth/2
 ang=op*pi/2; oo=sin(ang);squish=sin(op*pi)
 x=mix(startx,520,op);cy=mix(starty,954,op)-103*squish
 # Turn through a simple orthographic hinge. Editorial orthogonal axes remain true.
 h=mix(starth,1120,op)+26*squish
 bind=22*sc*cos(ang);wide=(780)*oo
 off=66*squish;left=x-(bind+wide)/2;top=cy-h/2
 if bind>0.05:
  save();pos(left,top);c.cairo_transform(ctx,ffi.new('double[6]',[1,0.28*oo,0,1,0,0]))
  rect(0,0,bind,h,P);rect(0,0,bind,h,K,.64,4)
  line(bind*.227,h*.087,bind*.773,h*.087,O,1,6)
  restore()
 left+=bind;top+=.28*oo*bind
 if t<4.49 or t>5.46:
  flap(t,'HO' if sel==3 else 'EX',left,top,wide,h,off)
 else:
  # Pin to four paper edges. Front slides left to reveal the handout underneath.
  q=s(t,4.49,5.35)
  flap(t,'HO',left,top,wide,h,0)
  for i in range(4):
   f=s(t,4.49+(3-i)*.065,5.20+(3-i)*.065)
   x=left-970*f
   if i==3:
    flap(t,'EX',x,top-140*sin(f*pi),wide,h,0)
   else:
    rect(x,top,wide,h,P);rect(x,top,wide,h,K,.65,2.6)
    rect(x+wide-16,top,16,h,K,.06)
def render(t):
 rect(0,0,W,H,P)
 if t<8.35:
  op=s(t,1.95,2.88)-s(t,7.06,7.89)
  q=s(t,1.76,2.52)-s(t,7.45,8.26)
  focus=s(t,1.92,2.73)-s(t,7.25,7.99)
  grid(t,936-678*q,1614+310*q)
  figure(936,1614,1-q)
  sel=1 if t<5 else 3
  base=-.04 if t<7.0 else 4.93
  books(t,1294,4.1,1,focus,op,sel,base=base)
  if op>0:
   save();pos(520,954);scale(1+.049*(s(t,2.6,4.87)-s(t,5.02,7.19)));pos(-520,-954)
   hinge(t,op,sel,1294,4.1)
   restore()
  heading=1-s(t,1.76,2.12)
  tag(t,heading,-q*20)
  title('期末复习',58,605,203,t,-.59,heading,shift=-q*24)
  title('先找真题',58,825,203,t,.33,heading,shift=-q*24)
  line(68,890,68+177*out(t,.55,1.26),890,O,heading,5)
  masthead(t)
 if 7.94<t<12.65:
  # Wipe the poster on the recognition beat; preserve the original masthead.
  a=s(t,7.94,8.35);b=s(t,11.91,12.62)
  if t>=8.35:rect(0,0,W,H,P)
  save();clip(0,0,W,H*(a-b))
  rect(0,0,W,H,K)
  masthead(t,1)
  tag(t,1,0,1)
  title('老师不给的',62,833,166,t,8.22,1,P)
  # Reverse-type visual pause.
  draw('，',865,833,Z,147,P,out(t,8.68,9))
  title('我们都有',60,1122,207,t,9.49,1,P)
  q=out(t,10,10.42)
  if q>0:circ(934,1101,22*q,O,1,10*q)
  line(71,1260,71+(W-142)*out(t,8.42,9.72),1260,P,.18,2)
  line(71,1260,71+172*out(t,9.53,10.49),1260,O,1,6)
  restore()
 if t>=11.91:
  b=s(t,11.91,12.62)
  save();clip(0,H*(1-b),W,H*b)
  rect(0,0,W,H,P);masthead(t);tag(t)
  title('资料库',54,691,278,t,12.31)
  line(69,768,69+174*out(t,12.47,13.12),768,O,1,5)
  grid(t,819,1413)
  figure(819,1413,1)
  books(t,1131,3.52,1,0,0,1,base=12.17)
  q=out(t,12.56,13.22)
  save();pos(68,1475+(1-q)*52)
  rect(0,0,88*q,88,O)
  if q>.6:
   line(16,44,72,44,K,1,5);line(48,20,72,44,K,1,5);line(48,68,72,44,K,1,5)
  draw('henukit.cn/library',113,69,B,77,K,q,-2.1)
  restore()
  draw('学生自主运营 · 非河南大学官方项目',68,1647,R,39,G,out(t,12.66,13.24))
  restore()
 c.cairo_surface_flush(surface)
 return ffi.buffer(buf)
def image(t):return Image.frombytes('RGB',(W,H),bytes(render(t)),'raw','BGRX')
if __name__=='__main__':
 if 'export' in sys.argv:
  p=subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','bgr0','-s','1080x1920','-r','30','-i','-','-filter_threads','2','-vf','scale=out_color_matrix=bt709,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vcodec','libx264','-threads','3','-crf','15','-preset','fast','-movflags','+faststart','picture.mp4'],stdin=subprocess.PIPE)
  for f in range(480):p.stdin.write(render(f/30))
  p.stdin.close();assert p.wait()==0
 else:
  times=[float(q) for q in sys.argv[1:]] or [0,1.48,2.14,2.48,3.86,4.86,6.5,7.7,8.09,9.2,10.5,12.18,12.75,13.65,15.95]
  n=5
  sheet=Image.new('RGB',(n*288,512*((len(times)+n-1)//n)),(70,70,70))
  for i,t in enumerate(times):
   im=image(t).resize((284,505),Image.Resampling.LANCZOS)
   sheet.paste(im,(i%n*288,i//n*512))
  sheet.save('preview.png')
