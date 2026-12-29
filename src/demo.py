"""Démonstration : un PDF en entrée, les champs trouvés et leurs sources en sortie.

Usage : .venv\\Scripts\\python src\\demo.py chemin\\du\\fichier.pdf             (approche regex, quelques secondes)
        .venv\\Scripts\\python src\\demo.py chemin\\du\\fichier.pdf bm25        (ou embeddings, ou llm : environ 10 minutes)
"""
import sys
from pathlib import Path

import annotations as A
from decoupage import decouper
from evaluer import APPROCHES
from extraction import extraire_pages


def main(chemin, approche="regex"):
    if not chemin.is_file() or approche not in APPROCHES:
        sys.exit(f"Fichier introuvable ou approche inconnue. Approches : {', '.join(APPROCHES)}")
    pages = extraire_pages(chemin)
    passages = decouper(chemin.stem, pages)
    if not passages:
        sys.exit("Aucun texte dans ce PDF : il est sans doute scanné, et le projet ne fait pas d'OCR.")
    print(f"{chemin.name} : {len(pages)} pages, {len(passages)} passages, approche {approche}\n")
    for champ in A.CHAMPS:
        r = APPROCHES[approche](champ, passages)
        if r is None:
            print(f"{champ:<20} non trouvé\n", flush=True)
            continue
        citation = r["passage"] if len(r["passage"]) <= 300 else r["passage"][:300] + "..."
        print(f"{champ:<20} {r['valeur']}\n{'':<20} source   : {r['article']}, page {r['page']}\n"
              f"{'':<20} citation : « {citation} »\n", flush=True)
    print("À vérifier dans le passage cité : ce prototype peut se tromper.")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) not in (2, 3):
        sys.exit(__doc__)
    main(Path(sys.argv[1]), *sys.argv[2:])
