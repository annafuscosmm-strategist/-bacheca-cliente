import os
FONT="fonts/DMSerifDisplay.ttf"; SUBY=1640
# tempi sulla timeline TAGLIATA (demo spostato di -9.6; tolte 58.8-66.5; fine a 93.3)
cues=[
 (0.0,2.5,"Ciao, benvenuta\nall'interno della mia rubrica:"),
 (2.5,4.7,"il barattolo dell'Avvento."),
 (4.7,7.2,"Ogni giorno, fino al 24 dicembre,\napriamo insieme questo barattolo"),
 (7.2,12.5,"e vediamo un po' che esercizio\nci sarà all'interno."),
 (12.5,15.5,"Un esercizio di Pilates Efficacile,\nma non troppo."),
 (15.5,20.0,"Un esercizio specifico\nper un obiettivo che puoi avere."),
 (20.0,23.7,"Abbiamo già visto esercizi\nper il mal di schiena,"),
 (23.7,26.7,"per i glutei\ne per il pavimento pelvico."),
 (26.8,30.9,"Vediamo oggi cosa nasconde\nil nostro barattolino."),
 (36.3,39.3,"Oh, ragazzi!\nÈ uscita la gru spiaggiata!"),
 (39.3,45.2,"La gru spiaggiata è l'esercizio\npreferito della mia allieva,"),
 (45.2,49.2,"che ha una cosa (non è una parolaccia)\nche si chiama lombocruralgia:"),
 (49.2,51.2,"l'infiammazione\ndel nervo crurale."),
 (51.2,55.2,"Questo esercizio\nle dà tantissimo sollievo."),
 (55.2,57.3,"Ti dirò di più: ti fa bene\nanche se hai la sciatica."),
 (57.4,58.6,"Andiamo a vederlo insieme."),
 (58.6,63.9,"Allora, piega la gamba destra\ne porta il piede"),
 (63.9,68.6,"nell'incavo del ginocchio sinistro,\ne cerca di alzare"),
 (68.6,74.4,"il ginocchio sinistro. È l'esercizio\ndell'«anguilla spiaggiata»,"),
 (74.4,78.4,"perché a un certo punto\nfacciamo così,"),
 (78.4,81.8,"perché questo ginocchio,\nte lo ricordi, sta cedendo."),
 (81.8,84.5,"Può essere che il ginocchio\nnon si muova,"),
 (85.0,87.7,"però devo mandare comunque\nlo stimolo."),
 (87.7,90.4,"Anche se il ginocchio\nnon ne vuole sapere,"),
 (90.4,92.2,"ci devo provare a tirare su."),
 (92.4,93.3,"Ok?"),
]
os.makedirs("g5/work/subs",exist_ok=True)
F=[]
F.append("[0:v]eq=brightness=0.01:saturation=1.06,colorbalance=rm=0.04:bm=-0.05,vignette=PI/5[base]")
F.append("[1:v]format=rgba,fade=t=in:st=2.0:d=0.5:alpha=1,fade=t=out:st=6.9:d=0.6:alpha=1[ttl]")
F.append("[base][ttl]overlay=0:0:enable='between(t,2.0,7.6)'[t1]")
F.append("[2:v]format=rgba,fade=t=in:st=0.3:d=0.5:alpha=1[bdg]")
F.append("[t1][bdg]overlay=0:0[t2]")
cur="t2"
for i,(s,e,txt) in enumerate(cues):
    fn=f"g5/work/subs/s_{i:02d}.txt"; open(fn,"w",encoding="utf-8").write(txt)
    nxt=f"q{i}"
    F.append(f"[{cur}]drawtext=fontfile={FONT}:textfile={fn}:expansion=none:text_align=C:"
             f"fontcolor=white:fontsize=60:borderw=7:bordercolor=0xa01e1e:"
             f"shadowcolor=black@0.55:shadowx=3:shadowy=4:line_spacing=10:"
             f"x=(w-text_w)/2:y={SUBY}-text_h:enable='between(t,{s},{e})'[{nxt}]")
    cur=nxt
F[-1]=F[-1].rsplit("[",1)[0]+"[outv]"
open("g5/work/final.txt","w").write(";\n".join(F)+"\n")
print(f"{len(cues)} sottotitoli (versione tagliata, fine {cues[-1][1]}s)")
