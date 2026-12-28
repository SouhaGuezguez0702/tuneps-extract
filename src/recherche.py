"""Recherche BM25 : classer les passages d'un document pour chaque champ."""
import math
import re
from collections import Counter

from normalisation import simple

# Une question par champ, avec le vocabulaire habituel des cahiers des charges.
REQUETES = {
    "spec_processeur": "ordinateur processeur génération coeurs fréquence GHz",
    "spec_ram": "ordinateur mémoire vive RAM installée capacité Go DDR4",
    "spec_stockage": "ordinateur disque dur SSD stockage capacité Go To",
    "spec_ecran": "ordinateur écran moniteur taille pouces résolution",
    "spec_systeme": "ordinateur système d'exploitation Windows licence 64 bits",
    "delai_livraison": "délai de livraison exécution jours à compter de la notification ordre de service",
    "penalite_taux": "pénalités de retard taux par jour de retard",
    "penalite_plafond": "pénalités de retard plafond maximum montant du marché",
    "garantie": "délai de garantie du matériel ans pièces main d'oeuvre",
    "criteres_evaluation": "évaluation des offres méthodologie moins disant conforme techniquement",
    "date_limite": "date limite de réception des offres au plus tard heure",
}
MOTS_VIDES = set("a au aux ce ces d dans de des du en est et il l la le les leur ou par pour qu que qui "
                 "sa se ses son sur un une".split())
K1, B = 1.5, 0.75  # réglages habituels de BM25


def mots(texte):
    """Mots en minuscules, sans accents, sans mots vides ni « s » final."""
    return [m.rstrip("s") or m for m in re.findall(r"\w+", simple(texte)) if m not in MOTS_VIDES]


def classer_bm25(requete, passages):
    """Renvoie les passages du plus proche au moins proche de la requête."""
    sacs = [Counter(mots(p["texte"])) for p in passages]
    longueurs = [sum(s.values()) for s in sacs]
    moyenne = sum(longueurs) / len(sacs)

    def score(sac, longueur):
        total = 0
        for mot in set(mots(requete)):
            n = sum(mot in s for s in sacs)  # nombre de passages qui contiennent le mot
            rarete = math.log(1 + (len(sacs) - n + 0.5) / (n + 0.5))
            total += rarete * sac[mot] * (K1 + 1) / (sac[mot] + K1 * (1 - B + B * longueur / moyenne))
        return total

    scores = [score(s, l) for s, l in zip(sacs, longueurs)]
    return [passages[i] for i in sorted(range(len(passages)), key=lambda i: -scores[i])]
