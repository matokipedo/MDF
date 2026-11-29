# Regenerate the mock SOP photos/videos:  python3 tools/sop-mock-media.py media/sop   (needs Pillow + ffmpeg, both free)
# Text comes from tools/sop_data.py, the same SOP text that is in content.js.
import sys, os, subprocess
sys.path.insert(0, os.path.dirname(__file__))
from sop_data import SOP
from sop_art import scene, label, CROP_COL
from PIL import Image
OUT=sys.argv[1]; os.makedirs(OUT, exist_ok=True)
NAMES={"maize":"Maize / Milho","sesame":"Sesame / Gergelim","pigeonpea":"Pigeon pea / Feijão bóer","groundnut":"Groundnuts / Amendoim",
 "tomato":"Tomato / Tomate","cabbage":"Cabbage / Repolho","onion":"Onion / Cebola","leafy":"Couve / Verduras"}
only=sys.argv[2:] 
for crop, steps in SOP.items():
  col=tuple(int(v*.75) for v in CROP_COL[crop])
  for i,s in enumerate(steps,1):
    if only and f"{crop}-{i}" not in only: continue
    seed=hash((crop,i))%10000
    im=scene(crop,s["stage"],480,270,seed,t=1.0)
    label(im,"MOCK PHOTO · FOTO DE EXEMPLO",f"{NAMES[crop]} · {i}. {s['title'][0]}",None,col)
    im.save(f"{OUT}/{crop}-{i}.jpg","JPEG",quality=70,optimize=True,progressive=True)
    fps,secs=10,6; W,H=480,270
    p=subprocess.Popen(["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(fps),"-i","-",
       "-c:v","libx264","-profile:v","baseline","-level","3.0","-pix_fmt","yuv420p","-crf","34","-preset","veryslow","-movflags","+faststart","-an",f"{OUT}/{crop}-{i}.mp4"],stdin=subprocess.PIPE)
    for f in range(fps*secs):
      t=f/(fps*secs-1)
      fr=scene(crop,s["stage"],W,H,seed,t=t)
      label(fr,"MOCK VIDEO · VÍDEO DE EXEMPLO",f"{i}. {s['title'][0]} / {s['title'][1]}",None,col)
      # progress bar
      from PIL import ImageDraw; d=ImageDraw.Draw(fr); d.rectangle([0,H-4,int(W*t),H],fill=(255,220,80))
      p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
  print(crop, flush=True)
