import subprocess,sys
BASE="/home/user/bullmeat-reels-2kun/work/base6.mp4";MASK="/tmp/claude-0/s/399966684289/scratchpad/seg/mask.mkv"
# punch segments: (start, zoom)
P=[(0,1.0),(1.14,1.18),(2.78,1.0),(4.6,1.0),(6.82,1.2),(11.44,1.0),(15.36,1.12),(17.84,1.0),(20.82,1.25),(22.92,1.0),(27.84,1.12),(28.98,1.22),
   (31.3,1.0),(34.82,1.3),(37.28,1.0),(39.14,1.18),(41.0,1.0),(43.44,1.15),(45.38,1.0),(48.4,1.2),(51.2,1.0),(53.4,1.18),(55.38,1.0),(57.3,1.15),(59.08,1.0),(61.3,1.0)]
e="1"
for i in range(len(P)):
    s,z=P[i];e=f"if(gte(t,{s}),{z}+0.014*(t-{s}),{e})"
Z=f"({e})"
BL=[(4.5,.16),(15.25,.16),(27.75,.16),(43.35,.16),(0,.12)]
blur="+".join(f"between(t,{a},{a+d})" for a,d in BL)
cam=f"scale=w='trunc(720*{Z}/2)*2':h='trunc(1280*{Z}/2)*2':eval=frame,crop=720:1280:'(iw-720)/2':'(ih-1280)*0.38'"
fc=(f"[0:v]{cam},boxblur=10:2:enable='{blur}',split[b1][b2];"
    f"[1:v]scale=720:1280,format=gray,{cam},boxblur=10:2:enable='{blur}'[m];"
    f"[b2][m]alphamerge[p];"
    f"[2:v]format=rgba[bk];[3:v]format=rgba[fr];"
    f"[b1][bk]overlay=0:0:eof_action=pass[x1];[x1][p]overlay=0:0[x2];[x2][fr]overlay=0:0:eof_action=pass,format=yuv420p[v]")
out=sys.argv[1] if len(sys.argv)>1 else "out.mp4"
subprocess.run(["ffmpeg","-v","error","-y","-i",BASE,"-i",MASK,"-framerate","30","-i","fr_back/%05d.png","-framerate","30","-i","fr_front/%05d.png",
 "-filter_complex",fc,"-map","[v]","-map","0:a","-c:v","libx264","-crf","17","-preset","medium","-c:a","copy","-shortest",out],check=True)
