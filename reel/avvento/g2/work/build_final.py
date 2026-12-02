import os
FONT="fonts/DMSerifDisplay.ttf"
SUBY=1640
cues=[
 (0.0,2.3,"Ciao e benvenuta\nall'interno della mia rubrica:"),
 (2.3,4.2,"il barattolo dell'Avvento."),
 (4.2,6.5,"Oggi è il secondo giorno."),
 (6.5,8.7,"Andiamo a estrarre\nun bigliettino"),
 (8.7,10.9,"che contiene un esercizio\ndi pilates, ma non troppo."),
 (11.0,13.3,"Che può essere\nper la tua schiena,"),
 (13.3,15.4,"che può essere\nper tonificare,"),
 (15.5,18.0,"un esercizio anche\nper la respirazione."),
 (18.0,20.8,"Insomma, un esercizio\nche ti svolta la giornata."),
 (20.8,23.5,"Vediamo cosa c'è\nnel nostro barattolo."),
 (27.8,29.3,"Oh, ragazzi!"),
 (29.3,32.0,"Affondi con torsione!"),
 (32.0,35.5,"Esercizio per i glutei,\nma anche per le gambe."),
 (35.8,38.3,"Gli affondi con torsione\nsono finissimi."),
 (38.3,42.0,"Io li uso soprattutto negli\nallenamenti per il lipedema."),
 (42.0,43.0,"Ma perché?"),
 (43.0,45.0,"Perché si vede nella torsione."),
 (45.0,47.0,"Andiamo a fare\nl'esercizio insieme."),
 (47.0,50.6,"Affondo con torsione. Allora:"),
 (50.6,53.5,"affondo portando avanti\nla gamba destra,"),
 (53.5,56.2,"teniamo dietro\nla gamba sinistra,"),
 (56.2,58.7,"e affondiamo\ntra le due gambe."),
 (58.7,60.3,"Che cosa significa questo?"),
 (60.3,64.0,"Formare due angoli\ndi 90 gradi:"),
 (64.0,67.2,"tra busto e coscia,\ncoscia e gamba."),
 (67.2,71.0,"Il piede dietro,\ntacco su, mi raccomando."),
 (71.3,75.7,"Quindi affondo, perché io\naffondo tra le gambe."),
 (75.7,78.0,"Evitiamo questo."),
 (78.0,80.5,"Questo non è un affondo, ragazzi,"),
 (80.5,82.3,"anche perché, vedi,\nmi fa cadere."),
 (82.3,85.0,"Io devo affondare\ntra le due gambe,"),
 (85.0,86.7,"e ci aggiungo la torsione."),
 (86.7,90.0,"Porta qui le due braccia,"),
 (90.0,94.5,"espira, torna, espira,\ntorna, ancora,"),
 (95.7,97.1,"e ritorno."),
 (97.1,101.5,"Questo esercizio\nnon può mai mancare"),
 (101.5,103.2,"negli allenamenti\ncontro la cellulite"),
 (103.2,106.7,"e negli allenamenti\nper il lipedema."),
 (106.7,108.8,"Una condizione\nche io conosco bene,"),
 (108.8,110.3,"perché ne sono affetta."),
 (110.3,113.5,"E se questi affondini\nti sono piaciuti,"),
 (113.5,116.0,"inseriscili nel tuo\nworkout di oggi."),
 (116.0,118.7,"Prova, fammi sapere\ncom'è andata."),
 (118.7,121.5,"E qual è la difficoltà\nche hai provato?"),
]
CARD_IN=121.5
os.makedirs("g2/work/subs",exist_ok=True)
F=[]
F.append("[0:v]eq=brightness=0.01:saturation=1.06,colorbalance=rm=0.04:bm=-0.05,vignette=PI/5[base]")
F.append("[1:v]format=rgba,fade=t=in:st=3.0:d=0.5:alpha=1,fade=t=out:st=7.4:d=0.6:alpha=1[ttl]")
F.append("[base][ttl]overlay=0:0:enable='between(t,3.0,8.1)'[t1]")
F.append("[2:v]format=rgba,fade=t=in:st=0.3:d=0.5:alpha=1[bdg]")
F.append("[t1][bdg]overlay=0:0[t2]")
F.append(f"[3:v]format=rgba,fade=t=in:st={CARD_IN}:d=0.5:alpha=1[card]")
F.append(f"[t2][card]overlay=0:0:enable='between(t,{CARD_IN},128)'[t3]")
cur="t3"
for i,(s,e,txt) in enumerate(cues):
    if s>=CARD_IN: continue
    fn=f"g2/work/subs/s_{i:02d}.txt"; open(fn,"w",encoding="utf-8").write(txt)
    nxt=f"q{i}"
    F.append(f"[{cur}]drawtext=fontfile={FONT}:textfile={fn}:expansion=none:text_align=C:"
             f"fontcolor=white:fontsize=60:borderw=7:bordercolor=0xa01e1e:"
             f"shadowcolor=black@0.55:shadowx=3:shadowy=4:line_spacing=10:"
             f"x=(w-text_w)/2:y={SUBY}-text_h:enable='between(t,{s},{e})'[{nxt}]")
    cur=nxt
F[-1]=F[-1].rsplit("[",1)[0]+"[outv]"
open("g2/work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len([c for c in cues if c[0]<CARD_IN])} sottotitoli fedeli")
