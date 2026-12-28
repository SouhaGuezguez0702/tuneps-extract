"""Lancer les approches 1 (regex) et 2 (BM25 + règles) et les noter sur les documents de réglage.

Entrées : data/passages/docXX.json, annotations/annotations.csv
Sortie  : data/resultats/reglage.csv (chaque prédiction, sa source, juste ou non)
Usage   : .venv\\Scripts\\python src\\evaluer.py
"""
import csv
import json

import annotations as A
from normalisation import normaliser
from recherche import REQUETES, classer_bm25
from regles import appliquer

PASSAGES = A.RACINE / "data" / "passages"
RESULTATS = A.RACINE / "data" / "resultats"
TOP_K = 5  # nombre de passages lus par les règles dans l'approche 2


def extraire(champ, passages):
    """Applique la règle passage après passage et garde la première réponse, avec sa source."""
    for p in passages:
        if reponse := appliquer(champ, p["texte"]):
            valeur, extrait = reponse
            if A.passage_dans_page(extrait, p["texte"]):  # pas de citation, pas de réponse
                return {"valeur": " ".join(valeur.split()), "article": p["article"],
                        "page": p["page"], "passage": " ".join(extrait.split())}
    return None


def approche_bm25(champ, passages):
    """Les règles ne lisent que les TOP_K passages les mieux classés."""
    retenus = classer_bm25(REQUETES[champ], passages)[:TOP_K]
    if champ.startswith("spec_") or champ == "garantie":
        # Définition : le PREMIER ordinateur du document, donc lecture dans l'ordre du document
        retenus.sort(key=passages.index)
    return extraire(champ, retenus)


APPROCHES = {"regex": extraire, "bm25": approche_bm25}  # regex : tout le document, dans l'ordre


def juste(ligne, prediction):
    if ligne["statut"] != "présent" or not prediction:
        return False
    attendu = normaliser(ligne["champ"], ligne["valeur"])
    return attendu is not None and attendu == normaliser(ligne["champ"], prediction["valeur"])


def meme_page(ligne, prediction):
    """Critère strict : valeur juste ET citée à la page annotée (évite le bon chiffre du mauvais appareil)."""
    return juste(ligne, prediction) and str(prediction["page"]) == ligne["page"]


def scores(resultats, critere=juste):
    """resultats : liste de (ligne annotée, prédiction ou None)"""
    justes = sum(critere(l, p) for l, p in resultats)
    donnees = sum(p is not None for _, p in resultats)
    attendues = sum(l["statut"] == "présent" for l, _ in resultats)
    precision = justes / donnees if donnees else 0
    rappel = justes / attendues if attendues else 0
    f1 = 2 * precision * rappel / (precision + rappel) if justes else 0
    return justes, donnees, attendues, precision, rappel, f1


def rang_du_bon_passage(ligne, classement):
    """Rang (1 = premier) du passage annoté par Souha dans le classement, ou None."""
    morceau = A.simplifier(ligne["passage"].split("[...]")[0])
    for rang, p in enumerate(classement, start=1):
        if str(p["page"]) == ligne["page"] and morceau in A.simplifier(p["texte"]):
            return rang


def main(documents=A.REGLAGE):
    lignes = [l for l in A.lire() if l["document"] in documents]
    passages = {d: json.loads((PASSAGES / f"{d}.json").read_text(encoding="utf-8")) for d in documents}
    for l in lignes:  # une annotation illisible pour la normalisation fausserait les scores
        if l["statut"] == "présent" and normaliser(l["champ"], l["valeur"]) is None:
            print("Annotation non normalisable :", l["document"], l["champ"])

    tout = {nom: [(l, f(l["champ"], passages[l["document"]])) for l in lignes] for nom, f in APPROCHES.items()}
    for nom, resultats in tout.items():
        print(f"\n{nom:<22}justes données attendues  précision rappel   F1")
        for champ in A.CHAMPS + ["TOTAL"]:
            s = scores([(l, p) for l, p in resultats if champ in (l["champ"], "TOTAL")])
            print(f"{champ:<22}{s[0]:>6}{s[1]:>8}{s[2]:>10}{s[3]:>11.2f}{s[4]:>7.2f}{s[5]:>6.2f}")
        s = scores(resultats, meme_page)
        print(f"{'TOTAL même page':<22}{s[0]:>6}{s[1]:>8}{s[2]:>10}{s[3]:>11.2f}{s[4]:>7.2f}{s[5]:>6.2f}")

    rangs = [rang_du_bon_passage(l, classer_bm25(REQUETES[l["champ"]], passages[l["document"]]))
             for l in lignes if l["passage"]]
    print(f"\nRecherche BM25 sur {len(rangs)} passages annotés :",
          ", ".join(f"recall@{k} = {sum(r is not None and r <= k for r in rangs) / len(rangs):.2f}" for k in (1, 3, 5, 10)),
          f", MRR = {sum(1 / r for r in rangs if r) / len(rangs):.2f}")

    RESULTATS.mkdir(parents=True, exist_ok=True)
    with (RESULTATS / "reglage.csv").open("w", newline="", encoding="utf-8-sig") as f:
        sortie = csv.writer(f, delimiter=";")
        sortie.writerow(["approche", "document", "champ", "statut", "attendu", "trouvé", "juste", "même page", "article", "page", "passage"])
        for nom, resultats in tout.items():
            for l, p in resultats:
                p = p or dict.fromkeys(("valeur", "article", "page", "passage"), "")
                sortie.writerow([nom, l["document"], l["champ"], l["statut"], l["valeur"], p["valeur"],
                                 "oui" if juste(l, p if p["valeur"] else None) else "non",
                                 "oui" if meme_page(l, p if p["valeur"] else None) else "non", p["article"], p["page"], p["passage"]])


if __name__ == "__main__":
    main()
