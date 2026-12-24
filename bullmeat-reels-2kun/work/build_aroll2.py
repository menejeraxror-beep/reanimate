import json,subprocess
U="/root/.claude/uploads/0aedfc5c-4f5a-5cda-ad6a-e0615c4dca6a/"
E=json.load(open("edl.json"));segs=E["segs"]
F=1/30
snap=lambda x: round(round(x/F)*F,4)
inputs=[];fc=[];cat=""
files=[]
for s in segs:
    if s[1] not in files: files.append(s[1])
for f in files: inputs+=["-i",U+f]
for i,(ci,f,a,b) in enumerate(segs):
    k=files.index(f);a=snap(a);b=snap(b);d=round(b-a,4)
    crop="crop=1296:2304:(iw-1296)/2:620," if ci==0 else ""
    fc.append(f"[{k}:v]trim=start={a}:end={b},setpts=PTS-STARTPTS,{crop}scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30,eq=contrast=1.05:saturation=1.08:brightness=0.01,unsharp=5:5:0.3,format=yuv420p[v{i}]")
    fc.append(f"[{k}:a]atrim=start={a}:end={b},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.012,afade=t=out:st={d-0.012:.4f}:d=0.012[a{i}]")
    cat+=f"[v{i}][a{i}]"
fc.append(f"{cat}concat=n={len(segs)}:v=1:a=1[v][a]")
subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map","[v]","-map","[a]","-c:v","libx264","-crf","16","-preset","medium","-c:a","pcm_s16le","aroll.mov"],check=True)
