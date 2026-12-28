"""Mettre les valeurs sous une forme unique, pour comparer « 0,1 % » et « 1 ‰ ».

normaliser(champ, valeur) renvoie une forme comparable, ou None si rien n'est reconnu.
"""
import re
import unicodedata

NOMBRES = {"un": 1, "une": 1, "deux": 2, "trois": 3, "quatre": 4, "cinq": 5, "six": 6, "sept": 7,
           "huit": 8, "neuf": 9, "dix": 10, "douze": 12, "quinze": 15, "vingt": 20, "trente": 30,
           "quarante": 40, "quarante cinq": 45, "soixante": 60, "quatre vingt dix": 90, "cent vingt": 120}
JOURS = {"jour": 1, "semaine": 7, "mois": 30, "an": 360, "annee": 360}  # 1 an = 12 mois de 30 jours
MOIS = ["janvier", "fevrier", "mars", "avril", "mai", "juin", "juillet", "aout",
        "septembre", "octobre", "novembre", "decembre"]


def simple(texte):
    """Minuscules, sans accents, espaces simples, virgule décimale changée en point."""
    texte = unicodedata.normalize("NFKD", texte.lower().replace("œ", "oe"))
    texte = "".join(c for c in texte if not unicodedata.combining(c))
    texte = re.sub(r"(?<=\d),(?=\d)", ".", texte)
    return re.sub(r"\s+", " ", texte).strip()


def duree(t):
    """« trois mois », « 90 jours » -> 90 (en jours)"""
    unite = r"\s*\)?\s*(jour|semaine|mois|an|annee)s?\b"
    if m := re.search(r"(\d+)" + unite, t):
        return int(m[1]) * JOURS[m[2]]
    mots = "|".join(sorted(NOMBRES, key=len, reverse=True))
    if m := re.search(rf"\b({mots})" + unite, t.replace("-", " ")):
        return NOMBRES[m[1]] * JOURS[m[2]]


def date(t):
    """« 10 novembre 2025 à 16H30 » -> « 2025-11-10 16:30 »"""
    if m := re.search(r"(\d{1,2})\s*[/.\-]\s*(\d{1,2})\s*[/.\-]\s*(\d{4})", t):
        jour, mois, annee = int(m[1]), int(m[2]), int(m[3])
    elif m := re.search(rf"(\d{{1,2}})(?:er)?\s+({'|'.join(MOIS)})\s+(\d{{4}})", t):
        jour, mois, annee = int(m[1]), MOIS.index(m[2]) + 1, int(m[3])
    else:
        return None
    heure = re.match(r"[\s.,a]*(\d{1,2})\s*[h:]\s*\.?\s*(\d{2})?", t[m.end():])
    fin = f" {int(heure[1]):02}:{heure[2] or '00'}" if heure else ""
    return f"{annee}-{mois:02}-{jour:02}{fin}"


def taux(t):
    """« 0,1 % » et « 1 ‰ » -> 0.1 (en %)"""
    if m := re.search(r"(\d+(?:\.\d+)?)\s*(%|‰|pour cent|pour mille|/\s*1000)", t):
        return round(float(m[1]) / (1 if m[2] in ("%", "pour cent") else 10), 4)


def capacites(t):
    """« 1 To », « 1000 Go » -> {1000} (en Go)"""
    return {float(n) * (1000 if u[0] == "t" else 1)
            for n, u in re.findall(r"(\d+(?:\.\d+)?)\s*(to|tb|go|gb)\b", t)}


def morceaux(t, modeles):
    """Garde seulement les éléments reconnus : « 6 coeurs, 4.4 GHz » -> {("coeurs", "6"), ("ghz", "4.4")}"""
    return frozenset((nom, m[1]) for nom, modele in modeles.items() if (m := re.search(modele, t)))


PROCESSEUR = {"modele": r"\b(i[3579]|ryzen \d|ultra \d)\b",
              "generation": r"(\d+)\s*(?:eme|e|th)\s*gen",
              "coeurs": r"(\d+)(?:/\d+)?\s*coeurs",
              "ghz": r"(\d+(?:\.\d+)?)\s*ghz"}
SYSTEME = {"famille": r"\b(windows|linux|ubuntu|macos)", "version": r"windows\s*(\d+)",
           "edition": r"\b(pro)", "bits": r"(64|32)\s*bits"}


def normaliser(champ, valeur):
    t = simple(valeur)
    if champ in ("delai_livraison", "garantie"):
        return duree(t)
    if champ == "date_limite":
        return date(t)
    if champ == "penalite_plafond":
        return taux(t)
    if champ == "penalite_taux":
        periode = re.search(r"demi-journee|jour|semaine|mois", t)
        return (taux(t), periode[0]) if taux(t) is not None and periode else None
    if champ == "spec_ram":  # la capacité seule : le type (DDR4) n'est pas toujours annoté
        return frozenset(capacites(t)) or None
    if champ == "spec_stockage":
        types = {k for k in ("ssd", "hdd") if k in t} | ({"ssd"} if "nvme" in t else set())
        return frozenset(capacites(t) | types) or None
    if champ == "spec_ecran":
        m = re.search(r"\d+(?:\.\d+)?", t)
        return float(m[0]) if m else None
    if champ == "spec_processeur":  # « 64 bits » et threads ignorés : absents de docs/champs.md
        return morceaux(t, PROCESSEUR) or None
    if champ == "spec_systeme":
        return morceaux(t, SYSTEME) or None
    return t or None  # criteres_evaluation : étiquette fixe
