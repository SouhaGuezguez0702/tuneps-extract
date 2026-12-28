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
- `annotations/` : annotations manuelles (non versionnées pour l'instant)
- `src/` : code Python
- `docs/` : documents du projet

## Utilisation
Placer les PDF dans `data/raw/`, puis, depuis la racine du projet :

```powershell
.venv\Scripts\python src\extraction.py            # texte par page
.venv\Scripts\python src\decoupage.py             # passages par article
.venv\Scripts\python src\annotations.py creer     # fichier d'annotation vide
.venv\Scripts\python src\annotations.py verifier  # vérification du format
.venv\Scripts\python src\evaluer.py              # les 4 approches, scores sur le réglage
```

Les approches 3 et 4 utilisent [Ollama](https://ollama.com) sur l'ordinateur, sans envoi de données : `ollama pull embeddinggemma` et `ollama pull qwen3:1.7b`.

Les règles d'annotation sont dans `docs/champs.md`.

## Avancement
Blocs A (préparation), C (baselines) et D (embeddings et LLM) terminés. Voir `PLAN.md`.

## Avertissement
Prototype pédagogique, qui ne constitue pas un avis juridique. Toute valeur doit être vérifiée dans le passage cité.