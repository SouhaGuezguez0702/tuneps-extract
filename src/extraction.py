"""Étape 1 : lire chaque PDF et enregistrer son texte page par page.

Entrée : data/raw/docXX_*.pdf
Sortie : data/pages/docXX.json, une liste de {"page": 5, "texte": "..."}
Usage  : .venv\\Scripts\\python src\\extraction.py
"""
import json
import re
from pathlib import Path

import pymupdf

RACINE = Path(__file__).resolve().parent.parent
PDF = RACINE / "data" / "raw"
PAGES = RACINE / "data" / "pages"
SEUIL_PAGE_VIDE = 50  # moins de 50 caractères : page sans doute scannée ou vide


def nettoyer(texte):
    """Réduit les longs espaces et supprime les lignes vides, sans changer les mots."""
    lignes = [re.sub(r"\s+", " ", ligne).strip() for ligne in texte.splitlines()]
    return "\n".join(ligne for ligne in lignes if ligne)


def extraire_pages(chemin_pdf):
    """Numéro de page = rang dans le PDF (la première page est 1)."""
    with pymupdf.open(chemin_pdf) as pdf:
        # sort=True : lecture de haut en bas, de gauche à droite.
        # Dans un tableau, le libellé et sa valeur restent sur la même ligne.
        return [{"page": numero, "texte": nettoyer(page.get_text(sort=True))}
                for numero, page in enumerate(pdf, start=1)]


def main():
    PAGES.mkdir(parents=True, exist_ok=True)
    for chemin in sorted(PDF.glob("*.pdf")):
        document = chemin.name.split("_")[0]  # doc01_innorpi_2025.pdf -> doc01
        pages = extraire_pages(chemin)
        sortie = PAGES / f"{document}.json"
        sortie.write_text(json.dumps(pages, ensure_ascii=False, indent=1), encoding="utf-8")
        # On affiche des comptes, jamais le texte : certains documents servent au test.
        vides = [p["page"] for p in pages if len(p["texte"]) < SEUIL_PAGE_VIDE]
        total = sum(len(p["texte"]) for p in pages)
        print(f"{document} : {len(pages)} pages, {total} caractères, pages presque vides : {vides or 'aucune'}")


if __name__ == "__main__":
    main()
