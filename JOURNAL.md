# Journal du projet TUNEPS-Extract

Suivi des tâches, des décisions et de l'aide de l'IA.

## 2026-12-23 : Tâche 0.1, structure du projet

**Fait :**
- Dossiers `data/`, `annotations/`, `src/` et `docs/`, fichiers `.gitignore` et `README.md`.
- Projet déplacé dans `C:\Project_NLP`.

**Décisions :**
- `CLAUDE.md` reste hors de Git ; l'aide de l'IA sera déclarée dans le rapport.
- Le corpus n'est pas versionné. Les annotations ne le sont pas non plus, au moins jusqu'à la tâche 1.1.

**Aide de l'IA (Claude Code) :**
- Claude (claude.ai) : première version de `PLAN.md` et de `CLAUDE.md` à partir de ma proposition, contenu proposé pour `.gitignore` et `README.md`.
- Claude Code : relecture du plan, vérification de la structure, mise à jour de `PLAN.md` et texte de ce journal.
- Fichiers `.gitignore`, `README.md` et `JOURNAL.md` créés et validés par moi.

## 2026-12-24 : Révision du plan et tâche 0.2, environnement Python

**Fait :**
- `PLAN.md` révisé : découpage réglage/test avancé en 2.3, phases 2 et 3 renumérotées, tâches 1.1, 1.3, 2.1, 3.1, 4.1, 4.6, 5.4, 6.4, 7.2 et 8.3 précisées.
- Environnement `.venv` (Python 3.11.0) et `requirements.txt` (`pymupdf` 1.28.2).
- Test : lecture de `docs/proposition.pdf`, 3 pages.

**Décisions :**
- Découpage figé avant l'extraction du texte, pour ne pas régler le code sur les documents de test.
- PDF uniquement, HTML hors périmètre. Repli à 10 documents : 3 réglage, 7 test.
- Approche 3 avec les mêmes règles que la baseline 2, pour mesurer l'apport des embeddings.
- `pymupdf` 1.28.2 plutôt que 2.3 : les versions 2.x ajoutent beaucoup de dépendances. Licence AGPL acceptée pour un projet universitaire.
- Je lance désormais moi-même les installations, scripts et tests.

**Aide de l'IA (Claude Code) :**
- Changements du plan demandés par moi, sauf deux proposés par Claude Code et acceptés : PDF natif ou scanné en 2.1, formulation sans chiffre en 4.6 et 7.2.
- Claude Code : modification de `PLAN.md`, choix de Python 3.11 et de `pymupdf`, création de `.venv` et de `requirements.txt`, première installation et premiers tests, texte de cette entrée.
- Installation et lecture du PDF revérifiées par moi dans le terminal.

## 2026-12-27 : Bloc A, préparation

**Fait :**
- `CLAUDE.md` et `PLAN.md` réorganisés en cinq blocs (mode rapide).
- `docs/champs.md` : définition des champs et règles d'annotation.
- `src/extraction.py` : texte des 11 PDF, page par page.
- `src/decoupage.py` : un passage par article et par page. Titres contrôlés sur doc01, doc02 et doc04 seulement.
- `src/annotations.py` : `annotations/annotations.csv` créé avec 110 lignes vides, et vérification du format testée sur des lignes inventées.

**Constats :**
- Pages presque sans texte : doc01 p. 22, doc06 p. 12, doc07 p. 2 et 9.
- doc11 : 19 pages sur 27 surtout en arabe, aucun article reconnu.

**Décisions :**
- Choisies par moi : premier ordinateur du document avec cinq caractéristiques, trois statuts sans valeur, un seul fichier CSV.
- Choisies par Claude Code, à valider : pénalités séparées en taux et plafond, statut « présent », pas d'OCR, un article sur deux pages donne deux passages, doc03 absent du CSV.
- En attente : accord de l'encadrant, maintien de doc11 dans le test.

**Aide de l'IA (Claude Code) :**
- Écriture et test des trois scripts, rédaction de `docs/champs.md`, de `PLAN.md` et de cette entrée.
- Aucune valeur annotée ni proposée. Le texte des documents de test n'a pas été affiché, seulement des comptes.

## 2026-12-27 : doc12 remplace doc11 dans le test

**Fait :**
- doc12 (CNSS, Tender-102322) ajouté par moi, puis extrait et découpé : 14 pages, 28 236 caractères, aucune page surtout en arabe, 40 articles différents, page 5 presque vide.
- `src/annotations.py` et `annotations/annotations.csv` : 11 lignes vides de doc11 retirées, 11 lignes vides de doc12 ajoutées. Les 99 autres lignes sont inchangées.
- `PLAN.md` et `docs/acces_donnees.md` mis à jour.

**Décisions :**
- doc11 sort du test, car 19 pages sur 27 sont surtout en arabe. Ses fichiers sont conservés et il sera cité comme limite.
- Remplacement fait avant toute annotation et tout résultat : il ne peut pas favoriser une approche.

**Aide de l'IA (Claude Code) :**
- Problème de doc11 signalé par Claude Code, choix de doc12 fait par moi.
- Traitement de doc12 sans afficher son texte, modification des fichiers et texte de cette entrée.

## 2026-12-28 : Annotation du réglage et bloc C, baselines

**Fait :**
- doc01, doc02 et doc04 annotés par moi : 33 lignes sur 33, format correct.
- `src/normalisation.py` : valeurs mises sous une forme unique.
- `src/regles.py` : règles communes aux approches 1 et 2.
- `src/recherche.py` : BM25 et une requête par champ.
- `src/evaluer.py` : lancement des deux approches, scores, détail dans `data/resultats/reglage.csv`.

**Résultats sur les 3 documents de réglage (31 valeurs présentes, 33 passages) :**

| | Valeurs justes | F1 | F1 même page |
|---|---|---|---|
| Regex, première exécution | 31 (33 données) | 0,97 | non calculé |
| BM25 + règles, première exécution | 27 (32 données) | 0,86 | non calculé |
| Regex, version finale | 31 (31 données) | 1,00 | 0,94 |
| BM25 + règles, version finale | 31 (31 données) | 1,00 | 0,90 |

BM25 : recall@1 = 0,52, recall@3 = 0,88, recall@5 = 0,94, recall@10 = 0,97, MRR = 0,70.

**Corrections après la première exécution :**
- BM25 : pour les spécifications et la garantie, les 5 passages retenus sont lus dans l'ordre du document, car on cherche le premier ordinateur.
- Règles : dates de décrets, délais de caution et de mise en demeure écartés. Pénalité « par demi-journée » ajoutée après un essai sur doc03, hors évaluation.
- Citations étendues aux lignes entières.

**Limites :**
- Scores optimistes : les règles ont été écrites et corrigées sur ces mêmes documents. Ils ne permettent pas de dire quelle approche est la meilleure.
- Une valeur peut être juste mais venir d'un autre appareil, d'où le score « même page ». Ce score est sévère : la même information peut figurer à deux pages.
- Les approches ne distinguent pas `absent`, `renvoi` et `à remplir` : elles donnent une valeur ou rien.

**Décisions de Claude Code, à valider :** 1 mois = 30 jours et 1 an = 360 jours ; 1 To = 1000 Go ; type de mémoire, « 64 bits » du processeur et threads ignorés ; date et heure exigées ensemble ; 5 passages lus après BM25 ; BM25 programmé sans bibliothèque.

**Aide de l'IA (Claude Code) :**
- Écriture et test des quatre scripts, corrections, texte de cette entrée.
- Texte et annotations des documents de test non affichés et non utilisés.

## 2026-12-28 : Bloc D, embeddings et LLM

**Fait :**
- Bloc C et ses décisions validés par moi.
- PC : 15,6 Go de RAM, environ 3,5 Go libres, processeur i5-13420H, pas de carte graphique dédiée.
- `src/recherche.py` : recherche par embeddings (`embeddinggemma`, téléchargé dans Ollama) et hybride avec BM25 (fusion RRF).
- `src/modeles.py` : appels à Ollama, cache sur disque, question au LLM (`qwen3:1.7b`, déjà installé), vérification des citations.
- `src/evaluer.py` : les quatre approches, les trois recherches et les temps de calcul.

**Premier score de chaque approche, avant toute correction (31 valeurs présentes) :**

| Approche | Justes | Données | Précision | Rappel | F1 |
|---|---|---|---|---|---|
| 1. Regex (bloc C) | 31 | 33 | 0,94 | 1,00 | 0,97 |
| 2. BM25 + règles (bloc C) | 27 | 32 | 0,84 | 0,87 | 0,86 |
| 3. Embeddings + règles | 29 | 29 | 1,00 | 0,94 | 0,97 |
| 4. LLM + recherche hybride | 10 | 26 | 0,38 | 0,32 | 0,35 |

Les règles de l'approche 3 avaient déjà été corrigées au bloc C : son premier score n'est pas comparable à ceux des approches 1 et 2.

**Scores après correction :**

| Approche | Justes | Données | Précision | Rappel | F1 | F1 même page |
|---|---|---|---|---|---|---|
| 1. Regex | 31 | 31 | 1,00 | 1,00 | 1,00 | 0,94 |
| 2. BM25 + règles | 31 | 31 | 1,00 | 1,00 | 1,00 | 0,90 |
| 3. Embeddings + règles (non corrigée) | 29 | 29 | 1,00 | 0,94 | 0,97 | 0,90 |
| 4. LLM + recherche hybride | 10 | 16 | 0,62 | 0,32 | 0,43 | 0,43 |

**Recherche (33 passages) :**

| | recall@1 | recall@3 | recall@5 | recall@10 | MRR |
|---|---|---|---|---|---|
| BM25 | 0,52 | 0,88 | 0,94 | 0,97 | 0,70 |
| Embeddings | 0,73 | 0,88 | 0,88 | 0,94 | 0,80 |
| Hybride | 0,70 | 0,88 | 0,91 | 0,97 | 0,79 |

**Temps pour 33 questions :** regex 0,6 s, BM25 1,1 s, embeddings environ 70 s, LLM 511 s au premier essai et 264 s au second. Temps variables selon la charge du PC.

**Une seule série de corrections du LLM :**
- Consigne : format attendu précisé pour chaque champ, avec l'unité.
- Contrôle : citation cherchée dans tous les passages fournis si le LLM donne un mauvais numéro ; valeur d'un autre type refusée.
- Effet : précision de 0,38 à 0,62, même nombre de valeurs justes. 17 réponses refusées sur 33, contre 7.

**Limites :**
- Embeddings : la garantie de doc01 et de doc02 n'est pas trouvée, car c'est une ligne d'un grand tableau.
- LLM : confond taux et plafond, invente parfois des détails, oublie l'unité.
- La vérification ne contrôle pas l'unité : pour doc02, « 512 To » a été accepté alors que la citation dit « 512 Go ».
- Trois documents, déjà vus pour écrire les règles : aucune conclusion possible avant le test.

**Décisions de Claude Code, à valider :** `qwen3:1.7b` plutôt que `mistral`, trop gros pour la mémoire libre ; `embeddinggemma` dans Ollama, sans bibliothèque Python en plus ; recherche hybride pour le LLM, choisie avant de voir les scores ; 5 passages fournis ; température 0.

**Aide de l'IA (Claude Code) :**
- Choix des modèles, écriture et test du code, texte de cette entrée.
- Texte et annotations des documents de test non affichés et non utilisés.

## 2026-12-28 : Contrôle de l'unité, choix du LLM et gel

**Fait :**
- Bloc D validé par moi. mistral essayé par moi sur doc04, `penalite_taux` : réponse acceptée, 66 s, chargement compris.
- `src/modeles.py` : la vérification contrôle l'unité. « 512 To » est refusé si la citation dit « 512 Go ». Testée sur 22 cas.
- mistral lancé sur les 33 questions, avec la même consigne, les mêmes passages et la même vérification que qwen3.
- `data/essai.py` fonctionne avec les deux modèles et refuse les documents de test.
- Règles, consigne et modèles figés : `docs/gel.md`.

**Comparaison des deux LLM sur doc01, doc02 et doc04 (31 valeurs présentes) :**

| Modèle | Justes | Données | Précision | Rappel | F1 | F1 même page | Temps |
|---|---|---|---|---|---|---|---|
| qwen3:1.7b, sans contrôle de l'unité | 10 | 16 | 0,62 | 0,32 | 0,43 | 0,43 | 262 s |
| qwen3:1.7b, avec contrôle | 10 | 13 | 0,77 | 0,32 | 0,45 | 0,45 | 262 s |
| **mistral, avec contrôle (retenu)** | 18 | 20 | 0,90 | 0,58 | 0,71 | 0,67 | 2022 s |

**Constats :**
- mistral est retenu pour son F1. Il est environ 8 fois plus lent : 61 s par question en moyenne.
- Premier passage de mistral, sans aucune correction ensuite.
- Le contrôle refuse aussi une valeur sans unité, un ajout de Claude Code que je n’avais pas demandé. Il écarte deux tailles d'écran exactes de mistral, « 23.8 » et « 23,8 ». Sans cette partie, mistral aurait 20 justes sur 22 données et un F1 de 0,75.
- Ce contrôle, écrit avant de voir les réponses de mistral, n'a pas été assoupli après coup.
- mistral échoue surtout sur le processeur (0 sur 3).

**Limite :** le choix du modèle est fait sur les 3 documents de réglage. Son score y est donc un peu optimiste.

**Aide de l'IA (Claude Code) :**
- Écriture et test du contrôle, lancement de mistral, comparaison, `docs/gel.md`, texte de cette entrée.
- Texte et annotations des documents de test non affichés et non utilisés.

## 2026-12-29 : Bloc E, test final

**Annotations du test :** les 77 lignes de doc05 à doc10 et doc12 ont été proposées par une IA (Claude), puis vérifiées par moi dans les pages. Elles n'ont pas été modifiées après le test.

**Fait :**
- Empreintes de `docs/gel.md` vérifiées avant le test : inchangées. `src/evaluer.py` : ajout du mode `test`, rien d'autre.
- Test lancé une seule fois, à 15 h 12, terminé à 16 h 50. Réponses brutes enregistrées avant les scores, dans `data/resultats/test/`.
- `src/analyse.py` : tableaux (`docs/resultats.md`), 3 graphiques (`docs/figures/`), liste des erreurs.
- `src/demo.py` : un PDF en entrée, les champs et leurs sources en sortie. Essayée sur doc01.
- `matplotlib` ajouté pour les graphiques.

**Déroulement :** j'ai cru à une interruption, car le PC s'est mis en veille. Vérification faite, le test ne s'est pas arrêté et rien n'a été relancé : 77 réponses de mistral sur 77, calculées une fois. Le PC était en veille connectée de 15 h 48 à 16 h 41, et mistral y a été environ 2,5 fois plus lent à longueur de texte égale. Son temps est donc surestimé. Les temps donnés sont les temps de calcul gardés dans le cache.

**Résultats (77 questions, 50 valeurs présentes, 27 absentes) :**

| Approche | Justes | Données | Précision | Rappel | F1 | F1 même page | Inventées | Temps |
|---|---|---|---|---|---|---|---|---|
| Regex | 35 | 50 | 0,70 | 0,70 | 0,70 | 0,62 | 4 | 0,5 s |
| BM25 + règles | 35 | 45 | 0,78 | 0,70 | 0,74 | 0,69 | 4 | 1,4 s |
| Embeddings + règles | 32 | 43 | 0,74 | 0,64 | 0,69 | 0,58 | 4 | 183,6 s |
| LLM (mistral) | 27 | 34 | 0,79 | 0,54 | 0,64 | 0,48 | 3 | 5707,9 s |

**Erreurs :** 86, toutes classées par cause (`docs/categories_erreurs.csv`), sur 34 questions différentes. Causes principales : valeur d'un autre matériel (21) et formulation non prévue par les règles (19). La vérification a refusé 22 réponses de mistral, dont 9 avec une valeur exacte.

**Limites :**
- Seuls 3 documents de test sur 7 demandent un ordinateur (doc07, doc08, doc10).
- Le PDF de doc12 est incomplet : le sommaire annonce les articles 17 (délai), 21 (pénalités) et 27 (garantie), mais le texte s'arrête à l'article 14. Dix champs y sont « absents » pour cette raison ou parce qu'il s'agit de serveurs.
- doc09 : la pénalité est en dinars (50 DT par jour), donc non normalisable. Gardée, et comptée fausse ou manquante pour toutes les approches.
- doc10 : le processeur annoté « 64 bits » n'est pas normalisable non plus.
- Claude a proposé les annotations du test et écrit les règles : un même biais est possible.

**Annotations à revoir par moi, signalées par Claude Code et non modifiées :**
- doc10, délai : 1 mois annoté (p. 10), mais le tableau de l'ordinateur dit 60 jours (p. 8). Notre règle donne la priorité à la valeur propre à l'ordinateur.
- doc09, garantie : 1 an annoté (article 11), mais le tableau du matériel dit 5 ans (p. 8).
- doc06 et doc10, taux : 0,05 % et 0,2 % sont calculés à partir de « 0,0005 » et « 1/500ème ». doc08, stockage : le texte dit « 512 SSD », sans « Go ». `docs/champs.md` demande de noter seulement ce qui est écrit.

**Aide de l'IA (Claude Code) :**
- Mode test, lancement, analyse, graphiques, démo, texte de cette entrée.
- Classement des 86 erreurs fait par Claude Code, à vérifier par moi (tâche E.3).
- Texte et annotations des documents de test lus par Claude Code seulement après la fin du test.
