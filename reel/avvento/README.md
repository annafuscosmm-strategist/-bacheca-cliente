# Avvento — "Il barattolo dell'Avvento" (Giorno 1)

Edit natalizio di un video verticale (720×1280) in cui la cliente estrae
l'esercizio del giorno (shoulder bridge per i glutei) e lo spiega/dimostra.

## Cosa fa l'edit
- **Taglio ripetizione**: rimossa la seconda "un esercizio per i glutei" (source 31.4–36.1).
- **Allineamento luci**: color-match tra le 3 scene (primo piano caldo, tappetino, finale più scuro).
- **Micro-zoom** nel primo piano (zoompan lento su C1).
- **Ritocco pelle leggero** sui primi piani (bilateral blend ~40%).
- **Stile natalizio**: grade caldo + vignette, titolo "Il barattolo dell'Avvento",
  badge "Giorno 1", sottotitoli bianco con bordo rosso. (Niente neve.)
- **Sottotitoli** italiani, righe strette (margini di sicurezza) e mai sul volto.

## File
- `work/pass1.txt` — filtro: taglio già fatto in `work/cut.mp4`; qui allineamento luci + micro-zoom + pelle (→ `work/graded.mp4`).
- `work/gen_assets.py` — genera titolo (`assets/title.png`), badge (`assets/badge.png`) e la neve (non usata).
- `work/build_final.py` — genera `work/final.txt` (grade + titolo + badge + sottotitoli).
- `work/subs/` — testi dei sottotitoli (ri-sincronizzati dopo il taglio).

## Rigenerare
Rimettere il sorgente in `reel/_sorgenti_dl/avvento.mp4`, ricreare `work/cut.mp4`
(concat 0.6–31.4 + 36.1–fine), poi `work/graded.mp4` con `pass1.txt`, poi
`python3 work/build_final.py` e il render finale con `work/final.txt`.
