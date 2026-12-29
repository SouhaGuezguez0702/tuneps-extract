# Plan du projet TUNEPS-Extract

## Où on en est

Blocs A à E terminés côté code. Test final lancé une seule fois le 29/12/2026 (`docs/resultats.md`). Prochaine étape : vérification des erreurs par Souha (E.3), puis rapport (E.7).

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
- [x] B.2 **[Souha]** Annoter doc01, doc02 et doc04 (33 lignes)
- [x] B.3 Annoter les documents de test (77 lignes) : proposées par une IA (Claude), puis vérifiées par Souha dans les pages
- [ ] B.4 **[Souha]** Réannoter environ 20 % des lignes après quelques jours
- [ ] B.5 Calculer la cohérence entre les deux annotations

## Bloc C : Baselines (dès que B.2 est fait)
- [x] C.1 Normalisation : durées, dates, taux et plafonds, capacités (`src/normalisation.py`)
- [x] C.2 Évaluation : précision, rappel, F1 par champ ; recall@k et MRR pour la recherche (`src/evaluer.py`)
- [x] C.3 Approche 1 : regex (`src/regles.py`)
- [x] C.4 Approche 2 : BM25 + règles (`src/recherche.py`)
- [x] C.5 Comparaison sur les documents de réglage

## Bloc D : Embeddings et LLM
- [x] D.1 Recherche par embeddings multilingues, puis hybride avec BM25 (`src/recherche.py`)
- [x] D.2 Approche 3 : embeddings + mêmes règles que l'approche 2
- [x] D.3 Approche 4 : LLM local avec Ollama, limité aux passages fournis (`src/modeles.py`)
- [x] D.4 Vérification automatique : refus si la citation est absente du passage

## Bloc E : Final
- [x] E.1 Figer les règles, la consigne, les modèles et les configurations (`docs/gel.md`)
- [x] E.2 Lancer le test, une seule fois, sur les documents de test
- [ ] E.3 **[Souha]** Vérifier à la main les citations et classer les erreurs
- [x] E.4 Tableaux, graphiques et liste des erreurs (`src/analyse.py`, `docs/resultats.md`)
- [x] E.5 Petite démonstration : un PDF en entrée, les six champs et leurs sources en sortie (`src/demo.py`)
- [x] E.6 README de reproduction, testé depuis zéro
- [ ] E.7 **[Souha]** Rapport (limites, éthique, aide de l'IA) et soutenance

Limites à signaler dans le rapport :
- Si les documents de test sont annotés avant l'écriture des règles, Souha en connaît déjà le contenu.
- Les annotations du test ont été proposées par une IA (Claude), puis vérifiées par Souha. Claude a aussi écrit les règles : un même biais est possible.
- Seuls 3 documents de test sur 7 demandent un ordinateur : chaque champ technique repose sur 3 valeurs.
- Le PDF de doc12 est incomplet : 10 de ses 11 champs sont absents.
- Deux valeurs du test ne sont pas normalisables (doc09, pénalité en dinars ; doc10, processeur « 64 bits ») : aucune approche ne peut les réussir.
- Le système ne traite que le français : doc11, dont 19 pages sur 27 sont surtout en arabe, a été retiré du test avant toute annotation et tout résultat.

- Les règles ont été écrites en voyant les 3 documents de réglage : les scores de réglage sont optimistes, seul le test compte.
- Une valeur juste peut venir du mauvais appareil : donner aussi le score « même page ».
- Le LLM (`mistral`) est un modèle local, choisi parmi deux qui tiennent sur le PC : ses scores ne valent pas pour tous les LLM.
- La vérification prouve que la citation existe et contient les nombres de la valeur. Elle contrôle aussi l'unité, mais pas le sens.

## Repli
4 champs au lieu de 6. Pas d'OCR : les pages scannées sont une limite documentée.
