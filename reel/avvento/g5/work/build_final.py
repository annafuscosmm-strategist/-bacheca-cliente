import os
FONT="fonts/DMSerifDisplay.ttf"; SUBY=1640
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
 (58.8,62.9,"Capisci che ti fa bene anche\nse soffri di lombosciatalgia."),
 (62.9,66.5,"È interessato non solo il nervo\ncrurale, ma anche lo sciatico."),
 (66.6,67.9,"Andiamo a vedere insieme.\nPrendi un tappetino."),
 (68.2,73.5,"Allora, piega la gamba destra\ne porta il piede"),
 (73.5,78.2,"nell'incavo del ginocchio sinistro,\ne cerca di alzare"),
 (78.2,84.0,"il ginocchio sinistro. È l'esercizio\ndell'«anguilla spiaggiata»,"),
 (84.0,88.0,"perché a un certo punto\nfacciamo così,"),
 (88.0,91.4,"perché questo ginocchio,\nte lo ricordi, sta cedendo."),
 (91.4,94.1,"Può essere che il ginocchio\nnon si muova,"),
 (94.6,97.3,"però devo mandare comunque\nlo stimolo."),
 (97.3,100.0,"Anche se il ginocchio\nnon ne vuole sapere,"),
 (100.0,101.8,"ci devo provare a tirare su."),
 (102.0,102.9,"Ok?"),
 (103.1,108.2,"Quindi provo e torno giù,\nporto le braccia dietro"),
 (108.2,110.9,"e tengo il mento a terra,"),
 (110.9,115.0,"e ci riprovo.\nQuindi ci riproviamo."),
 (115.6,117.8,"È più difficile!"),
 (120.9,123.6,"Anche se non ci riesco,\nci devo provare."),
 (123.9,126.4,"Facciamo dall'altra parte."),
 (126.4,128.6,"Quindi piego l'altra gamba."),
 (128.9,133.2,"La fronte, il mento sulle mani.\nLa fronte, il mento."),
 (133.2,135.8,"E provo ad alzare\nla mia gamba,"),
 (135.8,138.3,"il mio ginocchio destro."),
 (139.6,141.3,"Respira e prova."),
 (141.6,145.6,"Porto le mani dietro,\nmento a terra."),
 (146.1,147.5,"E andiamo!"),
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
print(f"{len(cues)} sottotitoli fedeli")
