---
name: compact-toolbox
description: Riordina la cassetta degli attrezzi globale unendo doppioni e archiviando ricette superate.
disable-model-invocation: true
---

# compact-toolbox

Lavora su `toolbox/` nella directory di configurazione di Claude (di norma `~/.claude`).

1. Leggi `INDEX.md`, poi apri solo le schede che sembrano doppie o superate.
2. Prima di modificare, mostra all'utente l'elenco di ciò che vuoi unire o archiviare e attendi il suo sì.
3. Unisci le schede con stesso sintomo e stessa causa, tenendo la verifica più forte.
4. Sposta le superate in `recipes/archive/`, aggiungendo in fondo il motivo. Non cancellare nulla.
5. Esegui `python3 "$HOME/.claude/toolbox/build_index.py"` (su Windows: `python`; in cmd.exe `%USERPROFILE%` al posto di `$HOME`).

Se l'indice supera 50 righe, proponi quali ricette archiviare: viene caricato in ogni sessione.
