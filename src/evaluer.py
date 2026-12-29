"""Lancer les quatre approches et les noter sur les documents de réglage, ou une seule fois sur le test.

Entrées : data/passages/docXX.json, annotations/annotations.csv
Sorties : data/resultats/reglage_<approche>.csv (chaque prédiction, sa source, juste ou non)
          data/resultats/llm_reponses_<modele>.json (réponses brutes du LLM, refus compris)
Usage   : .venv\\Scripts\\python src\\evaluer.py                    (tout, LLM compris : plusieurs minutes)
          .venv\\Scripts\\python src\\evaluer.py regex bm25         (seulement ces approches)
          .venv\\Scripts\\python src\\evaluer.py llm modele=mistral  (essayer un autre LLM)
          .venv\\Scripts\\python src\\evaluer.py recherche           (seulement les scores de recherche)
          .venv\\Scripts\\python src\\evaluer.py test                (test final, une seule fois : plus d'une heure)
Le test écrit dans data/resultats/test/. Les réponses sont enregistrées avant l'affichage des scores.
"""
import csv
import json
import sys
import time
from collections import Counter

import annotations as A
import modeles
from modeles import TEMPS, demander, verifier_reponse
from normalisation import normaliser
from recherche import RECHERCHES, REQUETES
from regles import appliquer

PASSAGES = A.RACINE / "data" / "passages"
RESULTATS = A.RACINE / "data" / "resultats"
TOP_K = 5  # nombre de passages gardés par la recherche
PREFIXE = "reglage"  # début du nom des fichiers de résultats
RECHERCHE_LLM = "hybride"  # recherche qui fournit les passages au LLM
REPONSES_LLM = []  # réponses brutes, gardées pour analyser les refus


def extraire(champ, passages):
    """Applique la règle passage après passage et garde la première réponse, avec sa source."""
    for p in passages:
        if reponse := appliquer(champ, p["texte"]):
            valeur, extrait = reponse
            if A.passage_dans_page(extrait, p["texte"]):  # pas de citation, pas de réponse
                return {"valeur": " ".join(valeur.split()), "article": p["article"],
                        "page": p["page"], "passage": " ".join(extrait.split())}
    return None


def selectionner(recherche, champ, passages):
    """Garde les TOP_K passages les mieux classés."""
    retenus = RECHERCHES[recherche](REQUETES[champ], passages)[:TOP_K]
    if champ.startswith("spec_") or champ == "garantie":
        # Définition : le PREMIER ordinateur du document, donc lecture dans l'ordre du document
        retenus.sort(key=passages.index)
    return retenus


def approche_llm(champ, passages):
    """Le LLM lit les passages retenus ; sa réponse est refusée si la citation est introuvable."""
    retenus = selectionner(RECHERCHE_LLM, champ, passages)
    reponse = demander(champ, retenus)
    verdict, source = verifier_reponse(champ, reponse, retenus)
    REPONSES_LLM.append({"document": passages[0]["document"], "champ": champ, "verdict": verdict,
                         "passages": [p["id"] for p in retenus], **reponse})
    if verdict != "ok":
        return None
    return {"valeur": reponse["valeur"].strip(), "article": source["article"],
            "page": source["page"], "passage": reponse["citation"].strip()}


APPROCHES = {
    "regex": extraire,  # tout le document, dans l'ordre
    "bm25": lambda champ, passages: extraire(champ, selectionner("bm25", champ, passages)),
    "embeddings": lambda champ, passages: extraire(champ, selectionner("embeddings", champ, passages)),
    "llm": approche_llm,
}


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


def main(choix, documents=A.REGLAGE):
    temps = {}
    lignes = [l for l in A.lire() if l["document"] in documents]
    passages = {d: json.loads((PASSAGES / f"{d}.json").read_text(encoding="utf-8")) for d in documents}
    for l in lignes:  # une annotation illisible pour la normalisation fausserait les scores
        if l["statut"] == "présent" and normaliser(l["champ"], l["valeur"]) is None:
            print("Annotation non normalisable :", l["document"], l["champ"])

    RESULTATS.mkdir(parents=True, exist_ok=True)
    modele = modeles.LLM.replace(":", "-")  # « : » est interdit dans un nom de fichier Windows
    for nom in [n for n in APPROCHES if n in choix]:
        debut, avant = time.perf_counter(), TEMPS["calcul"]
        resultats = [(l, APPROCHES[nom](l["champ"], passages[l["document"]])) for l in lignes]
        duree = time.perf_counter() - debut
        temps[nom] = {"secondes": duree, "calcul_modeles": TEMPS["calcul"] - avant}
        enregistrer(f"llm_{modele}" if nom == "llm" else nom, resultats)  # brut, avant tout score
        print(f"\n{nom:<22}justes données attendues  précision rappel   F1")
        for champ in A.CHAMPS + ["TOTAL"]:
            s = scores([(l, p) for l, p in resultats if champ in (l["champ"], "TOTAL")])
            print(f"{champ:<22}{s[0]:>6}{s[1]:>8}{s[2]:>10}{s[3]:>11.2f}{s[4]:>7.2f}{s[5]:>6.2f}")
        s = scores(resultats, meme_page)
        print(f"{'TOTAL même page':<22}{s[0]:>6}{s[1]:>8}{s[2]:>10}{s[3]:>11.2f}{s[4]:>7.2f}{s[5]:>6.2f}")
        print(f"Temps : {duree:.1f} s pour {len(lignes)} questions ; calcul des modèles, même déjà en cache : "
              f"{temps[nom]['calcul_modeles']:.1f} s", flush=True)
    if "llm" in choix:
        print(f"Réponses de {modeles.LLM} :", dict(Counter(r["verdict"] for r in REPONSES_LLM)))
        (RESULTATS / f"llm_reponses_{modele}.json").write_text(
            json.dumps(REPONSES_LLM, ensure_ascii=False, indent=1), encoding="utf-8")
    if "recherche" in choix:
        mesurer_recherche([l for l in lignes if l["passage"]], passages)
    return temps


def mesurer_recherche(lignes, passages):
    print(f"\nRecherche sur {len(lignes)} passages annotés")
    for nom, classer in RECHERCHES.items():
        rangs = [rang_du_bon_passage(l, classer(REQUETES[l["champ"]], passages[l["document"]])) for l in lignes]
        rappels = [f"recall@{k} = {sum(r is not None and r <= k for r in rangs) / len(rangs):.2f}" for k in (1, 3, 5, 10)]
        print(f"{nom:<11}", ", ".join(rappels), f", MRR = {sum(1 / r for r in rangs if r) / len(rangs):.2f}")


def enregistrer(nom, resultats):
    with (RESULTATS / f"{PREFIXE}_{nom}.csv").open("w", newline="", encoding="utf-8-sig") as f:
        sortie = csv.writer(f, delimiter=";")
        sortie.writerow(["approche", "document", "champ", "statut", "attendu", "trouvé", "juste", "même page", "article", "page", "passage"])
        for l, prediction in resultats:
            p = prediction or dict.fromkeys(("valeur", "article", "page", "passage"), "")
            sortie.writerow([nom, l["document"], l["champ"], l["statut"], l["valeur"], p["valeur"],
                             "oui" if juste(l, prediction) else "non", "oui" if meme_page(l, prediction) else "non",
                             p["article"], p["page"], p["passage"]])


def test_final():
    """Une fois terminé, le test ne peut plus être relancé."""
    global RESULTATS, PREFIXE
    RESULTATS, PREFIXE = RESULTATS / "test", "test"
    fini = RESULTATS / "test_termine.json"
    if fini.exists():
        sys.exit("Le test a déjà été lancé : il ne se relance pas.")
    temps = main([*APPROCHES, "recherche"], A.TEST)
    fini.write_text(json.dumps({"date": time.strftime("%Y-%m-%d %H:%M"), "modele": modeles.LLM, "temps": temps},
                               indent=1), encoding="utf-8")


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        sys.exit(test_final())
    connus = [*APPROCHES, "recherche"]
    for option in [a for a in sys.argv[1:] if a.startswith("modele=")]:
        modeles.LLM = option.removeprefix("modele=")
    demandes = [a for a in sys.argv[1:] if not a.startswith("modele=")] or connus
    if inconnus := set(demandes) - set(connus):
        sys.exit(f"Inconnu : {', '.join(inconnus)}. Choix possibles : {', '.join(connus)}")
    main(demandes)
