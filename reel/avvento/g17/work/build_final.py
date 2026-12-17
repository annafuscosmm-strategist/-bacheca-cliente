import os
FONT="fonts/DMSerifDisplay.ttf"; SUBY=1640
cues=[
 (0.0,2.0,"Ciao, benvenuta\nnella mia rubrica:"),
 (2.0,3.7,"Il barattolo dell'Avvento."),
 (3.76,7.5,"Ogni giorno, fino al 24 dicembre,\napriamo insieme questo barattolo"),
 (7.6,10.0,"e scopriamo un esercizio\nche fa bene al nostro corpo,"),
 (10.0,13.5,"alla nostra mente, alla nostra anima,\ndi Pilates e non,"),
 (13.5,16.8,"che utilizzo nelle mie lezioni\ne che ti rigenererà."),
 (17.04,20.2,"Vediamo cosa ci dà\nil nostro barattolo oggi."),
 (20.4,21.4,"E allora, bambina?"),
 (21.4,23.0,"Che ci piace!"),
 (23.0,25.9,"Sequenza pancia piatta!"),
 (26.0,28.7,"Allora, ecco due esercizi top in arrivo:"),
 (28.7,30.9,"srotola il tappetino e andiamo!"),
]
os.makedirs("g17/work/subs",exist_ok=True)
F=[]
F.append("[0:v]eq=brightness=0.01:saturation=1.06,colorbalance=rm=0.04:bm=-0.05,vignette=PI/5[base]")
F.append("[1:v]format=rgba,fade=t=in:st=2.0:d=0.5:alpha=1,fade=t=out:st=5.6:d=0.6:alpha=1[ttl]")
F.append("[base][ttl]overlay=0:0:enable='between(t,2.0,6.3)'[t1]")
F.append("[2:v]format=rgba,fade=t=in:st=0.3:d=0.5:alpha=1[bdg]")
F.append("[t1][bdg]overlay=0:0[t2]")
cur="t2"
for i,(s,e,txt) in enumerate(cues):
    fn=f"g17/work/subs/s_{i:02d}.txt"; open(fn,"w",encoding="utf-8").write(txt)
    nxt=f"q{i}"
    F.append(f"[{cur}]drawtext=fontfile={FONT}:textfile={fn}:expansion=none:text_align=C:"
             f"fontcolor=white:fontsize=60:borderw=7:bordercolor=0xa01e1e:"
             f"shadowcolor=black@0.55:shadowx=3:shadowy=4:line_spacing=10:"
             f"x=(w-text_w)/2:y={SUBY}-text_h:enable='between(t,{s},{e})'[{nxt}]")
    cur=nxt
F.append("[3:v]format=rgba,fade=t=in:st=44.0:d=0.5:alpha=1[fc]")
F.append(f"[{cur}][fc]overlay=0:0:enable='gte(t,44.0)'[withbox]")
F.append("[withbox]tpad=stop_mode=clone:stop_duration=2.6[outv]")
open("g17/work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len(cues)} sottotitoli, box 44.0s + freeze")
