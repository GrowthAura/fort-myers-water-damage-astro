import subprocess, sys, glob, os
from PIL import Image
for mp4 in sys.argv[1:]:
    base = mp4[:-4]
    d = f"{base}-frames"
    os.makedirs(d, exist_ok=True)
    dur = float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",mp4]).decode().strip())
    step = 5 if dur <= 120 else 10
    subprocess.run(["ffmpeg","-v","error","-y","-i",mp4,"-vf",f"fps=1/{step}",f"{d}/f%03d.jpg"], check=True)
    fs = sorted(glob.glob(f"{d}/f*.jpg"))
    # tile 4 cols; thumb 320 wide keeping aspect
    tw = 320
    thumbs=[]
    for f in fs:
        im = Image.open(f); w,h = im.size
        thumbs.append(im.resize((tw, int(tw*h/w))))
    th = max(t.height for t in thumbs)
    cols=4; rows=(len(thumbs)+cols-1)//cols
    sheet = Image.new("RGB",(cols*tw, rows*th),"white")
    for i,t in enumerate(thumbs):
        sheet.paste(t,((i%cols)*tw,(i//cols)*th))
    sheet.save(f"{base}-sheet.jpg",quality=85)
    print(base, f"dur={dur:.0f}s step={step} frames={len(fs)} sheet={sheet.size}")
