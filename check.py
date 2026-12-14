from io import BytesIO
import json, subprocess as sp, sys
from pathlib import Path
from PIL import Image, ImageDraw

for file in map(Path,sys.argv[1:]):
    probe=json.loads(sp.check_output(['ffprobe','-v','error','-of','json','-show_streams','-show_format',file]))
    f=probe['format']
    v,= [s for s in probe['streams'] if s['codec_type']=='video']
    assert (v['width'],v['height'],v['codec_name'],v['pix_fmt']) == (1080,1920,'h264','yuv420p'), v
    print(file.name,f['size'],f['duration'],v['avg_frame_rate'],[(s['codec_type'],s['codec_name']) for s in probe['streams']],flush=True)
    sp.run(['ffmpeg','-v','error','-xerror','-threads','2','-i',file,'-f','null','-'],check=True)
    length=float(f['duration'])
    sheet=Image.new('RGB',(1152,716),'#d4d0c6')
    draw=ImageDraw.Draw(sheet)
    for i,p in enumerate((.04,.13,.22,.32,.42,.52,.62,.72,.82,.93)):
        t=length*p
        data=sp.check_output(['ffmpeg','-v','error','-ss',str(t),'-threads','2','-i',file,'-frames:v','1','-vf','scale=180:320','-threads','1','-f','image2pipe','-c:v','png','-'])
        x=i%5*224+20
        y=i//5*352+11
        sheet.paste(Image.open(BytesIO(data)),(x,y))
        draw.text((x,y+323),f'{t:05.2f} s',fill='black')
    sheet.save(file.with_suffix('.sheet.png'))
