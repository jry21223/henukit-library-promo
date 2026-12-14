"""Build self-contained HENU Kit artwork from local assets. Standard library only."""
from pathlib import Path
from base64 import b64encode
from html import escape
import argparse
import re
import unicodedata
from urllib.parse import urlsplit

A = Path(__file__).resolve().parents[1] / 'assets'
FORMATS = {'poster':(1080,1440,''), 'story':(1080,1920,'tall'),
           'square':(1080,1080,'square'), 'slide':(1920,1080,'wide'),
           'banner':(2350,1000,'wide banner'), 'a3':(297,420,'')}
MODULES = {
 'library':('01','LIBRARY','FIG.02','书脊','SPINES','library'),
 'practice':('02','PRACTICE','FIG.01','知识结构','KNOWLEDGE MESH','practice'),
 'food':('03','FOOD RANKING','FIG.03','定位','LOCATION','food'),
 'campus':('04','CAMPUS MARKET','FIG.04','交接','HANDOVER','campus'),
 'career':('05','WORK RADAR','FIG.05','雷达','RADAR','career'),
 'brand':('','HENU — STUDENT PLATFORM','FIG.00','轨道','ORBIT','')}
def read(name):
    return (A / name).read_text(encoding='utf-8')

def css():
    data = read('kit.css')
    for file in (A/'fonts').glob('*.ttf'):
        data = data.replace('fonts/'+file.name, 'data:font/ttf;base64,'+b64encode(file.read_bytes()).decode())
    for notice in sorted((A/'fonts').glob('*OFL.txt')):
        data += '\n/* '+notice.read_text(encoding='utf-8').replace('*/','* /')+' */\n'
    return data

def units(t):
    return sum(1 if unicodedata.east_asian_width(c) in 'WFA' else .65 for c in t)

INK,PAPER,ACC,TEXT,MUTED='#161513','#F2F0EA','#FF4D00','#BB3800','#6B6A66'
CN='PingFang SC, Microsoft YaHei, Noto Sans CJK SC, sans-serif'
DISPLAY='Space Grotesk, '+CN
MONO='IBM Plex Mono, '+CN

def sheet(module,fmt,title,copy,url=None):
    number,en,fig,name,scene,route = MODULES[module]
    url = url or ('https://henukit.cn/'+route)
    link = urlsplit(url)
    if link.scheme not in ('http','https') or not link.hostname:
        raise ValueError('使用完整的 http(s) 网址')
    address = (link.netloc + link.path).rstrip('/')
    if units(address)>18 or link.query or link.fragment:
        raise ValueError('请使用无参数短入口，或另排页脚完整显示目标网址')
    lines = [part.strip() for part in title.split('|')]
    if len(lines)>2 or not all(lines) or max(map(units,lines))>9:
        raise ValueError('标题最多两行，用 | 换行，每行不超过 9 个汉字宽')
    note=[part.strip() for part in copy.split('|')]
    if len(note)>2 or max(map(units,note))>23:
        raise ValueError('说明最多两行，每行 23 个汉字宽，以 | 分隔')
    width,height,cls=FORMATS[fmt]
    wide='wide' in cls
    w=1920 if wide else 1080
    h=round(w*height/width,3)
    dim='mm' if fmt=='a3' else ''
    a=[f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{width}{dim}" height="{height}{dim}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title.replace("|",""))}">']
    def rect(x,y,b,d,c):
        a.append(f'<rect x="{x}" y="{y}" width="{b}" height="{d}" fill="{c}"/>')
    def line(x,y,X,Y,color=INK,alpha=.14,sw=1.5):
        a.append(f'<path d="M{x} {y}L{X} {Y}" stroke="{color}" stroke-width="{sw}" stroke-opacity="{alpha}"/>')
    def label(x,y,t,size,color=INK,family=CN,weight=400,ls=0,anchor='start'):
        a.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" font-size="{size}" font-weight="{weight}" letter-spacing="{ls}" fill="{color}">{escape(t)}</text>')
    pad=72 if wide else 60
    head=108 if fmt!='square' else 90
    foot=h-(136 if wide else 156 if fmt=='square' else 166)
    if fmt=='banner': head,foot=88,h-110
    if fmt=='story': head,foot=160,h-215
    rect(0,0,w,h,PAPER)
    a.append('<g id="masthead">')
    label(pad,head/2+15,'henukit',48,INK,DISPLAY,700,-1.2)
    label(pad+168,head/2-6,'®',25,ACC,DISPLAY,700)
    label(w-pad,head/2+10,'KEEP IN TOUCH',24 if wide else 32,MUTED,MONO,400,5,'end')
    line(0,head,w,head)
    a.append('</g><g id="headline">')
    compact=fmt in ('square','banner')
    limit=815 if wide else 944
    fs=min(108 if compact else 148 if wide else 174,limit/max(map(units,lines)))
    fs=round(fs,1)
    sub=31 if wide else 34 if compact else 38
    if fmt=='story': sub=40
    top=52 if compact else 76 if fmt!='story' else 134
    block=26+fs*1.1*len(lines)+sub*1.45*len(note)+(64 if compact else 93)
    if wide: top=(foot-head-block)/2
    y=head+top+22
    if number: label(pad,y,number,25 if wide else 34,TEXT,MONO,500,6)
    label(pad+(74 if number else 0),y,('/ ' if number else '')+en,25 if wide else 34,MUTED,MONO,400,6)
    y+=19 if compact else 32
    for row in lines:
        y+=1.1*fs
        label(pad,y-fs*.15,row,fs,INK,DISPLAY,700,-.025*fs)
    y+=20 if compact else 30
    line(pad,y,pad+154,y,ACC,1,2.5)
    y+=8 if compact else 16
    for row in note:
        y+=sub*1.45
        label(pad,y,row,sub,'#474541')
    a.append('</g><g id="diagram">')
    x0,y0=(1010,head) if wide else (0,y+(44 if compact else 110 if fmt=='story' else 70))
    bw,bh=w-x0,foot-y0
    if bh<305: raise ValueError('图版空间不足，请把说明缩为一行')
    grid=91 if wide else 90
    for n in range(1,int(bw/grid)+1):
        if n*grid<bw: line(x0+n*grid,y0,x0+n*grid,foot,alpha=.105,sw=1.2)
    for n in range(1,int(bh/grid)+1):
        line(x0,y0+n*grid,w,y0+n*grid,alpha=.105,sw=1.2)
    if wide: line(x0,y0,x0,foot)
    else: line(0,y0,w,y0)
    dx=x0+(36 if wide else pad)
    cap=24 if wide else 34
    label(dx,y0+56,fig,cap,MUTED,MONO,400,4)
    label(dx+5*cap,y0+56,name,cap,MUTED)
    label(dx+5*cap+16+cap*len(name),y0+56,'/ '+scene,cap,MUTED,MONO,400,4)
    label(w-42,foot-30,'+',33,TEXT,MONO)
    scale=min(bw*.83/240,(bh-100)/160)
    svg=read(module+'.svg').strip()
    a.append(f'<g transform="translate({x0+bw/2-120*scale} {y0+bh/2-80*scale+14}) scale({scale})" fill="none" stroke="#161513" stroke-opacity=".64">'+svg.split('>',1)[1].rsplit('</svg>',1)[0]+'</g>')
    a.append('</g><g id="destination">')
    line(0,foot,w,foot)
    mid=(foot+h)/2-(0 if wide else 26)
    a.append(f'<a xlink:href="{escape(url)}">')
    rect(pad,mid-30,60,60,ACC)
    line(pad+13,mid,pad+46,mid,INK,1,3)
    a.append(f'<path d="M{pad+32} {mid-14}l14 14-14 14" fill="none" stroke="{INK}" stroke-width="3"/>')
    label(pad+79,mid+15,address,min(40 if wide else 48,800/units(address)),INK,DISPLAY,700,-.8)
    a.append('</a>')
    label(w-pad if wide else pad,mid+(10 if wide else 74),'学生自主运营 · 非河南大学官方项目',29 if wide else 34,MUTED,CN,400,0,'end' if wide else 'start')
    return '\n'.join(a+['</g></svg>'])

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--module', choices=MODULES,default='library')
    p.add_argument('--format',choices=FORMATS,default='poster')
    p.add_argument('--title',required=True,help='用 | 手动分行')
    p.add_argument('--copy',required=True)
    p.add_argument('--url')
    p.add_argument('-o','--out',type=Path,required=True)
    args=p.parse_args()
    try:
        body=sheet(args.module,args.format,args.title,args.copy,args.url)
    except ValueError as e:
        p.error(str(e))
    w,h,_=FORMATS[args.format]
    unit='mm' if args.format=='a3' else 'px'
    if args.out.suffix.lower()=='.html':
        body=f"""<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(args.title.replace('|',''))} · HENU Kit</title><style>{css()}
@page{{size:{w}{unit} {h}{unit};margin:0}}
body.hk>svg{{display:block;width:100%;height:auto}}
@media screen{{body.hk{{max-width:min(100vw,calc(100svh * {w} / {h}));margin-inline:auto}}}}
@media print{{body.hk{{width:{w}{unit};margin:0}}}}
</style><body class="hk">{body}</body></html>"""
    elif args.out.suffix.lower()!='.svg':
        p.error('输出后缀应为 .svg 或 .html')
    args.out.write_text(body,encoding='utf-8')
    print(args.out)
if __name__=='__main__':
    main()
