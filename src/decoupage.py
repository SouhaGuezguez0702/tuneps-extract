"""Étape 2 : découper le texte en passages, un par article et par page.

Entrée : data/pages/docXX.json
Sorties : data/passages/docXX.json (pour les scripts)
          data/passages/docXX.txt  (le même contenu, facile à lire et à copier)
Usage  : .venv\\Scripts\\python src\\decoupage.py
"""
import json
import re
from collections import Counter
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
PAGES = RACINE / "data" / "pages"
PASSAGES = RACINE / "data" / "passages"

# « ARTICLE 12 : PENALITES », « Article N° 5 : ... », mais pas « Article 13 du décret »
ARTICLE = re.compile(r"(?:ARTICLE|Article)\s*(?:[Nn]\s*°\s*)?(\d+)\b(?!\s*(?:du|de la|de l|des|ci-)\b)\s*[:.\-–]?\s*(.*)")
ANNEXE = re.compile(r"annexe\s*(?:n\s*°\s*)?(\d+)\b", re.I)
ANNEXES = re.compile(r"annexes\b", re.I)
# La ligne entière doit être le titre : on évite ainsi le sommaire et les phrases.
CAHIER = re.compile(r"cahier des (conditions d.appels? d.offres?|clauses administratives|clauses techniques)"
                    r"(?: particuli[èe]res)?\s*(?:\(.*\))?", re.I)
SIGLES = {"con": "CCAO", "clauses a": "CCAP", "clauses t": "CCTP"}
LIGNES_HAUT_DE_PAGE = 5  # une annexe commence en haut d'une page


def lire_titre(ligne, rang, partie):
    """Renvoie (partie, article, titre) si la ligne est un titre, sinon None."""
    if m := CAHIER.fullmatch(ligne):
        debut = m.group(1).lower()
        return next(s for d, s in SIGLES.items() if debut.startswith(d)), "", ""
    if rang < LIGNES_HAUT_DE_PAGE:
        if m := ANNEXE.match(ligne):
            return f"Annexe {int(m.group(1))}", "", ""
        if ANNEXES.match(ligne):
            return "Annexes", "", ""
    if m := ARTICLE.match(ligne):
        return partie, m.group(1).lstrip("0"), m.group(2)
    return None


def retirer_entetes(pages):
    """Retire les en-têtes et pieds de page : lignes de bord répétées sur 30 % des pages ou plus."""
    def forme(ligne):  # « Page 4 » et « Page 5 » ont la même forme
        return re.sub(r"[\d\s]", "", ligne)

    par_page = [page["texte"].splitlines() for page in pages]
    compte = Counter(f for lignes in par_page for f in {forme(x) for x in lignes[:2] + lignes[-2:]})
    repetees = {f for f, n in compte.items() if n >= max(3, 0.3 * len(pages))}
    return [[x for i, x in enumerate(lignes)
             if not (forme(x) in repetees and (i < 2 or i >= len(lignes) - 2))]
            for lignes in par_page]


def decouper(document, pages):
    passages = []
    partie, article, titre = "", "", ""
    for page, lignes_page in zip(pages, retirer_entetes(pages)):
        lignes = []

        def fermer():
            """Enregistre les lignes accumulées comme un passage."""
            if lignes:
                nom = " ".join(x for x in (partie, f"art. {article}" if article else "") if x)
                passages.append({"id": f"{document}_{len(passages) + 1:03d}", "document": document,
                                 "page": page["page"], "article": nom or "-", "titre": titre,
                                 "texte": "\n".join(lignes)})

        for rang, ligne in enumerate(lignes_page):
            nouveau = lire_titre(ligne, rang, partie)
            if nouveau:
                fermer()
                lignes = []
                partie, article, titre = nouveau
            lignes.append(ligne)
        fermer()  # fin de page : l'article continue, mais dans un nouveau passage
    return passages


def main():
    PASSAGES.mkdir(parents=True, exist_ok=True)
    for chemin in sorted(PAGES.glob("*.json")):
        document = chemin.stem
        passages = decouper(document, json.loads(chemin.read_text(encoding="utf-8")))
        (PASSAGES / f"{document}.json").write_text(
            json.dumps(passages, ensure_ascii=False, indent=1), encoding="utf-8")
        (PASSAGES / f"{document}.txt").write_text(
            "\n\n".join(f"=== {p['document']} | page {p['page']} | {p['article']} ===\n{p['texte']}"
                        for p in passages), encoding="utf-8")
        articles = {p["article"] for p in passages if "art." in p["article"]}
        print(f"{document} : {len(passages)} passages, {len(articles)} articles différents")


if __name__ == "__main__":
    main()
