import os
FONT="fonts/DMSerifDisplay.ttf"
SUBY=1640          # basso, sotto il volto (il volto sta sempre in alto)
# (start,end,testo\n) tempi SORGENTE (nessun taglio)
cues=[
 (0.0,2.4,"Ciao e benvenuta\nnella mia rubrica:"),
 (2.4,4.2,"«Il barattolo dell'Avvento»"),
 (4.2,7.0,"Oggi è il secondo giorno:\nestraiamo un bigliettino"),
 (7.0,10.9,"con un esercizio di pilates,\nma non troppo."),
 (11.0,15.4,"Può essere per la schiena,\nper tonificare,"),
 (15.5,18.0,"o anche per la respirazione:"),
 (18.0,20.8,"un esercizio che ti svolta\nla giornata."),
 (20.8,23.5,"Vediamo cosa c'è\nnel nostro barattolo."),
 (27.8,29.3,"Oh, ragazzi!"),
 (29.3,35.5,"Affondi in torsione:\nper i glutei e per le gambe."),
 (35.8,38.3,"Gli affondi in torsione\nsono finissimi."),
 (38.3,43.0,"Li uso soprattutto negli\nallenamenti per il lipedema."),
 (43.0,45.0,"Ma perché? Per la torsione."),
 (45.0,47.0,"Facciamo l'esercizio insieme."),
 (47.0,50.6,"Affondo in torsione."),
 (50.6,56.2,"Porto avanti la gamba destra,\ndietro la sinistra,"),
 (56.2,58.7,"e affondo tra le due gambe."),
 (58.7,60.3,"Cosa significa?"),
 (60.3,67.2,"Formare due angoli di 90 gradi:\nbusto-coscia, coscia-gamba."),
 (67.2,71.0,"Il piede dietro, tacco su,\nmi raccomando."),
 (71.3,75.7,"Affondo tra le gambe."),
 (75.7,78.0,"Evitiamo questo:"),
 (78.0,82.3,"questo non è un affondo,\nmi fa cadere."),
 (82.3,86.7,"Affondo tra le gambe\ne aggiungo la torsione."),
 (86.7,92.0,"Porto qui le due braccia,\nespiro e torno,"),
 (92.0,97.1,"espiro e torno, ancora,\ne ritorno."),
 (97.1,103.2,"Non deve mai mancare negli\nallenamenti contro la cellulite"),
 (103.2,106.7,"e per il lipedema."),
 (106.7,110.3,"Una condizione che conosco bene,\nperché ne sono affetta."),
 (110.3,116.0,"Se questi affondi ti sono piaciuti,\ninseriscili nel tuo workout."),
 (116.0,118.7,"Prova e fammi sapere\ncom'è andata."),
 (118.7,121.5,"E quale difficoltà hai trovato?"),
]
CARD_IN=121.5          # card "Seguimi qui" dal sign-off alla fine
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
print(f"{len([c for c in cues if c[0]<CARD_IN])} sottotitoli, card dal {CARD_IN}")
