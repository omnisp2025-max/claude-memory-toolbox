#!/usr/bin/env python3
"""Rigenera INDEX.md dalle intestazioni delle ricette. Nessuna dipendenza."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MAX_RIGHE = 50


def intestazione(testo):
    """Legge le coppie 'chiave: valore' tra le prime due righe '---'."""
    righe = testo.lstrip("\ufeff").splitlines()
    if not righe or righe[0].strip() != "---":
        return None
    campi = {}
    for riga in righe[1:]:
        if riga.strip() == "---":
            return campi
        chiave, separatore, valore = riga.partition(":")
        if separatore:
            campi[chiave.strip()] = valore.strip().strip("\"'")
    return None


def cella(valore):
    return " ".join(valore.split()).replace("|", "/")[:100]


def genera(root=ROOT):
    righe, scartate = [], []
    for file in sorted((root / "recipes").glob("*.md")):
        campi = intestazione(file.read_text(encoding="utf-8"))
        if not campi or not campi.get("sintomo"):
            scartate.append(file.name)
            continue
        valori = [campi.get(k, "") for k in ("sintomo", "stack", "stato")]
        righe.append("| " + " | ".join(map(cella, valori + [file.name])) + " |")

    testo = [
        "# Indice della cassetta degli attrezzi",
        "",
        f"Schede in `{(root / 'recipes').as_posix()}`. File generato: non modificarlo.",
        "",
        "| Sintomo | Stack | Stato | File |",
        "| :-- | :-- | :-- | :-- |",
        *righe,
        "",
        f"Totale: {len(righe)} schede. Nessuna riga pertinente? Cerca con `search.py \"sintomo\"` in questa cartella.",
    ]
    (root / "INDEX.md").write_text("\n".join(testo) + "\n", encoding="utf-8")
    return len(righe), scartate


if __name__ == "__main__":
    totale, scartate = genera()
    print(f"Indice aggiornato: {totale} ricette.")
    for nome in scartate:
        print(f"ATTENZIONE: {nome} ignorata (manca l'intestazione o il sintomo).")
    if totale > MAX_RIGHE:
        print(f"ATTENZIONE: oltre {MAX_RIGHE} ricette, esegui /compact-toolbox.")
