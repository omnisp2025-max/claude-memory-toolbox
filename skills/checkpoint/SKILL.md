---
name: checkpoint
description: Salva ciò che vale la pena ricordare. Usala dopo aver risolto e verificato un bug non ovvio, dopo una decisione di architettura, a una milestone o quando l'utente chiude la sessione. Non usarla per typo, fix banali o semplici domande.
---

# checkpoint

## 1. Stato del progetto

Nella radice del progetto aggiorna questi file. Se mancano, creali dai modelli in `templates/` di questa skill.

- `STATE.md`: riscrivilo, non accodare. Massimo 30 righe.
- `DECISIONS.md`: aggiungi solo scelte vincolanti, con motivo e alternative scartate. Se una decisione ne sostituisce un'altra, segna la vecchia come "sostituita da DEC-NN".

## 2. Ricetta globale (solo se merita)

Salvala solo se valgono almeno 2 condizioni:

- ha richiesto più tentativi o un'analisi della causa;
- ha evitato di rompere qualcosa che funzionava;
- serve anche in altri progetti.

La cartella `toolbox/` si trova nella directory di configurazione di Claude (di norma `~/.claude`).
Prima cerca un doppione in `toolbox/INDEX.md` o con `python3 "$HOME/.claude/toolbox/search.py" "parole del sintomo"`. Se esiste, aggiorna quella scheda.
Altrimenti crea `toolbox/recipes/<nome-descrittivo>.md` seguendo `templates/RICETTA.md`.

- `stato: verificata` solo se in questa sessione hai **eseguito** la verifica e l'hai vista passare. In ogni altro caso `candidata`.
- Scrivi soluzione, prova e tentativi falliti. Niente trascrizioni, ragionamenti o log.
- Mai password, token, chiavi, dati personali, nomi di clienti o URL privati.

## 3. Indice

Dopo aver toccato una ricetta esegui `python3 "$HOME/.claude/toolbox/build_index.py"`.
Su Windows usa `python` al posto di `python3`; in cmd.exe usa `%USERPROFILE%` al posto di `$HOME`.
Non modificare `INDEX.md` a mano.

## Alla fine

Di' in una o due righe cosa hai salvato, così l'utente può correggerlo.
