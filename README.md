# Claude Memory Toolbox

[Italiano](#italiano) · [English](#english)

---

## Italiano

Una memoria piccola e verificabile per Claude Code: le soluzioni che hanno funzionato restano disponibili in tutti i tuoi progetti.

> Versione sperimentale 0.2. Il risparmio di token non è ancora stato misurato.

### A cosa serve

Ogni nuova sessione rischia di rifare analisi già fatte: stesso bug, stessi tentativi, stessi token. Il toolbox conserva **la soluzione, la prova che funziona e i tentativi falliti**, non i ragionamenti.

### Cosa contiene

| Parte | Cosa fa |
| :-- | :-- |
| Regole in `CLAUDE.md` | Caricano a ogni sessione l'indice e dicono quando aprire una scheda |
| `/checkpoint` | Aggiorna `STATE.md` e `DECISIONS.md` del progetto e, se merita, salva una ricetta globale |
| `/compact-toolbox` | Unisce doppioni e archivia l'obsoleto, solo su tua richiesta |
| `build_index.py` | Genera l'indice (una riga per ricetta) senza spendere token |
| `search.py` | Cerca ricette per parole chiave senza caricarle in contesto |

### Installazione

Servono Claude Code, Git e Python 3.8 o successivo.

```bash
git clone https://github.com/omnisp2025-max/claude-memory-toolbox.git
cd claude-memory-toolbox
python3 install.py
```

Poi riavvia Claude Code. Su Windows usa `python` al posto di `python3`, anche nei comandi scritti nelle skill.

L'installatore aggiunge un blocco delimitato al tuo `CLAUDE.md` (con copia di backup) e non tocca le ricette già salvate. Per aggiornare: `git pull` e di nuovo `python3 install.py`; le due skill del toolbox vengono sovrascritte.

### Come si usa

1. Lavora normalmente.
2. Dopo un bug non ovvio risolto, o a fine sessione, scrivi `/checkpoint`.
3. In una nuova sessione Claude vede l'indice e apre la scheda se il problema corrisponde.
4. Quando l'indice cresce, scrivi `/compact-toolbox`.

Una ricetta è `verificata` solo se la prova è stata eseguita; altrimenti è `candidata` e va controllata prima dell'uso.

### Privacy

Le ricette stanno in `~/.claude/toolbox/`, fuori da questo repository. Le skill chiedono di non salvare segreti, ma è un'istruzione, non una garanzia: rileggi le schede prima di condividerle.

### Limiti

- Claude può non richiamare o non salvare: le istruzioni non sono un obbligo tecnico.
- Non sostituisce test, CI e revisione del codice.
- Non sincronizza tra computer e non è visibile nella chat di claude.ai.

### Disinstallazione

Elimina il blocco `memory-toolbox` da `CLAUDE.md` e le cartelle `skills/checkpoint` e `skills/compact-toolbox`.

### Contribuire

Leggi [CONTRIBUTING.md](CONTRIBUTING.md). Il contributo più utile: gli stessi 5 compiti con e senza toolbox, con token (`/context`, `/cost`), tentativi e regressioni. Licenza [MIT](LICENSE).

---

## English

A small, verifiable memory for Claude Code: solutions that worked stay available across all your projects.

> Experimental version 0.2. Token savings have not been measured yet.
> Skills and injected rules are currently written in Italian. English translations are welcome.

### Why

Every new session risks repeating work already done: same bug, same attempts, same tokens. The toolbox keeps **the solution, the proof that it works and the failed attempts**, not the reasoning.

### What's inside

| Part | What it does |
| :-- | :-- |
| Rules in `CLAUDE.md` | Load the index every session and say when to open a recipe |
| `/checkpoint` | Updates the project's `STATE.md` and `DECISIONS.md` and, if worthwhile, saves a global recipe |
| `/compact-toolbox` | Merges duplicates and archives outdated recipes, only when you ask |
| `build_index.py` | Builds the index (one line per recipe) without spending tokens |
| `search.py` | Searches recipes by keywords without loading them into context |

### Install

Requires Claude Code, Git and Python 3.8 or later.

```bash
git clone https://github.com/omnisp2025-max/claude-memory-toolbox.git
cd claude-memory-toolbox
python3 install.py
```

Then restart Claude Code. On Windows use `python` instead of `python3`, including in the commands written inside the skills.

The installer adds a delimited block to your `CLAUDE.md` (after backing it up) and never touches saved recipes. To update, run `git pull` and `python3 install.py` again; the two toolbox skills are overwritten.

### Usage

1. Work as usual.
2. After solving a non-obvious bug, or at the end of a session, type `/checkpoint`.
3. In a new session Claude sees the index and opens the recipe if the problem matches.
4. When the index grows, type `/compact-toolbox`.

Recipe fields are in Italian: `sintomo` (symptom), `stack`, `stato` (status), `verifica` (check). A recipe is `verificata` (verified) only if the check was actually run; otherwise it is `candidata` (candidate) and must be checked before use.

### Privacy

Recipes live in `~/.claude/toolbox/`, outside this repository. The skills ask Claude not to store secrets, but that is an instruction, not a guarantee: review recipes before sharing them.

### Limitations

- Claude may fail to recall or save: instructions are not technically enforced.
- It does not replace tests, CI or code review.
- It does not sync across computers and is not visible in the claude.ai chat.

### Uninstall

Remove the `memory-toolbox` block from `CLAUDE.md` and the `skills/checkpoint` and `skills/compact-toolbox` folders.

### Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). The most useful contribution: the same 5 tasks with and without the toolbox, reporting tokens (`/context`, `/cost`), attempts and regressions. [MIT](LICENSE) license.
