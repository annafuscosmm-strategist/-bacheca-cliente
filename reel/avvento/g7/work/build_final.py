import os
FONT="fonts/DMSerifDisplay.ttf"; SUBY=1640
# timeline TAGLIATA: rimosso "siamo al giorno 10" [8.56-9.68], tutto dopo -1.12
cues=[
 (0.2,2.6,"Ciao e benvenuta\nall'interno della mia rubrica:"),
 (2.6,4.8,"il barattolo dell'Avvento."),
 (4.8,8.5,"Ogni giorno apriamo insieme questo\nbarattolino, fino al 24 dicembre."),
 (8.56,10.18,"E vediamo oggi\nquale esercizio"),
 (10.18,13.98,"ci sarà all'interno,\nche faremo insieme. Io e te."),
 (13.98,18.38,"Un esercizio che faccio\nnelle mie lezioni di Pilates,"),
 (18.38,21.68,"ma che non è\nnecessariamente di Pilates,"),
 (21.68,24.98,"ma che ti serve a raggiungere\ni tuoi obiettivi."),
 (29.88,34.38,"Che bello! Questo lo facevo\na danza quando ero piccola:"),
 (34.38,38.38,"è la passeggiata sul bacino."),
 (38.38,42.58,"Facciamola sul tappetino, per ritrovare\nla mobilità della colonna."),
 (42.68,47.38,"Sai quelle giornate in cui dici\n«oggi mi sento particolarmente rigida»,"),
 (47.38,50.38,"come se avessi qualcosa\naggrappato alla schiena."),
 (50.38,52.68,"Ecco, questo esercizio\nti farà sentire leggera leggera."),
 (52.68,56.38,"Allora andiamo a camminare\ncon i glutei!"),
 (56.38,61.48,"1, 2, 3, 4, 5, 6…"),
 (61.88,63.58,"Torna indietro, vieni!"),
 (63.58,69.08,"Uno, due, tre, quattro,\ncinque, sei… otto!"),
]
os.makedirs("g7/work/subs",exist_ok=True)
F=[]
F.append("[0:v]eq=brightness=0.01:saturation=1.06,colorbalance=rm=0.04:bm=-0.05,vignette=PI/5[base]")
F.append("[1:v]format=rgba,fade=t=in:st=2.6:d=0.5:alpha=1,fade=t=out:st=6.9:d=0.6:alpha=1[ttl]")
F.append("[base][ttl]overlay=0:0:enable='between(t,2.6,7.6)'[t1]")
F.append("[2:v]format=rgba,fade=t=in:st=0.3:d=0.5:alpha=1[bdg]")
F.append("[t1][bdg]overlay=0:0[t2]")
cur="t2"
for i,(s,e,txt) in enumerate(cues):
    fn=f"g7/work/subs/s_{i:02d}.txt"; open(fn,"w",encoding="utf-8").write(txt)
    nxt=f"q{i}"
    F.append(f"[{cur}]drawtext=fontfile={FONT}:textfile={fn}:expansion=none:text_align=C:"
             f"fontcolor=white:fontsize=60:borderw=7:bordercolor=0xa01e1e:"
             f"shadowcolor=black@0.55:shadowx=3:shadowy=4:line_spacing=10:"
             f"x=(w-text_w)/2:y={SUBY}-text_h:enable='between(t,{s},{e})'[{nxt}]")
    cur=nxt
F.append("[3:v]format=rgba,fade=t=in:st=62.88:d=0.5:alpha=1[fc]")
F.append(f"[{cur}][fc]overlay=0:0:enable='gte(t,62.88)'[withbox]")
F.append("[withbox]tpad=stop_mode=clone:stop_duration=2.6[outv]")
open("g7/work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len(cues)} sottotitoli, box 62.88s, timeline tagliata")
