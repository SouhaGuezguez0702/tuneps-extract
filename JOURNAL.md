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
