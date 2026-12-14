"""Build the interactive reference and six artboards without external assets."""
from pathlib import Path
import argparse
import sys
sys.dont_write_bytecode = True
from compose import css,read,sheet,MODULES,FORMATS

def controls(items):
    return ''.join(f'<button class="chip" aria-pressed="{str(i==0).lower()}">{name}</button>' for i,name in enumerate(items))

def build():
    examples=[
        ('往年真题','数据结构','期末试卷','PDF','#F2F5F8','#2C4A6E'),
        ('复习讲义','高等数学','多元函数微分学','PDF','#FAF6EE','#8B5E34'),
        ('课件','计算机网络','网络层与路由','PPT','#FAF3F0','#8C3F2B'),
        ('笔记总结','数据结构','树与二叉树','DOCX','#F3F7F3','#2F5D46')]
    cards=''
    for kind,field,title,ext,bg,edge in examples:
        cards+=f"""<button class="card" data-type="{kind}"><span aria-hidden="true" class="cover" style="--stock:{bg};--spine:{edge}2e">{ext}</span>
<span class="card-body"><span class="meta">{kind} · {field}</span><strong>{title}</strong>
<span class="meta">{ext} · 示例文件</span></span></button>"""
    glyphs=['modules','chevron','next','back','close','add','download','external','search']
    labels=['模块','展开','进入','返回','关闭','新增','下载','外链','搜索']
    symbols=''.join(f'<span class="mono"><svg class="symbol" aria-hidden="true"><use href="#icon-{g}"/></svg>{label}</span>' for g,label in zip(glyphs,labels))
    scenes=''
    for k,(idx,en,fig,name,scene,route) in MODULES.items():
        scenes+=f'<div class="sample"><div class="mono"><span class="badge">{idx or "+"}</span> / {en}</div>{read(k+".svg")}<div class="meta">{name} / {scene}</div></div>'
    sheets=''
    for i,(fmt,(w,h,mode)) in enumerate(FORMATS.items()):
        svg=sheet('library',fmt,'期末复习|先找真题','打开资料库，选好科目，再筛选「往年真题」。')
        svg=svg.replace(' id="',f' id="{fmt}-')
        desc=f'{w} × {h} '+('mm' if fmt=='a3' else 'px')
        sheets+=f'<div {"hidden" if i else ""} data-spec="{desc}" style="--max:{min(1160,round(820*w/h))}px">{svg}</div>'
    fields={'CSS':css(),'BOOKS':read('library.svg'),'CARDS':cards,'SCENES':scenes,
            'ICONS':read('icons.svg').replace('id="','id="icon-').replace('<svg ','<svg aria-hidden="true" width="0" height="0" style="position:absolute" ',1),
            'FILTERS':controls(['全部']+[c[0] for c in examples]),'SYMBOLS':symbols,
            'FORMATS':controls(['3:4 海报','9:16 长图','1:1 方图','16:9 演示','2.35:1 横封','A3 印刷']),'SHEETS':sheets}
    doc=read('guide.html')
    for key,value in fields.items():
        doc=doc.replace('{{'+key+'}}',value)
    return doc

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('-o','--out',type=Path,required=True)
    args=p.parse_args()
    args.out.write_text(build(),encoding='utf-8')
    print(args.out)
