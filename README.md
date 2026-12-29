# TUNEPS-Extract

Extraction d'informations depuis des cahiers des charges tunisiens (PDF), avec citation du passage source.

## Champs extraits
- Spécifications techniques
- Délai de livraison
- Pénalités de retard
- Garantie
- Critères d'évaluation
- Date limite de dépôt

## Structure
- `data/` : PDF et textes extraits (non versionnés)
- `annotations/` : annotations (non versionnées) ; celles du test ont été proposées par une IA, puis vérifiées à la main
- `src/` : code Python
- `docs/` : documents du projet

## Installation
Python 3.11, sous Windows :

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Démonstration
Un PDF en entrée ; pour chaque champ : valeur, article, page et citation.

```powershell
.venv\Scripts\python src\demo.py data\raw\doc01_innorpi_2025.pdf
```

Ajouter `bm25`, `embeddings` ou `llm` à la fin pour choisir une autre approche que les regex.

## Utilisation
Placer les PDF dans `data/raw/`, puis, depuis la racine du projet :

```powershell
.venv\Scripts\python src\extraction.py            # texte par page
.venv\Scripts\python src\decoupage.py             # passages par article
.venv\Scripts\python src\annotations.py creer     # fichier d'annotation vide
.venv\Scripts\python src\annotations.py verifier  # vérification du format
.venv\Scripts\python src\evaluer.py              # les 4 approches, scores sur le réglage
.venv\Scripts\python src\evaluer.py test         # test final, une seule fois (environ 1 h 40)
.venv\Scripts\python src\analyse.py              # tableaux, erreurs et graphiques
```

Les approches 3 et 4 utilisent [Ollama](https://ollama.com) sur l'ordinateur, sans envoi de données : `ollama pull embeddinggemma` et `ollama pull mistral`.

Les règles d'annotation sont dans `docs/champs.md`.

## Résultats du test
7 documents, 77 questions, 50 valeurs présentes. Détail dans `docs/resultats.md`.

| Approche | Précision | Rappel | F1 |
|---|---|---|---|
| Regex | 0,70 | 0,70 | 0,70 |
| BM25 + règles | 0,78 | 0,70 | 0,74 |
| Embeddings + règles | 0,74 | 0,64 | 0,69 |
| LLM (mistral) | 0,79 | 0,54 | 0,64 |

Petit échantillon : ces écarts ne suffisent pas à classer les approches. Les PDF et les annotations ne sont pas publiés, donc les scores ne se recalculent qu'avec ces fichiers.

## Avancement
Code terminé. Voir `PLAN.md`.

## Avertissement
Prototype pédagogique, qui ne constitue pas un avis juridique. Toute valeur doit être vérifiée dans le passage cité.