import os
FONT="fonts/DMSerifDisplay.ttf"; SUBY=1640
cues=[
 (0.0,2.3,"Ciao e benvenuta\nall'interno della mia rubrica:"),
 (2.3,3.4,"il barattolo dell'Avvento."),
 (3.4,6.0,"Ogni giorno apriamo insieme\nquesto barattolo,"),
 (6.0,8.5,"all'interno del quale\nc'è un esercizio"),
 (8.5,11.0,"di Pilates Efficacile,\nma non troppo,"),
 (11.0,13.2,"che serve per\nrallegrarti la giornata"),
 (13.2,15.0,"e dirti che anche oggi\nti sei allenata."),
 (15.0,17.7,"Vediamo un po' cosa c'è\noggi nel barattolo."),
 (20.7,22.5,"Questo è bellissimo, ragazzi!"),
 (22.5,26.0,"Oggi è uscito un esercizio\nper il pavimento pelvico,"),
 (26.0,28.4,"apprezzato soprattutto"),
 (28.4,31.0,"da chi ha prolassi,\nda chi ha incontinenza,"),
 (31.0,33.3,"da chi soffre di diastasi."),
 (33.4,35.0,"Sono sicura che vi piacerà."),
 (35.0,36.1,"Si chiama «la freccia»."),
 (36.1,38.7,"Andiamo sul tappetino\nche te lo spiego."),
 (39.3,43.1,"Quindi siamo qua.\nIn questa posizione,"),
 (43.1,46.0,"porta le braccia\nun po' più avanti, giusto?"),
 (46.0,47.3,"Allunga il collo."),
 (47.5,52.1,"Espirando, le scapole si avvicinano,\nstendo le braccia"),
 (52.8,56.8,"e le allungo in avanti,\nattivo l'addome, non collasso."),
 (57.2,61.5,"Inspiro, torno indietro\ne porto le ginocchia a terra."),
 (62.1,62.9,"È chiaro?"),
 (63.4,64.7,"Allungo bene il collo,"),
 (66.4,68.2,"vai, espira."),
 (68.6,73.5,"Questo esercizio si chiama «freccia»\ned è fondamentale per le clienti,"),
 (73.5,78.3,"per far sì che percepiscano\nche parta dai dischi."),
 (78.5,81.0,"A me piace sempre inserirlo."),
 (81.0,85.0,"Prima di un pull down,\nmi piace come transizione,"),
 (85.0,89.5,"poi un side bend laterale."),
 (90.0,94.5,"È talmente versatile: può essere\nuna transizione per un push up,"),
 (94.5,97.7,"perché no?"),
 (97.7,99.9,"Insomma, un esercizio\nmolto versatile."),
]
os.makedirs("g4/work/subs",exist_ok=True)
F=[]
F.append("[0:v]eq=brightness=0.01:saturation=1.06,colorbalance=rm=0.04:bm=-0.05,vignette=PI/5[base]")
F.append("[1:v]format=rgba,fade=t=in:st=2.3:d=0.5:alpha=1,fade=t=out:st=6.7:d=0.6:alpha=1[ttl]")
F.append("[base][ttl]overlay=0:0:enable='between(t,2.3,7.4)'[t1]")
F.append("[2:v]format=rgba,fade=t=in:st=0.3:d=0.5:alpha=1[bdg]")
F.append("[t1][bdg]overlay=0:0[t2]")
cur="t2"
for i,(s,e,txt) in enumerate(cues):
    fn=f"g4/work/subs/s_{i:02d}.txt"; open(fn,"w",encoding="utf-8").write(txt)
    nxt=f"q{i}"
    F.append(f"[{cur}]drawtext=fontfile={FONT}:textfile={fn}:expansion=none:text_align=C:"
             f"fontcolor=white:fontsize=60:borderw=7:bordercolor=0xa01e1e:"
             f"shadowcolor=black@0.55:shadowx=3:shadowy=4:line_spacing=10:"
             f"x=(w-text_w)/2:y={SUBY}-text_h:enable='between(t,{s},{e})'[{nxt}]")
    cur=nxt
F[-1]=F[-1].rsplit("[",1)[0]+"[outv]"
open("g4/work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len(cues)} sottotitoli fedeli")
