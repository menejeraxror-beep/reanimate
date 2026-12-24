import subprocess
U="/root/.claude/uploads/0aedfc5c-4f5a-5cda-ad6a-e0615c4dca6a/"
B={"cart":"9b8c53e4-IMG_1460.mp4","amber":"455b5953-IMG_1444.mp4","vit":"af15b748-IMG_1873.mp4","close":"b8af7da0-IMG_1867.mp4","label":"c5aed8f8-IMG_1868.mp4","van":"da4c0ee9-IMG_1894.mp4"}
# (timeline start, end, broll, source in)
CUTS=[(6.45,10.60,"cart",0.3),(10.60,14.95,"amber",0.0),(17.75,20.80,"amber",4.4),(23.00,26.90,"label",9.5),
      (42.80,44.55,"vit",0.2),(44.55,47.80,"close",0.5),(47.80,50.75,"van",2.5),(50.75,52.80,"vit",3.0)]
TAIL=2.9
inputs=["-i","aroll.mov"];fc=[];prev="[0:v]"
fc.append(f"[0:v]tpad=stop_mode=clone:stop_duration={TAIL}[v0]");prev="[v0]"
for i,(a,b,k,s) in enumerate(CUTS):
    inputs+=["-ss",str(s),"-t",str(round(b-a+0.1,3)),"-i",U+B[k]]
    fc.append(f"[{i+1}:v]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,fps=30,eq=contrast=1.05:saturation=1.08:brightness=0.01,unsharp=5:5:0.4,setpts=PTS-STARTPTS+{a}/TB[b{i}]")
    fc.append(f"{prev}[b{i}]overlay=0:0:enable='between(t,{a},{b})'[v{i+1}]");prev=f"[v{i+1}]"
fc.append(f"[0:a]apad=pad_dur={TAIL},volume=1.5dB[a]")
subprocess.run(["ffmpeg","-v","error","-y",*inputs,"-filter_complex",";".join(fc),"-map",prev,"-map","[a]","-c:v","libx264","-crf","16","-preset","medium","-r","30","-c:a","aac","-b:a","192k","-ar","48000","base.mp4"],check=True)
