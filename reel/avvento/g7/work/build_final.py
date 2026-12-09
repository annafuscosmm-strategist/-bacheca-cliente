import os
FONT="fonts/DMSerifDisplay.ttf"; SUBY=1640
cues=[
 (0.2,2.6,"Ciao e benvenuta\nall'interno della mia rubrica:"),
 (2.6,4.8,"il barattolo dell'Avvento."),
 (4.8,8.5,"Ogni giorno apriamo insieme questo\nbarattolino, fino al 24 dicembre."),
 (8.5,11.3,"Siamo al giorno 10\ne vediamo oggi quale esercizio"),
 (11.3,15.1,"ci sarà all'interno,\nche faremo insieme. Io e te."),
 (15.1,19.5,"Un esercizio che faccio\nnelle mie lezioni di Pilates,"),
 (19.5,22.8,"ma che non è\nnecessariamente di Pilates,"),
 (22.8,26.1,"ma che ti serve a raggiungere\ni tuoi obiettivi."),
 (31.0,35.5,"Che bello! Questo lo facevo\na danza quando ero piccola:"),
 (35.5,39.5,"è la passeggiata sul bacino."),
 (39.5,43.7,"Facciamola sul tappetino, per ritrovare\nla mobilità della colonna."),
 (43.8,48.5,"Sai quelle giornate in cui dici\n«oggi mi sento particolarmente rigida»,"),
 (48.5,51.5,"come se avessi qualcosa\naggrappato alla schiena?"),
 (51.5,53.8,"Ecco, questo esercizio\nti farà sentire leggera leggera."),
 (53.8,57.5,"Allora andiamo a camminare\ncon i glutei!"),
 (57.5,62.6,"1, 2, 3, 4, 5, 6…"),
 (63.0,64.7,"Torna indietro, vieni!"),
 (64.7,70.2,"Uno, due, tre, quattro,\ncinque, sei… otto!"),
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
# box "Seguimi qui" nel finale
F.append("[3:v]format=rgba,fade=t=in:st=64.0:d=0.5:alpha=1[fc]")
F.append(f"[{cur}][fc]overlay=0:0:enable='gte(t,64.0)'[withbox]")
F.append("[withbox]tpad=stop_mode=clone:stop_duration=2.6[outv]")
open("g7/work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len(cues)} sottotitoli, box da 64.0s + freeze 2.6s")
