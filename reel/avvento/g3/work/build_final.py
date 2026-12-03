import os
FONT="fonts/DMSerifDisplay.ttf"
SUBY=1640
# (start,end,testo) tempi SORGENTE, verbatim con correzioni
cues=[
 (0.0,2.3,"Ciao e benvenuta\nall'interno della mia rubrica:"),
 (2.3,4.3,"il barattolo dell'Avvento."),
 (4.3,7.0,"Apriamo insieme ogni giorno\nquesto barattolo,"),
 (7.0,8.8,"E all'interno\nc'è un esercizio"),
 (8.8,11.8,"di Pilates Efficacile,\nma non troppo,"),
 (11.8,13.9,"che serve per\nun obiettivo specifico,"),
 (13.9,14.8,"così lo puoi fare\ninsieme a me."),
 (14.8,18.2,"Andiamo a vedere oggi\ncosa c'è nel barattolo."),
 (24.6,26.5,"Giorno 3: mountain climber!"),
 (26.5,30.2,"Un esercizio fantastico\nper il tuo core."),
 (30.2,33.8,"Lo puoi fare anche\nse hai la diastasi,"),
 (33.8,37.8,"anche se hai problemi\ndi schiena,"),
 (37.8,40.0,"o con delle variazioni se hai\nproblemi a braccia e spalle."),
 (40.0,41.1,"Insomma, niente scuse!"),
 (41.1,43.0,"Andiamo a fare\nil mountain climber,"),
 (43.0,44.2,"non temere: te lo spiego."),
 (44.2,47.6,"Per questo esercizio\nsiamo in plank."),
 (47.6,52.6,"Allunga la gamba destra,\nallunga la gamba sinistra,"),
 (52.6,57.8,"spingi indietro i talloni,\navvita due lampadine"),
 (57.8,59.7,"e stringi bene\ndietro le due ascelle."),
 (59.7,64.6,"Espirando, porta il ginocchio\ntra i gomiti e torna indietro."),
 (67.8,70.7,"L'errore più comune\nè questo."),
 (70.7,73.5,"Attenzione: non alzare\nil sedere,"),
 (73.5,77.0,"perché se alzi il sedere\nnon senti l'esercizio"),
 (77.3,80.0,"dove deve, cioè sul core."),
 (80.0,83.8,"Ricordati di mantenere\nla massima distanza"),
 (83.8,87.0,"tra lo sterno\ne la sinfisi pubica."),
 (87.0,90.0,"Questo ti aiuta a tenere\nl'addome disteso"),
 (90.0,93.3,"e a sentire l'esercizio\nnella sua totalità."),
 (96.2,97.8,"Oh, eccoci qua!"),
 (98.0,100.5,"Se ti è piaciuto\nquesto esercizio,"),
 (100.5,102.0,"scopriremo domani\ncosa ci sarà nel barattolo."),
]
CARD_IN=102.0
os.makedirs("g3/work/subs",exist_ok=True)
F=[]
F.append("[0:v]eq=brightness=0.01:saturation=1.06,colorbalance=rm=0.04:bm=-0.05,vignette=PI/5[base]")
F.append("[1:v]format=rgba,fade=t=in:st=3.0:d=0.5:alpha=1,fade=t=out:st=7.4:d=0.6:alpha=1[ttl]")
F.append("[base][ttl]overlay=0:0:enable='between(t,3.0,8.1)'[t1]")
F.append("[2:v]format=rgba,fade=t=in:st=0.3:d=0.5:alpha=1[bdg]")
F.append("[t1][bdg]overlay=0:0[t2]")
F.append(f"[3:v]format=rgba,fade=t=in:st={CARD_IN}:d=0.5:alpha=1[card]")
F.append(f"[t2][card]overlay=0:0:enable='between(t,{CARD_IN},111)'[t3]")
cur="t3"
for i,(s,e,txt) in enumerate(cues):
    if s>=CARD_IN: continue
    fn=f"g3/work/subs/s_{i:02d}.txt"; open(fn,"w",encoding="utf-8").write(txt)
    nxt=f"q{i}"
    F.append(f"[{cur}]drawtext=fontfile={FONT}:textfile={fn}:expansion=none:text_align=C:"
             f"fontcolor=white:fontsize=60:borderw=7:bordercolor=0xa01e1e:"
             f"shadowcolor=black@0.55:shadowx=3:shadowy=4:line_spacing=10:"
             f"x=(w-text_w)/2:y={SUBY}-text_h:enable='between(t,{s},{e})'[{nxt}]")
    cur=nxt
F[-1]=F[-1].rsplit("[",1)[0]+"[outv]"
open("g3/work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len([c for c in cues if c[0]<CARD_IN])} sottotitoli fedeli")
