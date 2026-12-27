# Accès aux données

Constats de Souha Guezguez du 24/12/2026, complétés le 27/12/2026. Les points marqués **À compléter** ne sont pas encore vérifiés.

## Sources

| Source | Accès sans compte | Formats constatés | Utilisable |
|---|---|---|---|
| TUNEPS | Liste et noms des fichiers visibles, téléchargement impossible | .doc et .rar (exemple : 20261201536) | Non, sans compte |
| marchespublics.gov.tn | Oui, par lien direct | PDF | Oui, sous réserve des conditions d'utilisation |
| Sites d'organismes publics (exemple : ecopark.tn) | Oui, pour le document téléchargé | PDF | Oui, sous réserve des conditions de chaque site |

**Liens instables :** un lien vers mdici.gov.tn a renvoyé une erreur 404. L'adresse et la date de téléchargement de chaque document doivent donc être conservées.

## Droits et collecte automatisée

- Conditions d'utilisation de marchespublics.gov.tn : **À compléter**
- Contenu de son fichier `robots.txt` : **À compléter**
- API ou données ouvertes : **À compléter**

Tant que ces points ne sont pas confirmés, les documents sont téléchargés à la main.

## Où figure la date limite

- TUNEPS l'affiche dans la liste des appels d'offres.
- Elle figure dans le cahier des charges pour doc01 (p. 1 et 5), doc03 (p. 8) et doc04 (p. 6).
- Elle n'a pas été trouvée dans doc02, qui renvoie à l'avis d'appel d'offres (p. 5).

Le cahier des charges seul ne suffit donc pas toujours à trouver cette date.

## Documents collectés

Les 12 documents sont dans `data/raw/`, hors de Git.

| Document | Pages | Format d'origine | Adresse source | Date de téléchargement |
|---|---|---|---|---|
| doc01_innorpi_2025 | 33 | PDF | À compléter | À compléter |
| doc02_oct_2025 | 33 | PDF | À compléter | À compléter |
| doc03_cimf_2026 | 40 | PDF | À compléter | À compléter |
| doc04_sgtbc_2025 | 28 | PDF | ecopark.tn (adresse exacte à compléter) | À compléter |
| doc05_ttn_2026 | 126 | PDF | À compléter | À compléter |
| doc06_presidence_2026 | 28 | PDF | À compléter | À compléter |
| doc07_anpr_2023 | 23 | PDF | À compléter | À compléter |
| doc08_oss_2024 | 25 | PDF | À compléter | À compléter |
| doc09_utm_2016 | 10 | PDF | À compléter | À compléter |
| doc10_equipement_2017 | 26 | PDF | À compléter | À compléter |
| doc11_domaines_2024 | 27 | Word (.docx), converti en PDF | À compléter | À compléter |
| doc12_cnss_2026 | 14 | PDF | https://www.marchespublics.gov.tn/fr/appels-doffres/Tender-102322 | 27/12/2026 |

**Conversion de doc11 :** ce document était un fichier Word. Il a été converti en PDF par Souha le 27/12/2026, avec l'outil suivant : **À compléter**. Le fichier Word d'origine est conservé. La pagination peut différer de celle du fichier Word : les pages citées sont celles du PDF.

**Limite, doc11 hors évaluation :** 19 de ses 27 pages sont surtout en arabe et aucun article n'y est reconnu, alors que le projet porte sur des documents en français. Il est remplacé par doc12 (CNSS, Tender-102322) dans le test. Ses fichiers sont conservés.

**Documents exclus du test :** doc01 à doc04 ont servi à comprendre les documents et à définir les champs. Ils ne feront jamais partie des documents de test.

## Décision à prendre avec l'encadrant (tâche 1.4)

Le téléchargement depuis TUNEPS exige un compte. Est-il accepté de constituer le corpus à la main, à partir de marchespublics.gov.tn et de sites d'organismes publics ?
