# Plan du projet TUNEPS-Extract

## Où on en est

Bloc A terminé. Prochaine étape : bloc B, annotation de doc01, doc02 et doc04 par Souha.

Accord de l'encadrant sur l'accès aux données et le corpus : **en attente**.

Les tâches marquées **[Souha]** sont faites à la main par Souha.

Corpus : 12 PDF. Réglage : doc01, doc02, doc04. Test : doc05 à doc10, et doc12. Hors évaluation : doc03 (cas limite) et doc11 (surtout en arabe).

## Mise en place
- [x] Structure, `.gitignore`, `README.md`, environnement Python
- [x] **[Souha]** Dépôt Git et premier commit
- [x] **[Souha]** Collecte des 12 documents
- [ ] **[Souha]** Compléter `docs/acces_donnees.md` : adresses, dates, conditions d'utilisation
- [ ] **[Souha]** Accord de l'encadrant

## Bloc A : Préparation
- [x] A.1 Définition des six champs et règles d'annotation (`docs/champs.md`)
- [x] A.2 Extraction du texte par page (`src/extraction.py`)
- [x] A.3 Découpage par article et par page (`src/decoupage.py`)
- [x] A.4 Fichier d'annotation vide et vérification du format (`src/annotations.py`)

## Bloc B : Annotation
- [x] B.1 **[Souha]** Remplacer doc11, surtout en arabe, par doc12 dans le test
- [ ] B.2 **[Souha]** Annoter doc01, doc02 et doc04 (33 lignes)
- [ ] B.3 **[Souha]** Annoter les documents de test (77 lignes)
- [ ] B.4 **[Souha]** Réannoter environ 20 % des lignes après quelques jours
- [ ] B.5 Calculer la cohérence entre les deux annotations

## Bloc C : Baselines (dès que B.2 est fait)
- [ ] C.1 Normalisation : durées, dates, taux et plafonds, capacités
- [ ] C.2 Évaluation : précision, rappel, F1 par champ ; recall@k et MRR pour la recherche
- [ ] C.3 Approche 1 : regex
- [ ] C.4 Approche 2 : BM25 + règles
- [ ] C.5 Comparaison sur les documents de réglage

## Bloc D : Embeddings et LLM
- [ ] D.1 Recherche par embeddings multilingues, puis hybride avec BM25
- [ ] D.2 Approche 3 : embeddings + mêmes règles que l'approche 2
- [ ] D.3 Approche 4 : LLM local avec Ollama, limité aux passages fournis
- [ ] D.4 Vérification automatique : refus si la citation est absente du passage

## Bloc E : Final
- [ ] E.1 Figer le code, les prompts et les configurations
- [ ] E.2 Lancer le test, une seule fois, sur les documents de test
- [ ] E.3 **[Souha]** Vérifier à la main les citations et classer les erreurs
- [ ] E.4 Tableaux, graphiques et liste des erreurs
- [ ] E.5 Petite démonstration : un PDF en entrée, les six champs et leurs sources en sortie
- [ ] E.6 README de reproduction, testé depuis zéro
- [ ] E.7 **[Souha]** Rapport (limites, éthique, aide de l'IA) et soutenance

Limites à signaler dans le rapport :
- Si les documents de test sont annotés avant l'écriture des règles, Souha en connaît déjà le contenu.
- Le système ne traite que le français : doc11, dont 19 pages sur 27 sont surtout en arabe, a été retiré du test avant toute annotation et tout résultat.

## Repli
4 champs au lieu de 6. Pas d'OCR : les pages scannées sont une limite documentée.
