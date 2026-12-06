import os
FONT="fonts/DMSerifDisplay.ttf"; SUBY=1640
cues=[
 (0.3,4.3,"Ciao e benvenuto anche oggi\nall'interno della mia rubrica:"),
 (4.3,6.0,"il barattolo dell'Avvento."),
 (6.0,9.7,"Ogni giorno apriamo il barattolino\ned uscirà un esercizio"),
 (9.7,13.2,"che possiamo fare insieme,\nadesso ma non troppo."),
 (13.2,17.2,"Esercizi che uso con le mie allieve\nall'interno delle mie lezioni"),
 (17.2,20.4,"e che portano loro\na meravigliosi risultati."),
 (20.4,24.7,"E allora, vediamo oggi il nostro\nbarattolino che cosa ci farà fare."),
 (27.7,31.6,"Oh, gli shift laterali!"),
 (31.6,35.1,"Ragazzi, esercizio\ncontro il mal di schiena."),
 (35.4,38.6,"Fantastico! Prendi il tappetino\ne facciamolo insieme."),
 (38.6,42.2,"Dove indica la freccia in giù,\nil tuo corpo resta immobile."),
 (42.2,46.2,"Dall'ombelico in su, trasli il corpo\na destra e a sinistra."),
 (46.2,49.3,"Se sei stata seduta tante ore,\nquesto è l'esercizio perfetto"),
 (49.3,52.3,"per riallineare la schiena\ne ritrovare giovamento."),
 (52.4,54.8,"Segui per l'esercizio di domani."),
]
os.makedirs("g6/work/subs",exist_ok=True)
F=[]
F.append("[0:v]eq=brightness=0.01:saturation=1.06,colorbalance=rm=0.04:bm=-0.05,vignette=PI/5[base]")
# title appears when she names "il barattolo dell'Avvento" (~4.4-6.0)
F.append("[1:v]format=rgba,fade=t=in:st=4.3:d=0.5:alpha=1,fade=t=out:st=8.4:d=0.6:alpha=1[ttl]")
F.append("[base][ttl]overlay=0:0:enable='between(t,4.3,9.1)'[t1]")
F.append("[2:v]format=rgba,fade=t=in:st=0.3:d=0.5:alpha=1[bdg]")
F.append("[t1][bdg]overlay=0:0[t2]")
cur="t2"
for i,(s,e,txt) in enumerate(cues):
    fn=f"g6/work/subs/s_{i:02d}.txt"; open(fn,"w",encoding="utf-8").write(txt)
    nxt=f"q{i}"
    F.append(f"[{cur}]drawtext=fontfile={FONT}:textfile={fn}:expansion=none:text_align=C:"
             f"fontcolor=white:fontsize=60:borderw=7:bordercolor=0xa01e1e:"
             f"shadowcolor=black@0.55:shadowx=3:shadowy=4:line_spacing=10:"
             f"x=(w-text_w)/2:y={SUBY}-text_h:enable='between(t,{s},{e})'[{nxt}]")
    cur=nxt
# follow box when she says "Segui" (52.4) -> fade in 52.0, hold to end
F.append("[3:v]format=rgba,fade=t=in:st=52.0:d=0.5:alpha=1[fc]")
F.append(f"[{cur}][fc]overlay=0:0:enable='gte(t,52.0)'[withbox]")
# freeze last frame ~2.6s so the box stays readable
F.append("[withbox]tpad=stop_mode=clone:stop_duration=2.6[outv]")
open("g6/work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len(cues)} sottotitoli, box da 52.0s + freeze 2.6s")
