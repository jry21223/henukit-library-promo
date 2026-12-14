set -eu
f=HENU-Kit-Editorial-14s.mp4
ffmpeg -y -v error -i type.mp4 -i score.wav -map 0:v -map 1:a -af 'volume=-1dB' -c:v copy -c:a aac -b:a 192k -movflags +faststart -metadata title='HENU Kit 资料库｜翻页' "$f"
ffprobe -v error -show_entries 'stream=codec_name,width,height,channels,sample_rate,r_frame_rate,nb_frames,pix_fmt,color_space:format=duration,size' "$f"
ffmpeg -hide_banner -nostats -threads 2 -i "$f" -af ebur128=peak=true -f null - 2>&1|tail -16
ffmpeg -v error -y -threads 2 -i "$f" -vf 'fps=2,scale=216:384,tile=7x4:margin=4:padding=4:color=gray' -frames:v 1 final.png
