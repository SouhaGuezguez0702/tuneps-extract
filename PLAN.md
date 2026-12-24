# Plan du projet TUNEPS-Extract

## Où on en est

Phase 0, 2 tâches sur 3 terminées. Prochaine tâche : 0.3.

Les tâches marquées **[Souha]** sont faites à la main par Souha ; Claude peut seulement l'aider à les préparer.

## Phase 0 : Mise en place (S1)
- [x] 0.1 Structure minimale des dossiers, `.gitignore`, `README.md`
- [x] 0.2 Environnement virtuel Python et `requirements.txt` minimal
- [ ] 0.3 **[Souha]** Dépôt Git et premier commit

## Phase 1 : Accès aux données et cadrage (S1)
- [ ] 1.1 **[Souha]** Vérifier le portail : accès sans compte, formats, conditions d'utilisation, collecte automatisée, API, et où figure la date limite (avis ou cahier des charges)
- [ ] 1.2 Rédiger `docs/acces_donnees.md` à partir de ces constats
- [ ] 1.3 Définir précisément les six champs, avec exemples et cas limites : ce qui compte comme une valeur, champs absents, réponses partielles, passages en arabe
- [ ] 1.4 **[Souha]** Point de contrôle encadrant : décision sur l'accès aux données

Repli : corpus réduit de documents obtenus légalement.

## Phase 2 : Corpus (S2-S3)
Périmètre : PDF uniquement, HTML hors périmètre.

- [ ] 2.1 Format du fichier de métadonnées (provenance, date de collecte, langue, PDF natif ou scanné, qualité du texte)
- [ ] 2.2 **[Souha]** Collecter 30 à 50 documents (script seulement si 1.1 l'autorise)
- [ ] 2.3 Choisir 15 documents et figer le découpage : 5 réglage, 10 test
- [ ] 2.4 Extraction du texte des PDF natifs, avec numéros de page
- [ ] 2.5 Détection des scans et OCR si nécessaire
- [ ] 2.6 Contrôle de la qualité du texte et statistiques du corpus
- [ ] 2.7 Découpage par article ou section, en gardant article et page

Repli : PDF natifs uniquement, effet de l'OCR documenté comme limite.

## Phase 3 : Annotation (S3-S4)
- [ ] 3.1 Guide d'annotation et format des annotations : valeur et passage source (article, page)
- [ ] 3.2 **[Souha]** Annoter 100 à 150 valeurs sur les 15 documents
- [ ] 3.3 Script de validation du format des annotations
- [ ] 3.4 **[Souha]** Réannoter environ 20 % après quelques jours
- [ ] 3.5 Calcul de la cohérence de l'annotation

Repli : 4 champs et 10 documents (3 réglage, 7 test).

## Phase 4 : Évaluation et baselines (S4-S5)
- [ ] 4.1 Normalisation des valeurs : durées (« 90 jours », « trois mois », « 90 j. calendaires »), dates, taux et plafonds
- [ ] 4.2 Script d'évaluation : précision, rappel, F1 par champ, exactitude après normalisation
- [ ] 4.3 Baseline 1 : règles et regex, champ par champ
- [ ] 4.4 Recherche BM25, mesurée avec recall@k et MRR
- [ ] 4.5 Baseline 2 : BM25 + règles
- [ ] 4.6 Comparaison sur les documents de réglage
- [ ] 4.7 **[Souha]** Point de contrôle encadrant : résultats des baselines

## Phase 5 : Embeddings (S5-S6)
- [ ] 5.1 Choisir un modèle d'embeddings multilingue léger
- [ ] 5.2 Recherche par embeddings, recall@k et MRR
- [ ] 5.3 Recherche hybride BM25 + embeddings
- [ ] 5.4 Approche 3 : embeddings + mêmes règles que la baseline 2, sur les documents de réglage

## Phase 6 : LLM avec citation obligatoire (S6-S7)
- [ ] 6.1 Choisir le LLM (API ou petit modèle ouvert) selon coût et confidentialité
- [ ] 6.2 Prompt et format de sortie structuré, limités aux passages fournis
- [ ] 6.3 Vérification automatique : refus si la citation est absente du passage
- [ ] 6.4 Approche 4 : LLM + meilleure recherche (BM25, embeddings ou hybride) sur les documents de réglage

## Phase 7 : Évaluation finale et erreurs (S7-S8)
- [ ] 7.1 Figer le code, les prompts et les configurations des quatre approches
- [ ] 7.2 Lancer le test final, une seule fois, sur les documents de test
- [ ] 7.3 **[Souha]** Vérifier à la main l'exactitude des citations
- [ ] 7.4 **[Souha]** Classer au moins 30 erreurs (tableaux, unités, OCR, clauses contradictoires)
- [ ] 7.5 Tableaux et graphiques des résultats
- [ ] 7.6 **[Souha]** Point de contrôle encadrant : résultats finaux

## Phase 8 : Démonstration et rapport (S9-S10)
- [ ] 8.1 Démonstration simple : un PDF en entrée, les six champs et leurs sources en sortie
- [ ] 8.2 README de reproduction, testé depuis zéro
- [ ] 8.3 **[Souha]** Rapport, avec limites (dont : test annoté par Souha avant l'écriture des règles), éthique et déclaration de l'aide de l'IA
- [ ] 8.4 **[Souha]** Préparation de la soutenance
