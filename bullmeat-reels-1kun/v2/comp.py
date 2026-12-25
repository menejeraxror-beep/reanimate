import subprocess
W,H=2160,3840
up=f"atadenoise=0a=0.03:0b=0.05:1a=0.03:1b=0.05:2a=0.03:2b=0.05:s=7,hqdn3d=3:3:5:5,scale={W}:{H}:flags=lanczos,cas=strength=0.6,unsharp=3:3:0.35:3:3:0.0"
fc=(f"[0:v]{up},split[b1][b2];"
    f"[1:v]fps=60,scale={W}:{H}:flags=bicubic,format=gray,boxblur=2:1,drawbox=c=black:t=fill:enable='between(t,39.9,43.45)'[m];"
    f"[b2][m]alphamerge[p];"
    f"[2:v]scale={W}:{H}:flags=lanczos,format=rgba[bk];[3:v]scale={W}:{H}:flags=lanczos,format=rgba[fr];"
    f"[5:v]setpts=PTS/(8.0/3.55)+39.9/TB,scale={W}:{H}:flags=lanczos,cas=strength=0.4[mp];[b1][mp]overlay=0:0:eof_action=pass:enable='between(t,39.9,43.449)'[b0];[b0][bk]overlay=0:0:eof_action=pass[x1];[x1][p]overlay=0:0[x2];[x2][fr]overlay=0:0:eof_action=pass,format=yuv420p[v];"
    f"[0:a]asplit[va][sc];[4:a]volume=0.55[mu];[mu][sc]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350:makeup=1[md];"
    f"[va][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]")
subprocess.run(["ffmpeg","-v","error","-y","-i","base_raw.mov","-i","mask.mkv","-framerate","60","-i","fr_back/%05d.png","-framerate","60","-i","fr_front/%05d.png","-i","music.wav","-i","/root/.claude/uploads/0aedfc5c-4f5a-5cda-ad6a-e0615c4dca6a/6a2c6cd8-Samarqand_vokzal_zoom_4K.mp4",
 "-filter_complex",fc,"-map","[v]","-map","[a]","-c:v","libx264","-crf","14","-preset","medium","-profile:v","high","-level","5.2","-r","60",
 "-c:a","aac","-b:a","320k","-movflags","+faststart","-t","47.3","out_raw_4k60.mp4"],check=True)
