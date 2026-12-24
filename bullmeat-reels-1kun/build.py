import subprocess
U="/root/.claude/uploads/0aedfc5c-4f5a-5cda-ad6a-e0615c4dca6a/"
A=[("c162e4db-IMG_1854.mp4",5.35,13.65),("5a2904fc-IMG_1860.mp4",0.0,13.6),("dd393970-IMG_1861.mp4",0.0,17.9)]
# overlays: (timeline_start, dur, kind, file, src_start)
O=[(5.50,1.0,"v","f178fb1a-IMG_2044.mp4",0.5),(6.50,0.85,"v","d215d7b3-IMG_1866.mp4",1.0),
   (9.35,1.65,"v","15c21060-IMG_1894.mp4",2.6),
   (17.15,2.1,"i","02002e76-image.jpg",0),(19.25,2.0,"i","95c4af8b-image.jpg",0),
   (22.55,1.65,"i","96243d76-image.jpg",0),(24.2,1.9,"v","105a7cfa-IMG_2013.mp4",3.0),
   (31.70,1.4,"v","15c21060-IMG_1894.mp4",4.6)]
fit="scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,setsar=1"
grade="eq=contrast=1.05:saturation=1.08:brightness=0.01"
inp=[];fc=[];cat=""
for i,(f,a,b) in enumerate(A):
    inp+=["-i",U+f];d=b-a
    fc.append(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,{fit},{grade}[v{i}]")
    fc.append(f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.012,afade=t=out:st={d-0.012:.3f}:d=0.012[a{i}]")
    cat+=f"[v{i}][a{i}]"
fc.append(f"{cat}concat=n={len(A)}:v=1:a=1[base][aout]")
last="base";n=len(A)
for j,(t,d,k,f,s) in enumerate(O):
    if k=="v":
        inp+=["-i",U+f]
        fc.append(f"[{n}:v]trim={s}:{s+d},setpts=PTS-STARTPTS+{t}/TB,fps=30,{fit},{grade}[o{j}]")
    else:
        inp+=["-loop","1","-t",str(d+0.2),"-i",U+f]
        fr=int((d+0.2)*30)
        fc.append(f"[{n}:v]scale=1440:2560:force_original_aspect_ratio=increase,crop=1440:2560,zoompan=z='1+0.06*on/{fr}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=720x1280:fps=30,setsar=1,{grade},setpts=PTS-STARTPTS+{t}/TB[o{j}]")
    fc.append(f"[{last}][o{j}]overlay=0:0:enable='between(t,{t},{t+d-0.001})':eof_action=pass[x{j}]");last=f"x{j}";n+=1
fc.append(f"[{last}]format=yuv420p[v]")
subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",";".join(fc),"-map","[v]","-map","[aout]","-c:v","libx264","-crf","17","-preset","medium","-r","30","-c:a","aac","-b:a","192k","-movflags","+faststart","bullmeat-1kun-samarqand.mp4"],check=True)
