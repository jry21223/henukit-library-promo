from film import *
fps=30
dest="type.mp4"
proc=sp.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(fps),'-i','pipe:0','-an','-vf','scale=out_color_matrix=bt709:flags=accurate_rnd+full_chroma_int,format=yuv420p','-c:v','libx264','-threads','2','-crf','15','-preset','fast','-profile:v','high','-level','4.1','-g','60','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',dest],stdin=sp.PIPE)
for i in range(14*fps):
    if i%30==0:print(i,flush=True)
    proc.stdin.write(frame(i/fps).tobytes())
proc.stdin.close()
sys.exit(proc.wait())
