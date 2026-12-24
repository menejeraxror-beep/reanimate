import subprocess
U="/root/.claude/uploads/0aedfc5c-4f5a-5cda-ad6a-e0615c4dca6a/"
A=[("c162e4db-IMG_1854.mp4",0.0,13.65),("5a2904fc-IMG_1860.mp4",0.80,13.6),("dd393970-IMG_1861.mp4",0.45,17.9)]
O=[(10.85,1.0,"v","f178fb1a-IMG_2044.mp4",0.5),(11.85,0.85,"v","d215d7b3-IMG_1866.mp4",1.0),
   (13.9,1.65,"v","15c21060-IMG_1894.mp4",2.6),
   (21.7,2.1,"i","02002e76-image.jpg",0),(23.8,2.0,"i","95c4af8b-image.jpg",0),
   (26.65,1.65,"i","96243d76-image.jpg",0),(28.3,1.9,"v","105a7cfa-IMG_2013.mp4",3.0),
   (35.8,1.4,"v","15c21060-IMG_1894.mp4",4.6)]
fit="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1"
# cinematic warm grade: lift blacks slightly, teal shadows / warm highlights, filmic S-curve
grade=("colorbalance=rs=-0.04:gs=0.0:bs=0.05:rm=0.03:bm=-0.02:rh=0.06:gh=0.02:bh=-0.05,"
       "curves=master='0/0.03 0.25/0.21 0.5/0.5 0.75/0.79 1/0.97',eq=saturation=1.12:contrast=1.04")
inp=[];fc=[];cat=""
for i,(f,a,b) in enumerate(A):
    inp+=["-i",U+f];d=b-a
    fc.append(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=60,{fit},{grade}[v{i}]")
    fc.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={d-0.02:.3f}:d=0.02[a{i}]")
    cat+=f"[v{i}][a{i}]"
fc.append(f"{cat}concat=n={len(A)}:v=1:a=1[base][aout]")
last="base";n=len(A)
for j,(t,d,k,f,s) in enumerate(O):
    if k=="v":
        inp+=["-i",U+f];fc.append(f"[{n}:v]trim={s}:{s+d},setpts=PTS-STARTPTS+{t}/TB,fps=60,{fit},{grade}[o{j}]")
    else:
        inp+=["-loop","1","-t",str(d+0.2),"-i",U+f];fr=int((d+0.2)*60)
        fc.append(f"[{n}:v]scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,zoompan=z='1+0.06*on/{fr}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=720x1280:fps=60,setsar=1,{grade},setpts=PTS-STARTPTS+{t}/TB[o{j}]")
    fc.append(f"[{last}][o{j}]overlay=0:0:enable='between(t,{t},{t+d-0.001})':eof_action=pass[x{j}]");last=f"x{j}";n+=1
fc.append(f"[{last}]tpad=stop_mode=clone:stop_duration=3.4,format=yuv420p[v]");fc.append("[aout]apad=pad_dur=3.4[a]")
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]","-c:v","libx264","-crf","12","-preset","medium","-r","60","-c:a","pcm_s16le","base.mov"],check=True)
