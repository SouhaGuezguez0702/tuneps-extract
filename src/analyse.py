"""Tableaux, liste des erreurs et graphiques, à partir des réponses déjà enregistrées par evaluer.py.

Entrées : data/resultats/reglage_*.csv et data/resultats/test/ (réponses brutes)
          docs/categories_erreurs.csv (cause de chaque erreur, classée à la lecture)
Sorties : docs/resultats.md (tableaux, seulement des chiffres), docs/figures/*.png
          data/resultats/test/erreurs.csv (toutes les erreurs ; hors de Git, car elle cite les documents)
Usage   : .venv\\Scripts\\python src\\analyse.py
"""
import csv
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import annotations as A
import evaluer as E

TEST = E.RESULTATS / "test"
FIGURES = A.RACINE / "docs" / "figures"
NOMS = {"regex": "Regex", "bm25": "BM25 + règles", "embeddings": "Embeddings + règles", "llm_mistral": "LLM (mistral)"}
CATEGORIES = {  # définition et exemple réel de chaque cause
    "Formulation non prévue par les règles": ("La règle ne reconnaît pas l'écriture", "doc10, taux : « 1/500ème » par jour de retard"),
    "Autre matériel": ("Valeur d'un serveur, d'un scanner, d'un Mac...", "doc10, système : « Windows7 », lu dans les pilotes du scanner"),
    "Passage non fourni par la recherche": ("Le bon passage n'est pas dans les 5 premiers", "doc05, date limite : bon passage au rang 12 (BM25) et 32 (embeddings)"),
    "Citation non recopiée mot pour mot": ("Le LLM reformule, ou cite une phrase qui ne prouve rien", "doc09, délai : « 30 jours » exact, mais « Le délai d'exécution est fixé » au lieu de « ce délai est fixé »"),
    "Autre information du texte": ("Une autre durée, date ou un autre taux", "doc06, garantie : le LLM donne « 90 jours », le délai d'exécution"),
    "Valeur partielle ou non comparable": ("Réponse incomplète, mélangée ou impossible à normaliser", "doc07, système : « Windows 11 Professionnel » sans « 64 bits »"),
    "Unité ou format refusé": ("La vérification écarte la réponse du LLM", "doc07, mémoire : « 8 » au lieu de « 8 Go »"),
    "Clauses contradictoires": ("Le document donne deux valeurs", "doc10, délai : 60 jours page 8, 1 mois page 10"),
}
ENCRE, GRIS, GRILLE = "#191919", "#666666", "#e7e7e7"


def lire(chemin):
    with chemin.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def scores(lignes, critere="juste"):
    """Même calcul que evaluer.scores, à partir des colonnes enregistrées."""
    justes = sum(l[critere] == "oui" for l in lignes)
    donnees = sum(l["trouvé"] != "" for l in lignes)
    attendues = sum(l["statut"] == "présent" for l in lignes)
    p = justes / donnees if donnees else 0
    r = justes / attendues if attendues else 0
    return justes, donnees, attendues, p, r, 2 * p * r / (p + r) if justes else 0


def fr(x):
    return f"{x:.2f}".replace(".", ",")


def tableau(entetes, lignes):
    return "\n".join("| " + " | ".join(map(str, l)) + " |" for l in [entetes, ["---"] * len(entetes), *lignes]) + "\n"


def rangs(documents):
    """Rang du passage annoté dans chaque classement (embeddings relus depuis le cache)."""
    lignes = [l for l in A.lire() if l["document"] in documents and l["passage"]]
    textes = {d: json.loads((E.PASSAGES / f"{d}.json").read_text(encoding="utf-8")) for d in documents}
    return {nom: {(l["document"], l["champ"]): E.rang_du_bon_passage(l, classer(E.REQUETES[l["champ"]], textes[l["document"]]))
                  for l in lignes} for nom, classer in E.RECHERCHES.items()}


def lister_erreurs(test, rang):
    """Toute réponse fausse, inventée ou manquante, avec de quoi la comprendre."""
    annotees = {(l["document"], l["champ"]): l for l in A.lire()}
    llm = {(r["document"], r["champ"]): r for r in json.loads((TEST / "llm_reponses_mistral.json").read_text(encoding="utf-8"))}
    erreurs = []
    for nom, lignes in test.items():
        for l in lignes:
            if l["juste"] == "oui" or (l["statut"] != "présent" and not l["trouvé"]):
                continue
            cle = l["document"], l["champ"]
            nature = "inventée" if l["statut"] != "présent" else "fausse" if l["trouvé"] else "manquante"
            recherche = {"bm25": "bm25", "embeddings": "embeddings", "llm_mistral": "hybride"}.get(nom)
            brut = llm[cle] if nom == "llm_mistral" else {}
            erreurs.append({"approche": nom, "document": cle[0], "champ": cle[1], "nature": nature, "statut": l["statut"],
                            "attendu": l["attendu"], "page attendue": annotees[cle]["page"],
                            "passage attendu": annotees[cle]["passage"], "trouvé": l["trouvé"], "page": l["page"],
                            "passage": l["passage"], "rang du bon passage": rang[recherche].get(cle) or "" if recherche else "",
                            "verdict LLM": brut.get("verdict", ""), "valeur LLM": brut.get("valeur", ""),
                            "citation LLM": brut.get("citation", "")})
    causes = {(c["approche"], c["document"], c["champ"]): c["catégorie"]
              for c in lire(A.RACINE / "docs" / "categories_erreurs.csv")}
    for e in erreurs:
        e["catégorie"] = causes[e["approche"], e["document"], e["champ"]]
    with (TEST / "erreurs.csv").open("w", newline="", encoding="utf-8-sig") as f:
        sortie = csv.DictWriter(f, erreurs[0].keys(), delimiter=";")
        sortie.writeheader()
        sortie.writerows(erreurs)
    return erreurs


def axes(largeur, hauteur, titre):
    fig, ax = plt.subplots(figsize=(largeur, hauteur), layout="constrained")
    ax.set_title(titre, loc="left", color=ENCRE, fontsize=12, pad=30)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color(GRILLE)
    ax.tick_params(length=0, colors=GRIS)
    ax.set_axisbelow(True)
    return fig, ax


def graphiques(reglage, test, erreurs):
    FIGURES.mkdir(parents=True, exist_ok=True)
    noms = list(NOMS)

    fig, ax = axes(7.5, 4, "F1 sur les documents de réglage et sur les documents de test")
    for i, (jeu, donnees, couleur) in enumerate((("Réglage (3 documents)", reglage, "#84b9f3"), ("Test (7 documents)", test, "#1757ac"))):
        valeurs = [scores(donnees[n])[5] for n in noms]
        barres = ax.bar([x + (i - 0.5) * 0.36 for x in range(4)], valeurs, 0.34, color=couleur, label=jeu)
        ax.bar_label(barres, [fr(v) for v in valeurs], padding=2, color=ENCRE, fontsize=9)
    ax.set_xticks(range(4), [NOMS[n] for n in noms])
    ax.set_ylim(0, 1.05)
    ax.yaxis.set_major_formatter(lambda v, _: f"{v:.1f}".replace(".", ","))
    ax.yaxis.grid(color=GRILLE)
    ax.legend(loc="lower left", bbox_to_anchor=(-0.01, 1), ncols=2, frameon=False, labelcolor=GRIS)
    fig.savefig(FIGURES / "f1_reglage_test.png", dpi=160)

    fig, ax = axes(7.5, 5.2, "F1 sur le test, par champ (nombre de valeurs présentes)")
    grille = [[scores([l for l in test[n] if l["champ"] == c])[5] for n in noms] for c in A.CHAMPS]
    presents = [scores([l for l in test["regex"] if l["champ"] == c])[2] for c in A.CHAMPS]
    bleus = matplotlib.colors.LinearSegmentedColormap.from_list("bleus", ["#f3f8fe", "#84b9f3", "#1757ac"])
    ax.imshow(grille, cmap=bleus, vmin=0, vmax=1, aspect="auto")
    for y, ligne in enumerate(grille):
        for x, v in enumerate(ligne):
            ax.text(x, y, fr(v), ha="center", va="center", color="white" if v > 0.6 else ENCRE, fontsize=9)
    ax.set_xticks([x - 0.5 for x in range(1, 4)], minor=True)
    ax.set_yticks([y - 0.5 for y in range(1, len(A.CHAMPS))], minor=True)
    ax.grid(which="minor", color="white", linewidth=2)
    ax.tick_params(which="minor", length=0)
    ax.set_xticks(range(4), [NOMS[n] for n in noms])
    ax.xaxis.tick_top()
    ax.set_yticks(range(len(A.CHAMPS)), [f"{c} ({n})" for c, n in zip(A.CHAMPS, presents)])
    ax.spines["bottom"].set_visible(False)
    fig.savefig(FIGURES / "f1_par_champ.png", dpi=160)

    fig, ax = axes(7.5, 3.6, "Erreurs sur le test, par nature")
    gauche = [0] * 4
    for nature, couleur in (("manquante", "#257de0"), ("fausse", "#f47230"), ("inventée", "#00b894")):
        valeurs = [sum(e["approche"] == n and e["nature"] == nature for e in erreurs) for n in noms]
        barres = ax.barh(range(4), valeurs, 0.55, left=gauche, color=couleur, edgecolor="white", linewidth=2,
                         label=f"Valeur {nature}")
        ax.bar_label(barres, [v or "" for v in valeurs], label_type="center", color=ENCRE, fontsize=9)
        gauche = [g + v for g, v in zip(gauche, valeurs)]
    ax.set_yticks(range(4), [NOMS[n] for n in noms])
    ax.invert_yaxis()
    ax.xaxis.grid(color=GRILLE)
    ax.legend(loc="lower left", bbox_to_anchor=(-0.01, 1), ncols=3, frameon=False, labelcolor=GRIS)
    fig.savefig(FIGURES / "erreurs_par_nature.png", dpi=160)


def main():
    reglage = {n: lire(E.RESULTATS / f"reglage_{n}.csv") for n in NOMS}
    test = {n: lire(TEST / f"test_{n}.csv") for n in NOMS}
    temps = json.loads((TEST / "test_termine.json").read_text(encoding="utf-8"))
    noms = list(NOMS.values())
    vides = [l for l in test["regex"] if l["statut"] != "présent"]

    lignes = []
    for n in NOMS:
        s, t = scores(test[n]), temps["temps"][n.split("_")[0]]
        lignes.append([NOMS[n], *s[:2], fr(s[3]), fr(s[4]), f"**{fr(s[5])}**", fr(scores(test[n], "même page")[5]),
                       sum(l["trouvé"] != "" for l in test[n] if l["statut"] != "présent"), f"{t['calcul_modeles'] or t['secondes']:.1f} s".replace(".", ",")])
    texte = ["# Résultats du test final\n",
             f"Produit par `src/analyse.py`. Test lancé une seule fois, terminé le {temps['date']}, sur {', '.join(A.TEST)} : "
             f"{len(test['regex'])} questions, {scores(test['regex'])[2]} valeurs présentes, {len(vides)} non présentes.\n",
             "## Tableau principal\n",
             tableau(["Approche", "Justes", "Données", "Précision", "Rappel", "F1", "F1 même page",
                      f"Inventées (sur {len(vides)})", "Temps"], lignes),
             "« Inventées » : réponses données alors que l'annotation dit absent, renvoi ou à remplir. "
             "Elles comptent déjà dans la précision.\n"]

    statuts = sorted({l["statut"] for l in vides})
    texte += ["## Réponses inventées, selon le statut annoté\n",
              tableau(["Statut", "Questions", *noms],
                      [[s, sum(l["statut"] == s for l in vides),
                        *[sum(l["trouvé"] != "" for l in test[n] if l["statut"] == s) for n in NOMS]] for s in statuts])]

    texte += ["## Réglage et test (F1)\n",
              tableau(["Approche", "Réglage", "Test", "Écart"],
                      [[NOMS[n], fr(a := scores(reglage[n])[5]), fr(b := scores(test[n])[5]), fr(b - a)] for n in NOMS])]

    texte += ["## Par champ, sur le test (précision / rappel / F1)\n",
              tableau(["Champ", "Présentes", *noms],
                      [[f"`{c}`", scores([l for l in test["regex"] if l["champ"] == c])[2],
                        *[" / ".join(map(fr, scores([l for l in test[n] if l["champ"] == c])[3:])) for n in NOMS]]
                       for c in A.CHAMPS])]

    texte += ["## Par document, sur le test (F1)\n",
              tableau(["Document", "Présentes", *noms],
                      [[d, scores([l for l in test["regex"] if l["document"] == d])[2],
                        *[fr(scores([l for l in test[n] if l["document"] == d])[5]) for n in NOMS]] for d in A.TEST])]

    texte.append("## Recherche du bon passage\n")
    lignes = []
    for jeu, documents in (("Réglage", A.REGLAGE), ("Test", A.TEST)):
        rang = rangs(documents)  # le dernier tour laisse les rangs du test
        for nom, r in rang.items():
            r = list(r.values())
            lignes.append([jeu, nom, len(r), *[fr(sum(x is not None and x <= k for x in r) / len(r)) for k in (1, 3, 5, 10)],
                           fr(sum(1 / x for x in r if x) / len(r))])
    texte.append(tableau(["Jeu", "Recherche", "Passages", "recall@1", "recall@3", "recall@5", "recall@10", "MRR"], lignes))

    erreurs = lister_erreurs(test, rang)
    texte += [f"## Nature des {len(erreurs)} erreurs\n",
              tableau(["Nature", *noms], [[n, *[sum(e["approche"] == a and e["nature"] == n for e in erreurs) for a in NOMS]]
                                          for n in ("manquante", "fausse", "inventée")])]
    causes = sorted(CATEGORIES, key=lambda c: -sum(e["catégorie"] == c for e in erreurs))
    texte += ["## Causes des erreurs\n",
              tableau(["Cause", "Total", *noms, "Ce que c'est", "Exemple réel"],
                      [[c, sum(e["catégorie"] == c for e in erreurs),
                        *[sum(e["approche"] == a and e["catégorie"] == c for e in erreurs) for a in NOMS], *CATEGORIES[c]]
                       for c in causes]),
              "Une même difficulté compte une fois par approche qui échoue : "
              f"les {len(erreurs)} erreurs portent sur {len({(e['document'], e['champ']) for e in erreurs})} questions différentes.\n"]
    brutes = json.loads((TEST / "llm_reponses_mistral.json").read_text(encoding="utf-8"))
    refus = [r for r in brutes if r["verdict"].startswith("refus")]
    annotees = {(l["document"], l["champ"]): l for l in A.lire()}
    exactes = [r for r in refus if E.juste(annotees[r["document"], r["champ"]], r)]
    texte += ["## Refus de la vérification du LLM\n",
              f"{len(refus)} réponses refusées, dont {len(exactes)} avec une valeur pourtant exacte : "
              + ", ".join(f"{r['document']} `{r['champ']}`" for r in exactes) + ".\n"]
    (A.RACINE / "docs" / "resultats.md").write_text("\n".join(texte), encoding="utf-8")
    graphiques(reglage, test, erreurs)
    print("\n".join(texte))


if __name__ == "__main__":
    main()
