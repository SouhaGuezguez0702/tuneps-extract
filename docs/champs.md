# Définition des champs et règles d'annotation

Tous les exemples de cette page sont inventés. Six champs, répartis sur 11 lignes par document, pour n'avoir qu'une seule valeur par ligne.

## Les champs

| Champ | Nom dans le CSV | Ce qu'on note | Exemple | À ne pas confondre avec |
|---|---|---|---|---|
| Spécifications | `spec_processeur` | Modèle, génération, cœurs ou fréquence exigés | i3 10ème génération | Processeur d'une imprimante |
| | `spec_ram` | Mémoire installée | 4 Go DDR3 | Extension possible, mémoire cache |
| | `spec_stockage` | Capacité et type de disque | 256 Go SSD | |
| | `spec_ecran` | Taille de l'écran | 19 pouces | Résolution |
| | `spec_systeme` | Système d'exploitation | Linux 64 bits | Logiciels bureautiques |
| Délai de livraison | `delai_livraison` | Durée maximale pour livrer | 75 jours | Validité des offres, délai de paiement |
| Pénalités de retard | `penalite_taux` | Taux et période | 0,3 % par jour | Taux d'actualisation des prix |
| | `penalite_plafond` | Maximum des pénalités | 8 % | Cautionnement, retenue de garantie |
| Garantie | `garantie` | Durée de garantie du matériel | 5 ans | Retenue de garantie, caution |
| Critères d'évaluation | `criteres_evaluation` | `moins-disant`, `notation technique et financière` ou `autre : ...` | moins-disant | Conditions de participation |
| Date limite de dépôt | `date_limite` | Date, et heure si elle est donnée | 03/02/2020 09:30 | Date d'ouverture des plis |

## Quel matériel, quelle valeur ?

- **Spécifications** : le premier ordinateur du document, de bureau ou portable. Tout-en-un accepté. Serveurs, imprimantes et écrans seuls exclus.
- **Délai et garantie différents selon les lots** : prendre ceux du lot, puis de l'article, de ce premier ordinateur. S'il n'y a rien de propre à lui, prendre la clause générale.
- **Valeur répétée** : citer le passage le plus complet. **Valeurs contradictoires** : garder celle qui est propre à l'ordinateur, sinon la première du document, et noter le cas à part pour la liste des erreurs.
- **Réponse partielle** : noter seulement ce qui est écrit, sans compléter ni déduire.
- **Passage en arabe** : le copier tel quel, et noter la valeur en français.

## Le statut

| Statut | Quand | Valeur | Article, page, passage |
|---|---|---|---|
| `présent` | La valeur est écrite dans le document | Remplie | Remplis |
| `renvoi` | Le document renvoie à une autre pièce qui n'est pas dans le PDF (« voir l'avis ») | Vide | Remplis |
| `à remplir` | La case est vide ou « à préciser » par le soumissionnaire | Vide | Remplis |
| `absent` | Rien dans tout le document | Vide | Vides |

Si l'article renvoie à une annexe du même PDF, aller chercher la valeur dans l'annexe : le statut est alors `présent`.

## La source

- **Page** : le rang de la page dans le PDF, pas le numéro imprimé.
- **Article** : le nom donné dans `data/passages/docXX.txt`, par exemple `CCAP art. 9`. Le numéro seul ne suffit pas, car la numérotation recommence dans chaque cahier. Écrire `-` s'il n'y a pas d'article.
- **Passage** : le plus court extrait qui prouve la valeur, copié depuis `data/passages/docXX.txt`. Dans un tableau, copier le libellé et la valeur. Pour sauter du texte : `début [...] fin`, sur la même page.

Sigles : CCAO, conditions d'appel d'offres ; CCAP, clauses administratives ; CCTP, clauses techniques.
