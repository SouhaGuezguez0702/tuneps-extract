"""Étape 3 : préparer le fichier d'annotation, puis en vérifier le format.

Usage : .venv\\Scripts\\python src\\annotations.py creer      (une seule fois, lignes vides)
        .venv\\Scripts\\python src\\annotations.py verifier   (aussi souvent que voulu)
"""
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FICHIER = RACINE / "annotations" / "annotations.csv"
PAGES = RACINE / "data" / "pages"

COLONNES = ["document", "champ", "valeur", "statut", "article", "page", "passage"]
REGLAGE = ["doc01", "doc02", "doc04"]
TEST = ["doc05", "doc06", "doc07", "doc08", "doc09", "doc10", "doc12"]
# Hors évaluation : doc03 (cas limite) et doc11 (surtout en arabe)
CHAMPS = ["spec_processeur", "spec_ram", "spec_stockage", "spec_ecran", "spec_systeme",
          "delai_livraison", "penalite_taux", "penalite_plafond", "garantie",
          "criteres_evaluation", "date_limite"]
STATUTS = ["présent", "absent", "renvoi", "à remplir"]


def creer():
    if FICHIER.exists():
        sys.exit("annotations.csv existe déjà : rien n'a été modifié.")
    # utf-8-sig et « ; » : Excel en français affiche les accents et sépare les colonnes.
    with FICHIER.open("w", newline="", encoding="utf-8-sig") as f:
        sortie = csv.writer(f, delimiter=";")
        sortie.writerow(COLONNES)
        for document in REGLAGE + TEST:
            for champ in CHAMPS:
                sortie.writerow([document, champ, "", "", "", "", ""])
    print(f"{len(REGLAGE + TEST) * len(CHAMPS)} lignes vides créées.")


def lire(chemin=FICHIER):
    """Lit le CSV, même si Excel a changé l'encodage ou le séparateur."""
    octets = chemin.read_bytes()
    try:
        texte = octets.decode("utf-8-sig")
    except UnicodeDecodeError:
        texte = octets.decode("cp1252")
    separateur = ";" if ";" in texte.splitlines()[0] else ","
    lignes = csv.DictReader(texte.splitlines(keepends=True), delimiter=separateur)
    return [{c: (ligne.get(c) or "").strip() for c in COLONNES} for ligne in lignes]


def simplifier(texte):
    """Garde lettres, chiffres, % et ‰ : espaces et ponctuation ne gênent plus la comparaison."""
    return re.sub(r"[^\w%‰]", "", unicodedata.normalize("NFKC", texte).lower())


def passage_dans_page(passage, texte_page):
    """« [...] » permet de citer deux morceaux séparés d'une même page."""
    page = simplifier(texte_page)
    morceaux = [simplifier(m) for m in re.split(r"\[(?:\.\.\.|…)\]", passage)]
    return all(m and m in page for m in morceaux)


def erreurs_ligne(ligne, pages):
    """Liste des problèmes d'une ligne. Les messages ne montrent jamais son contenu."""
    valeur, statut, passage = ligne["valeur"], ligne["statut"], ligne["passage"]
    source = [ligne["article"], ligne["page"], passage]
    if not statut:
        return ["statut manquant"] if valeur or any(source) else []
    if statut not in STATUTS:
        return [f"statut inconnu, choisir parmi : {', '.join(STATUTS)}"]
    if statut == "absent":
        return ["« absent » : valeur, article, page et passage doivent être vides"] if valeur or any(source) else []

    erreurs = []
    if statut == "présent" and not valeur:
        erreurs.append("« présent » sans valeur")
    if statut != "présent" and valeur:
        erreurs.append(f"« {statut} » : la valeur doit rester vide")
    if not all(source):
        erreurs.append("source incomplète : article (ou « - »), page et passage sont obligatoires")
    elif not ligne["page"].isdigit() or int(ligne["page"]) not in pages:
        erreurs.append("numéro de page invalide")
    elif not passage_dans_page(passage, pages[int(ligne["page"])]):
        erreurs.append("passage introuvable dans cette page")
    return erreurs


def verifier(chemin=FICHIER):
    """Affiche le bilan et renvoie le nombre d'erreurs."""
    lignes = lire(chemin)
    attendues = [(d, c) for d in REGLAGE + TEST for c in CHAMPS]
    trouvees = [(ligne["document"], ligne["champ"]) for ligne in lignes]
    problemes = [f"{d} / {c} : ligne présente {trouvees.count((d, c))} fois au lieu d'une"
                 for d, c in attendues if trouvees.count((d, c)) != 1]
    remplies = dict.fromkeys(REGLAGE + TEST, 0)
    textes = {}
    for numero, ligne in enumerate(lignes, start=2):  # ligne 1 = en-têtes
        document = ligne["document"]
        if (document, ligne["champ"]) not in attendues:
            problemes.append(f"ligne {numero} : document ou champ inconnu")
            continue
        if document not in textes:
            contenu = json.loads((PAGES / f"{document}.json").read_text(encoding="utf-8"))
            textes[document] = {p["page"]: p["texte"] for p in contenu}
        remplies[document] += bool(ligne["statut"])
        problemes += [f"ligne {numero} ({document}, {ligne['champ']}) : {e}"
                      for e in erreurs_ligne(ligne, textes[document])]
    for document, nombre in remplies.items():
        print(f"{document} : {nombre}/{len(CHAMPS)} lignes remplies")
    print("\n".join(problemes) if problemes else "Format correct.")
    return len(problemes)


if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) == 2 else ""
    if action == "creer":
        creer()
    elif action == "verifier":
        sys.exit(1 if verifier() else 0)
    else:
        sys.exit(__doc__)
