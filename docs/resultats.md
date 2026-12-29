# Résultats du test final

Produit par `src/analyse.py`. Test lancé une seule fois, terminé le 2026-12-29 16:50, sur doc05, doc06, doc07, doc08, doc09, doc10, doc12 : 77 questions, 50 valeurs présentes, 27 non présentes.

## Tableau principal

| Approche | Justes | Données | Précision | Rappel | F1 | F1 même page | Inventées (sur 27) | Temps |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Regex | 35 | 50 | 0,70 | 0,70 | **0,70** | 0,62 | 4 | 0,5 s |
| BM25 + règles | 35 | 45 | 0,78 | 0,70 | **0,74** | 0,69 | 4 | 1,4 s |
| Embeddings + règles | 32 | 43 | 0,74 | 0,64 | **0,69** | 0,58 | 4 | 183,6 s |
| LLM (mistral) | 27 | 34 | 0,79 | 0,54 | **0,64** | 0,48 | 3 | 5707,9 s |

« Inventées » : réponses données alors que l'annotation dit absent, renvoi ou à remplir. Elles comptent déjà dans la précision.

## Réponses inventées, selon le statut annoté

| Statut | Questions | Regex | BM25 + règles | Embeddings + règles | LLM (mistral) |
| --- | --- | --- | --- | --- | --- |
| absent | 27 | 4 | 4 | 4 | 3 |

## Réglage et test (F1)

| Approche | Réglage | Test | Écart |
| --- | --- | --- | --- |
| Regex | 1,00 | 0,70 | -0,30 |
| BM25 + règles | 1,00 | 0,74 | -0,26 |
| Embeddings + règles | 0,97 | 0,69 | -0,28 |
| LLM (mistral) | 0,71 | 0,64 | -0,06 |

## Par champ, sur le test (précision / rappel / F1)

| Champ | Présentes | Regex | BM25 + règles | Embeddings + règles | LLM (mistral) |
| --- | --- | --- | --- | --- | --- |
| `spec_processeur` | 3 | 0,33 / 0,33 / 0,33 | 0,33 / 0,33 / 0,33 | 0,33 / 0,33 / 0,33 | 0,00 / 0,00 / 0,00 |
| `spec_ram` | 3 | 0,75 / 1,00 / 0,86 | 0,75 / 1,00 / 0,86 | 0,75 / 1,00 / 0,86 | 0,00 / 0,00 / 0,00 |
| `spec_stockage` | 3 | 0,75 / 1,00 / 0,86 | 0,75 / 1,00 / 0,86 | 0,50 / 0,67 / 0,57 | 0,50 / 0,67 / 0,57 |
| `spec_ecran` | 3 | 0,50 / 0,67 / 0,57 | 0,75 / 1,00 / 0,86 | 0,50 / 0,67 / 0,57 | 1,00 / 0,33 / 0,50 |
| `spec_systeme` | 3 | 0,33 / 0,33 / 0,33 | 0,33 / 0,33 / 0,33 | 0,33 / 0,33 / 0,33 | 1,00 / 1,00 / 1,00 |
| `delai_livraison` | 6 | 0,50 / 0,50 / 0,50 | 1,00 / 0,67 / 0,80 | 1,00 / 0,67 / 0,80 | 0,80 / 0,67 / 0,73 |
| `penalite_taux` | 5 | 0,33 / 0,20 / 0,25 | 0,33 / 0,20 / 0,25 | 0,33 / 0,20 / 0,25 | 0,00 / 0,00 / 0,00 |
| `penalite_plafond` | 5 | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 | 1,00 / 0,80 / 0,89 |
| `garantie` | 6 | 0,80 / 0,67 / 0,73 | 0,75 / 0,50 / 0,60 | 1,00 / 0,50 / 0,67 | 0,83 / 0,83 / 0,83 |
| `criteres_evaluation` | 7 | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 | 1,00 / 1,00 / 1,00 | 1,00 / 0,86 / 0,92 |
| `date_limite` | 6 | 0,83 / 0,83 / 0,83 | 1,00 / 0,67 / 0,80 | 1,00 / 0,50 / 0,67 | 1,00 / 0,33 / 0,50 |

## Par document, sur le test (F1)

| Document | Présentes | Regex | BM25 + règles | Embeddings + règles | LLM (mistral) |
| --- | --- | --- | --- | --- | --- |
| doc05 | 6 | 0,75 | 0,67 | 0,67 | 0,40 |
| doc06 | 6 | 0,60 | 0,67 | 0,50 | 0,44 |
| doc07 | 11 | 0,82 | 0,82 | 0,82 | 0,84 |
| doc08 | 9 | 0,78 | 0,82 | 0,59 | 0,63 |
| doc09 | 6 | 0,50 | 0,67 | 0,73 | 0,60 |
| doc10 | 11 | 0,60 | 0,67 | 0,67 | 0,71 |
| doc12 | 1 | 1,00 | 1,00 | 1,00 | 0,67 |

## Recherche du bon passage

| Jeu | Recherche | Passages | recall@1 | recall@3 | recall@5 | recall@10 | MRR |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Réglage | bm25 | 33 | 0,52 | 0,88 | 0,94 | 0,97 | 0,70 |
| Réglage | embeddings | 33 | 0,73 | 0,88 | 0,88 | 0,94 | 0,80 |
| Réglage | hybride | 33 | 0,70 | 0,88 | 0,91 | 0,97 | 0,79 |
| Test | bm25 | 50 | 0,54 | 0,80 | 0,94 | 0,96 | 0,70 |
| Test | embeddings | 50 | 0,58 | 0,74 | 0,78 | 0,94 | 0,69 |
| Test | hybride | 50 | 0,56 | 0,78 | 0,88 | 0,96 | 0,69 |

## Nature des 86 erreurs

| Nature | Regex | BM25 + règles | Embeddings + règles | LLM (mistral) |
| --- | --- | --- | --- | --- |
| manquante | 4 | 9 | 11 | 19 |
| fausse | 11 | 6 | 7 | 4 |
| inventée | 4 | 4 | 4 | 3 |

## Causes des erreurs

| Cause | Total | Regex | BM25 + règles | Embeddings + règles | LLM (mistral) | Ce que c'est | Exemple réel |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Autre matériel | 21 | 7 | 6 | 6 | 2 | Valeur d'un serveur, d'un scanner, d'un Mac... | doc10, système : « Windows7 », lu dans les pilotes du scanner |
| Formulation non prévue par les règles | 19 | 4 | 7 | 8 | 0 | La règle ne reconnaît pas l'écriture | doc10, taux : « 1/500ème » par jour de retard |
| Passage non fourni par la recherche | 10 | 0 | 2 | 5 | 3 | Le bon passage n'est pas dans les 5 premiers | doc05, date limite : bon passage au rang 12 (BM25) et 32 (embeddings) |
| Citation non recopiée mot pour mot | 10 | 0 | 0 | 0 | 10 | Le LLM reformule, ou cite une phrase qui ne prouve rien | doc09, délai : « 30 jours » exact, mais « Le délai d'exécution est fixé » au lieu de « ce délai est fixé » |
| Valeur partielle ou non comparable | 9 | 2 | 2 | 2 | 3 | Réponse incomplète, mélangée ou impossible à normaliser | doc07, système : « Windows 11 Professionnel » sans « 64 bits » |
| Autre information du texte | 8 | 4 | 1 | 1 | 2 | Une autre durée, date ou un autre taux | doc06, garantie : le LLM donne « 90 jours », le délai d'exécution |
| Unité ou format refusé | 6 | 0 | 0 | 0 | 6 | La vérification écarte la réponse du LLM | doc07, mémoire : « 8 » au lieu de « 8 Go » |
| Clauses contradictoires | 3 | 2 | 1 | 0 | 0 | Le document donne deux valeurs | doc10, délai : 60 jours page 8, 1 mois page 10 |

Une même difficulté compte une fois par approche qui échoue : les 86 erreurs portent sur 34 questions différentes.

## Refus de la vérification du LLM

22 réponses refusées, dont 9 avec une valeur pourtant exacte : doc05 `delai_livraison`, doc05 `penalite_taux`, doc05 `date_limite`, doc06 `criteres_evaluation`, doc07 `spec_processeur`, doc07 `penalite_taux`, doc09 `delai_livraison`, doc09 `date_limite`, doc10 `spec_ecran`.
