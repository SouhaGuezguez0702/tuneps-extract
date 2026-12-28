"""Règles (expressions régulières) communes aux approches 1, 2 et 3.

appliquer(champ, texte) renvoie (valeur, extrait) ou None.
L'extrait est toujours recopié du texte : c'est la citation.
"""
import re

I = re.I | re.S
NOMBRE = r"\d+(?:[.,]\d+)?"
MOT = r"(?:un|une|deux|trois|quatre|cinq|six|dix|douze|quinze|vingt|trente|quarante|soixante)"
DUREE = rf"(?P<v>(?:\(?\b\d+|\b{MOT})\s*\)?\s*(?:jours?|semaines?|mois|ans?|années?)\b)"
TAUX = rf"(?P<v>{NOMBRE}\s*(?:%|‰|pour cent|pour mille|/\s*1000))"
SUITE = r"(?:[^.…]|\.(?=\S))"  # un caractère de la même phrase
MOIS = r"(?:janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre)"
DATE = (rf"(?P<v>(?:\d{{1,2}}\s*[/.\-]\s*\d{{1,2}}\s*[/.\-]\s*\d{{4}}|\d{{1,2}}(?:er)?\s+{MOIS}\s+\d{{4}})"
        r"(?:[\s.,]*[àa]?\s*\d{1,2}\s*[h:]\s*\.?\s*(?:\d{2})?)?)")
CAPACITE = r"\d+(?:[.,]\d+)?\s*(?:Go|To|GB|TB)\b(?!\s*/\s*s)"

# Pour chaque champ, les modèles sont essayés dans l'ordre. Le groupe « v » est la valeur.
MODELES = {
    "delai_livraison": [
        rf"délais?\s+(?:maxim\w+\s+|global\s+)?(?:de\s+livraison|d.exécution){SUITE}{{0,80}}?{DUREE}",
        rf"(?:livr|(?<!s.)exécut)(?:(?!paiement|caution|remplac|constitu){SUITE}){{0,200}}?délai{SUITE}{{0,60}}?{DUREE}"],
    "penalite_plafond": [
        rf"pénalité.*?(?P<cite>(?:plafon|excéder|dépasser|concurrence|maxim|limité){SUITE}{{0,100}}?{TAUX})"],
    "garantie": [
        rf"(?<!retenue de )(?<!caution de )\bgarantie?s?\b(?!\s+de\s+(?:la\s+)?bonne){SUITE}{{0,80}}?{DUREE}",
        rf"{DUREE}\s*(?:minimum|au moins)?\s*(?:de\s+)?garantie\b"],
    "date_limite": [
        rf"(?:date\s+limite|dernier\s+délai|au\s+plus\s+tard|avant\s+le)(?:(?!ouverture|décret|arrêté){SUITE}){{0,120}}?{DATE}"],
    "spec_ram": [
        rf"(?:mémoire|\bRAM\b)(?:(?!cache|extensib|graphique|disque|stockage).){{0,60}}?(?P<v>{CAPACITE})",
        rf"(?P<v>{CAPACITE})\s*(?:de\s+)?(?:RAM\b|DDR|\(?extensible)"],
    "spec_ecran": [r"(?P<v>\b[123]\d(?:[.,]\d+)?\s*(?:pouces|''|’’|\"|”|″))"],
    "spec_systeme": [
        r"(?P<v>Windows\s*\d+(?:\s*(?:Pro\w*|Famille))?)",
        r"(?P<v>[^\n]*système\s+d.exploitation[^\n]*(?:64|32)\s*bits[^\n]*)",
        r"(?P<v>[^\n]*(?:64|32)\s*bits[^\n]*système\s+d.exploitation[^\n]*)"],
}


def chercher(champ, texte):
    for modele in MODELES[champ]:
        if m := re.search(modele, texte, I):
            extrait = m["cite"] if "cite" in m.groupdict() else m[0]
            return m["v"], extrait


def penalite_taux(texte):
    if not re.search(r"pénalité", texte, I):
        return None
    for modele in (rf"{TAUX}{SUITE}{{0,120}}?par\s+(?P<p>demi-journée|jour|semaine)",
                   rf"(?:par|chaque)\s+(?P<p>demi-journée|jour|semaine){SUITE}{{0,150}}?{TAUX}"):
        if m := re.search(modele, texte, I):
            return f"{m['v']} par {m['p']}", m[0]


def criteres(texte):
    for etiquette, modele in (
            ("notation technique et financière", r"[^\n]*(?:mieux[\s-]+disant|note\s+(?:technique|financière)|pondér)[^\n]*"),
            ("moins-disant", r"[^\n]*(?:moins[\s-]+(?:disant|distant)|prix\s+le\s+plus\s+bas)[^\n]*")):
        if m := re.search(modele, texte, I):
            return etiquette, m[0]


def bloc(texte, debut, fin, taille=300):
    """Morceau de tableau qui commence au mot « debut » et s'arrête à la rubrique suivante."""
    for m in re.finditer(debut, texte, I):
        morceau = texte[m.start():m.start() + taille]
        arret = re.search(fin, morceau[len(m[0]):], I)
        yield morceau[:len(m[0]) + arret.start()] if arret else morceau


def assembler(morceau, modeles):
    """Réunit les éléments trouvés ; l'extrait va du début du bloc au dernier élément."""
    trouves = [m for modele in modeles if (m := re.search(modele, morceau, I))]
    if trouves:
        return ", ".join(m[0].strip() for m in trouves), morceau[:max(m.end() for m in trouves)]


def processeur(texte):
    for morceau in bloc(texte, r"processeur|\bCPU\b", r"carte\s+mère|mémoire\s+(?:vive|centrale)|disque|stockage"):
        # « Cœurs/threads 4/4 » ou « Nombre de cœurs 4 » : on remet le nombre devant
        resultat = assembler(morceau, [
            r"\b(?:i[3579]|Ryzen\s+\d|Ultra\s+\d)\b", r"\d+\s*(?:ème|eme|e|th)\s*gén\w*",
            r"\d+\s*c(?:œ|oe)urs", rf"{NOMBRE}\s*GHz"])
        if not resultat:
            continue
        valeur, extrait = resultat
        if not re.search(r"\d\s*c(?:œ|oe)urs", valeur, I):
            if m := re.search(r"c(?:œ|oe)urs(?:\s*/\s*threads)?\s*:?\s*(\d+)", morceau, I):
                valeur += f", {m[1]} cœurs"
                extrait = morceau[:max(len(extrait), m.end())]
        return valeur, extrait


def stockage(texte):
    for morceau in bloc(texte, r"disque|stockage|\bSSD\b", r"carte\s+(?:graphique|réseau)|réseau|port\s+de"):
        if re.search(CAPACITE, morceau, I):
            return assembler(morceau, [rf"{CAPACITE}(?:\s*\+\s*{CAPACITE})?", r"\bSSD\b|NVMe", r"\bHDD\b"])


SPECIALES = {"penalite_taux": penalite_taux, "criteres_evaluation": criteres,
             "spec_processeur": processeur, "spec_stockage": stockage}


def appliquer(champ, texte):
    reponse = SPECIALES[champ](texte) if champ in SPECIALES else chercher(champ, texte)
    if reponse:
        valeur, extrait = reponse
        debut = texte.find(extrait)
        fin = debut + len(extrait)
        # Citer des lignes entières : « Taille 23,8" » prouve plus que « 23,8" »
        debut = texte.rfind("\n", 0, debut) + 1
        fin = texte.find("\n", fin) if "\n" in texte[fin:] else len(texte)
        return valeur, texte[debut:fin]
