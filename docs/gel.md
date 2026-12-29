# Version figée avant le test (28/12/2026)

À partir d'ici, les règles, la consigne du LLM, la vérification et les modèles ne changent plus. Le test sera lancé une seule fois, sur doc05 à doc10 et doc12.

## Configuration

| Élément | Valeur |
|---|---|
| Règles (approches 1, 2 et 3) | `src/regles.py` |
| Consigne et vérification du LLM | `src/modeles.py` |
| LLM | `mistral:latest`, empreinte `6577803aa9a0`, température 0, contexte de 8192 jetons |
| Embeddings | `embeddinggemma:latest`, empreinte `85462619ee72` |
| Recherche pour le LLM | Hybride (BM25 + embeddings, fusion RRF) |
| Passages lus après la recherche | 5 |
| BM25 | k1 = 1,5 et b = 0,75 |

## Empreintes des fichiers

Début du SHA-256, calculé avec des fins de ligne LF. Si un fichier change, son empreinte change aussi.

| Fichier | Empreinte |
|---|---|
| `src/extraction.py` | `f51847ada63258bc` |
| `src/decoupage.py` | `243ed33dd1d28543` |
| `src/normalisation.py` | `3387e89ac89654ee` |
| `src/regles.py` | `7d1e727d5ea2e794` |
| `src/recherche.py` | `2ac50fa9efe37549` |
| `src/modeles.py` | `0a1a7ccd77b2f65b` |
| `src/evaluer.py` | `7bc53ef31613cffa` |

`src/evaluer.py` devra changer au bloc E, seulement pour lancer le test, les tableaux et les graphiques. Les quatre approches et le calcul des scores qu'il contient restent identiques.

## Au lancement du test (29/12/2026, 15 h 12)

Les 7 empreintes ci-dessus ont été vérifiées : aucune n'avait changé. `src/evaluer.py` a ensuite reçu le mode `test` (documents de test, enregistrement avant les scores, refus d'un second lancement). Sa nouvelle empreinte est `21455d32f674d48c`. Relancé sur le réglage, il redonne exactement les mêmes résultats. Les 6 autres scripts sont identiques avant et après le test.
