import json,subprocess,re
U="/root/.claude/uploads/0aedfc5c-4f5a-5cda-ad6a-e0615c4dca6a/"
E=json.load(open("edl.json"));segs=[tuple(s) for s in E["segs"]]
F=1/30; snap=lambda x: round(round(x/F)*F,4)
# split last segment at a sentence pause (src 15.99)
# v5: no jump cuts inside a take (merge afb 2.48-3.29 + 3.7-12.33, 5156 1.54-7.77 + 7.92-9.71)
s3=segs[3];s4=segs[4];s5=segs[5];s6=segs[6];ci,f,a,b=segs[7]
segs=segs[:3]+[(s3[0],s3[1],s3[2],s4[3]),(s5[0],s5[1],s5[2],s6[3]),(ci,f,a,15.99),(ci,f,15.99,b)]
B={"amber":("455b5953-IMG_1444.mp4",0.3),"label":("c5aed8f8-IMG_1868.mp4",10.0),"vit":("af15b748-IMG_1873.mp4",0.4),"van":("da4c0ee9-IMG_1894.mp4",2.6)}
INS={1:("amber",1.6),2:("label",1.5),4:("vit",1.5),5:("van",1.8)}   # insert AFTER segment index (old numbering after split)
pieces=[]
for i,s in enumerate(segs):
    pieces.append(("A",s))
    if i in INS: pieces.append(("B",INS[i]))
files=[];inputs=[];fc=[];cat=""
def inp(path):
    if path not in files: files.append(path); inputs.extend(["-i",path])
    return files.index(path)
tl=0;shifts=[]
grade="eq=contrast=1.05:saturation=1.08:brightness=0.01,unsharp=5:5:0.3,format=yuv420p"
for n,(kind,p) in enumerate(pieces):
    if kind=="A":
        ci,f,a,b=p;a=snap(a);b=snap(b);k=inp(U+f)
        crop="crop=1296:2304:(iw-1296)/2:620," if ci==0 else ""
        fd=0.012
    else:
        (name,dur)=p;f,a=B[name];b=snap(a+dur);a=snap(a);k=inp(U+f);crop="";fd=0.08
        shifts.append((round(tl*1000),round((b-a)*1000)))
    d=round(b-a,4)
    fc.append(f"[{k}:v]trim=start={a}:end={b},setpts=PTS-STARTPTS,{crop}scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30,{grade}[v{n}]")
    mute=",volume=0" if kind=="B" else ""
    fc.append(f"[{k}:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d={fd},afade=t=out:st={d-fd:.4f}:d={fd}{mute}[a{n}]")
    cat+=f"[v{n}][a{n}]";tl+=d
fc.append(f"{cat}concat=n={len(pieces)}:v=1:a=1[vc][ac]")
fc.append("[vc]tpad=stop_mode=clone:stop_duration=2.9[v]");fc.append("[ac]apad=pad_dur=2.9,volume=1.5dB[a]")
subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]","-c:v","libx264","-crf","16","-preset","medium","-r","30","-c:a","aac","-b:a","192k","base5.mp4"],check=True)
print("speech+inserts",round(tl,2),"shifts",shifts)
json.dump(shifts,open("shifts5.json","w"))
