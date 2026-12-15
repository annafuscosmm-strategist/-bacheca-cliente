import os
FONT="fonts/DMSerifDisplay.ttf"; SUBY=1640
cues=[
 (0.0,2.2,"Ciao e benvenuto\nall'interno della mia rubrica:"),
 (2.2,3.9,"il barattolo dell'Avvento."),
 (3.9,7.6,"Oggi vediamo che esercizio\nci aspetta per allenarci insieme"),
 (7.6,11.8,"e poter dire a tutti\nche anche oggi ti sei allenata."),
 (16.0,18.3,"E poi, questi esercizi…"),
 (18.3,20.6,"ma perché li ho messi\ncosì faticosi?"),
 (20.8,24.5,"Il side plank, ragazzi:"),
 (24.5,30.0,"sappiate che fa parte dei tre esercizi\npiù consigliati contro il mal di schiena."),
 (30.0,33.2,"Andiamo a vedere bene\ncome si fa il side plank:"),
 (33.2,35.8,"tappetino e via!"),
]
os.makedirs("g15/work/subs",exist_ok=True)
F=[]
F.append("[0:v]eq=brightness=0.01:saturation=1.06,colorbalance=rm=0.04:bm=-0.05,vignette=PI/5[base]")
F.append("[1:v]format=rgba,fade=t=in:st=2.2:d=0.5:alpha=1,fade=t=out:st=6.0:d=0.6:alpha=1[ttl]")
F.append("[base][ttl]overlay=0:0:enable='between(t,2.2,6.7)'[t1]")
F.append("[2:v]format=rgba,fade=t=in:st=0.3:d=0.5:alpha=1[bdg]")
F.append("[t1][bdg]overlay=0:0[t2]")
cur="t2"
for i,(s,e,txt) in enumerate(cues):
    fn=f"g15/work/subs/s_{i:02d}.txt"; open(fn,"w",encoding="utf-8").write(txt)
    nxt=f"q{i}"
    F.append(f"[{cur}]drawtext=fontfile={FONT}:textfile={fn}:expansion=none:text_align=C:"
             f"fontcolor=white:fontsize=60:borderw=7:bordercolor=0xa01e1e:"
             f"shadowcolor=black@0.55:shadowx=3:shadowy=4:line_spacing=10:"
             f"x=(w-text_w)/2:y={SUBY}-text_h:enable='between(t,{s},{e})'[{nxt}]")
    cur=nxt
F.append("[3:v]format=rgba,fade=t=in:st=37.0:d=0.5:alpha=1[fc]")
F.append(f"[{cur}][fc]overlay=0:0:enable='gte(t,37.0)'[withbox]")
F.append("[withbox]tpad=stop_mode=clone:stop_duration=2.6[outv]")
open("g15/work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len(cues)} sottotitoli, box 37.0s + freeze 2.6s")
