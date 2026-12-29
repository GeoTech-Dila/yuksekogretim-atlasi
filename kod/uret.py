import anlat as m
from PIL import Image,ImageDraw
import subprocess,math
P=m.P
import shutil
bin=m.Path(shutil.which('ffmpeg') or 'ffmpeg').parent
fps=20
times=[23,23,35,24,23,23,24,24,25,26,25]
N=140
offset='+'.join(f'{(sec-7)*fps}*gte(N\\,{N*(i+1)})' for i,sec in enumerate(times[:-1]))
vf=f'setpts=(N+{offset})/{fps}/TB,fps=30,tpad=stop_mode=clone:stop_duration={times[-1]-7}'
fn=P/'Atlas_Anlatimli.mp4'
out=subprocess.Popen([str(bin/'ffmpeg.exe'),'-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r',str(fps),'-i','-','-vf',vf,'-c:v','libx264','-threads','5','-preset','veryfast','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',str(fn)],stdin=subprocess.PIPE)
prev=Image.new('RGB',(1920,1080),m.bg)
for j in range(1,12):
 print(j,flush=True);m.init(j)
 for n in range(N):
  t=n/fps;im=m.frame(j,max(0,t-.75))
  if n<16:
   f=m.ease(n/16)
   if j%3==0:im=Image.blend(prev,im,f)
   elif j%3==1:
    y=round(1080*f);im.paste(prev.crop((0,y,1920,1080)),(0,y))
    ImageDraw.Draw(im).rectangle((0,y,1920,y+8),m.teal)
   else:
    for k in range(8):
     x=round(1920*m.ease((n-k*.65)/11))
     im.paste(prev.crop((x,k*135,1920,k*135+135)),(x,k*135))
  if j==3 and 16<=n<118:
   d=ImageDraw.Draw(im);k=min(3,(n-16)//26);y=366+64*(k+1)
   d.rounded_rectangle((999,y-5,1850,y+43),10,outline=m.teal,width=3)
  if j!=3 and 92<=n<126:
   x=round(55+1806*m.ease((n-92)/34))
   ImageDraw.Draw(im).line((55,831,x,831),m.teal,3)
  out.stdin.write(im.tobytes())
 prev=im
out.stdin.close()
assert out.wait()==0
subprocess.run([str(bin/'ffprobe.exe'),'-v','error','-show_entries','stream=duration,nb_frames,width,height,codec_name,r_frame_rate',str(fn)],stdout=open(P/'video.txt','w'),check=True)
print(sum(times))


