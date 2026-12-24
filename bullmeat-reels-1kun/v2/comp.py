import subprocess
W,H=2160,3840
up=f"hqdn3d=1.5:1.5:3:3,scale={W}:{H}:flags=lanczos,unsharp=5:5:0.9:5:5:0.0"
fc=(f"[0:v]{up},split[b1][b2];"
    f"[1:v]fps=60,scale={W}:{H}:flags=bicubic,format=gray,boxblur=2:1[m];"
    f"[b2][m]alphamerge[p];"
    f"[2:v]scale={W}:{H}:flags=lanczos,format=rgba[bk];[3:v]scale={W}:{H}:flags=lanczos,format=rgba[fr];"
    f"[b1][bk]overlay=0:0:eof_action=pass[x1];[x1][p]overlay=0:0[x2];[x2][fr]overlay=0:0:eof_action=pass,format=yuv420p[v];"
    f"[0:a]asplit[va][sc];[4:a]volume=0.55[mu];[mu][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350:makeup=1[md];"
    f"[va][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(["ffmpeg","-v","error","-y","-i","base.mov","-i","mask.mkv","-framerate","60","-i","fr_back/%05d.png","-framerate","60","-i","fr_front/%05d.png","-i","music.wav",
 "-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-crf","16","-preset","medium","-profile:v","high","-level","5.2","-r","60",
 "-c:a","aac","-b:a","320k","-movflags","+faststart","-t","47.3","out_4k60.mp4"],check=True)
