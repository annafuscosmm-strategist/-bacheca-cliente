import os
FONT="fonts/DMSerifDisplay.ttf"
# (start, end, testo con \n per righe corte) -- niente neve, righe strette
cues=[
 (0.2,4.6,"Ah, bellissimo!\nUn esercizio per i glutei."),
 (4.7,6.6,"Ciao e benvenuta\nnella mia rubrica:"),
 (6.6,8.7,"«Il barattolo\ndell'Avvento»"),
 (8.7,10.4,"Invece del\nclassico calendario,"),
 (10.4,13.2,"Ogni giorno estraiamo\nun bigliettino\nda questo barattolo,"),
 (13.2,17.2,"con un esercizio di pilates,\nma non troppo,"),
 (17.2,20.0,"per allenarci insieme."),
 (20.0,24.8,"L'esercizio te lo spiego,\ncosì puoi rifarlo a casa."),
 (24.8,27.8,"Apriamo il barattolo"),
 (27.8,30.8,"e vediamo\nil primo esercizio."),
 (30.8,35.0,"Lo shoulder bridge,\ncon una variazione speciale!"),
 (35.0,37.6,"Andiamolo a vedere subito."),
 (37.6,42.5,"Distesi, braccia\nlungo il corpo,\ngambe piegate e parallele."),
 (42.5,45.6,"Espirando, spingiamo\nle ginocchia in avanti,"),
 (45.6,48.4,"spingiamo le braccia\na terra,"),
 (48.4,52.3,"e saliamo\nin posizione di ponte."),
 (52.4,56.0,"Ginocchio, anca e spalla\nsono allineati."),
 (56.0,59.2,"Non caricare troppo\nla cervicale:"),
 (59.2,63.5,"senti lo sterno scivolare\nin basso e in avanti,"),
 (63.5,66.9,"e il pube\nsalire verso l'alto."),
 (66.9,70.7,"Così attivi\ncorrettamente i glutei."),
 (70.7,74.2,"Porta in alto\nla gamba e il braccio."),
 (74.5,77.4,"Braccio indietro,\ngamba avanti:"),
 (77.4,80.3,"piede a martello,\npiede a punta."),
 (80.3,83.5,"Un bel lavoro\nsulla caviglia,"),
 (83.5,86.7,"e anche sull'equilibrio."),
 (87.5,89.6,"Ti aspetto domani\nsul mio profilo,"),
 (89.6,91.5,"per riaprire il barattolo,"),
 (91.5,94.0,"e scoprire\ni prossimi esercizi."),
 (94.0,96.2,"Oggi per i glutei,\ndomani chissà!"),
 (96.2,96.75,"Ciao!"),
]
os.makedirs("work/subs",exist_ok=True)
F=[]
# grade festivo + vignette (NIENTE neve)
F.append("[0:v]eq=brightness=0.01:saturation=1.06,colorbalance=rm=0.04:bm=-0.05,vignette=PI/5[base]")
# titolo solo intro (input 1, loop), badge persistente (input 2, loop)
F.append("[1:v]format=rgba,fade=t=in:st=7.0:d=0.5:alpha=1,fade=t=out:st=11.4:d=0.6:alpha=1[ttl]")
F.append("[base][ttl]overlay=0:0:enable='between(t,7.0,12.1)'[t1]")
F.append("[2:v]format=rgba,fade=t=in:st=0.3:d=0.5:alpha=1[bdg]")
F.append("[t1][bdg]overlay=0:0[t2]")
F.append("[3:v]format=rgba,fade=t=in:st=88.3:d=0.5:alpha=1[card]")
F.append("[t2][card]overlay=0:0:enable='between(t,88.3,97)'[t3]")
cur="t3"
for i,(s,e,txt) in enumerate(cues):
    if s>=87.5: continue  # outro nascosto durante la card 'Seguimi qui'
    fn=f"work/subs/s_{i:02d}.txt"; open(fn,"w",encoding="utf-8").write(txt)
    nxt=f"q{i}"
    ybot = 560 if (37.6<=s<87.5) else 1120
    F.append(f"[{cur}]drawtext=fontfile={FONT}:textfile={fn}:expansion=none:text_align=C:"
             f"fontcolor=white:fontsize=40:borderw=5:bordercolor=0xa01e1e:"
             f"shadowcolor=black@0.55:shadowx=2:shadowy=3:line_spacing=8:"
             f"x=(w-text_w)/2:y={ybot}-text_h:enable='between(t,{s},{e})'[{nxt}]")
    cur=nxt
F[-1]=F[-1].rsplit("[",1)[0]+"[outv]"
open("work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len(cues)} sottotitoli stretti, niente neve, titolo+badge con loop")
