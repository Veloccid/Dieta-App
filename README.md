# Velocci Food Program

App del menu settimanale: https://veloccid.github.io/Dieta-App/

## Aggiungere una settimana
1. Crea `settimane/AAAA-MM-GG.json` (data del lunedì), con gli stessi campi dell'ultima settimana presente.
2. Usa solo gli alimenti di `alimenti.py`: lì ci sono valori nutrizionali e tetti per pasto.
3. `python3 build.py` esegue i controlli (porzioni, proteine, calorie, legumi, uova, parole vietate).
4. `python3 build.py AAAA-MM-GG.N` scrive `index.html` e i PDF. La versione deve cambiare a ogni pubblicazione: è quella che fa accendere il tasto AGGIORNA.
5. Commit e push su `main`: il sito si aggiorna da solo in 1-2 minuti.

`index.html` è generato: la grafica si modifica in `src/app.html`. Il repo è pubblico: niente peso o dati personali qui dentro.
Campi `tipo`: riposo, facile, qualita, doppio, lungo. Servono Python e Playwright con Chromium.

## Gusti
Niente gallette di riso, mai: non gli piacciono. Al loro posto pane bianco a lievito madre (60 g ogni 5 gallette), fino a 160 g al giorno, 180 nei giorni di lungo, distribuito in più pasti.

## Eventi
`eventi.json` elenca pasti fuori e imprevisti già noti. Un pasto fuori diventa un pasto con `libera: true` e `stima` [kcal, proteine, carboidrati]. Quel giorno niente deficit, e nei giorni dopo niente compensazioni.
