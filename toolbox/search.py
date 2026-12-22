#!/usr/bin/env python3
"""Cerca ricette per parole chiave. Nessuna chiamata al modello, zero token di indice."""
import sys
from pathlib import Path

from build_index import intestazione

ROOT = Path(__file__).resolve().parent


def cerca(query, root=ROOT, limite=5):
    termini = [t.lower() for t in query.split() if t]
    risultati = []
    for file in sorted((root / "recipes").glob("*.md")):
        testo = file.read_text(encoding="utf-8")
        campi = intestazione(testo) or {}
        punti = sum(
            3 * (t in campi.get("sintomo", "").lower())
            + 2 * (t in campi.get("stack", "").lower())
            + 1 * (t in testo.lower())
            for t in termini
        )
        if punti:
            risultati.append((punti, file.name, campi.get("sintomo", ""), campi.get("stato", "?")))
    risultati.sort(reverse=True)
    return risultati[:limite]


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit('Uso: python search.py "parole chiave"')
    righe = cerca(" ".join(sys.argv[1:]))
    if not righe:
        print("Nessuna ricetta trovata.")
    for _, nome, sintomo, stato in righe:
        print(f"{nome} [{stato}] {sintomo}")
