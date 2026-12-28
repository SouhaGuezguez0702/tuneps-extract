"""Appels aux modèles locaux d'Ollama. Rien ne sort de l'ordinateur.

Modèles à installer une fois : ollama pull embeddinggemma ; ollama pull mistral
"""
import hashlib
import json
import re
import time
import urllib.request

import annotations as A
from normalisation import normaliser, simple

EMBEDDINGS = "embeddinggemma"
LLM = "mistral"  # choisi sur le réglage : F1 0,71 contre 0,45 pour qwen3:1.7b (voir JOURNAL.md)
CONTEXTE = 8192  # taille maximale du texte lu par le LLM, en jetons
CACHE = A.RACINE / "data" / "cache_modeles"  # une même demande n'est calculée qu'une fois
TEMPS = {"calcul": 0.0}  # secondes de calcul des modèles, y compris celles déjà en cache

# Ce que le LLM doit chercher : résumé de docs/champs.md, sans exemple tiré des documents.
CONSIGNES = {
    "spec_processeur": "le processeur exigé pour l'ordinateur (modèle, génération, nombre de cœurs, fréquence en GHz)",
    "spec_ram": "la capacité de mémoire vive (RAM) installée dans l'ordinateur, en Go, sans la mémoire cache",
    "spec_stockage": "la capacité et le type de disque de l'ordinateur (Go ou To, SSD ou HDD)",
    "spec_ecran": "la taille de l'écran de l'ordinateur, en pouces, pas la résolution",
    "spec_systeme": "le système d'exploitation de l'ordinateur",
    "delai_livraison": "la durée maximale pour livrer le matériel, pas la validité des offres ni le délai de paiement",
    "penalite_taux": "le taux de la pénalité de retard et sa période (pourcentage ou pour mille, par jour)",
    "penalite_plafond": "le maximum du total des pénalités de retard, en pourcentage du marché",
    "garantie": "la durée de garantie du matériel, pas la retenue de garantie ni la caution",
    "criteres_evaluation": "la méthode de choix de l'offre : « moins-disant » si l'offre la moins chère et conforme "
                           "gagne, « notation technique et financière » si les offres reçoivent des notes",
    "date_limite": "la date et l'heure limites de réception des offres, pas la date d'ouverture des plis",
}

FORMATS = {
    "spec_processeur": "modèle, génération, nombre de cœurs et GHz, s'ils sont écrits",
    "spec_ram": "nombre suivi de Go", "spec_stockage": "nombre suivi de Go ou To, puis SSD ou HDD",
    "spec_ecran": "nombre suivi de pouces", "spec_systeme": "nom, version et nombre de bits, s'ils sont écrits",
    "delai_livraison": "nombre suivi de jours, semaines ou mois",
    "penalite_taux": "nombre suivi de % ou ‰, puis « par jour » ou « par semaine »",
    "penalite_plafond": "nombre suivi de %", "garantie": "nombre suivi de mois ou ans",
    "criteres_evaluation": "une des deux étiquettes", "date_limite": "date puis heure",
}

# Écritures reconnues pour chaque unité (texte en minuscules, sans accents)
UNITES = {"go": r"(?:go|gb)\b", "to": r"(?:to|tb)\b", "%": r"(?:%|pour cent\b)", "‰": r"(?:‰|pour mille\b|/\s*1000\b)",
          "jour": r"jours?\b", "semaine": r"semaines?\b", "mois": r"mois\b", "an": r"(?:ans?|annees?)\b",
          "pouce": r"(?:pouces?\b|\"|”|″|''|’’|′′)", "ghz": r"ghz\b", "coeur": r"coeurs?\b", "bit": r"bits?\b"}
DUREES = {"jour", "semaine", "mois", "an"}
UNITES_ATTENDUES = {"spec_ram": {"go", "to"}, "spec_stockage": {"go", "to"}, "spec_ecran": {"pouce"},
                    "delai_livraison": DUREES, "garantie": DUREES,
                    "penalite_taux": {"%", "‰"}, "penalite_plafond": {"%", "‰"}}


def ollama(route, corps):
    """Envoie une demande à Ollama, ou relit la réponse si la même demande a déjà été faite."""
    octets = json.dumps(corps).encode()
    fichier = CACHE / f"{hashlib.sha256(route.encode() + octets).hexdigest()[:24]}.json"
    if not fichier.exists():
        requete = urllib.request.Request(f"http://localhost:11434/api/{route}", octets,
                                         {"Content-Type": "application/json"})
        debut = time.perf_counter()
        with urllib.request.urlopen(requete, timeout=600) as reponse:
            contenu = json.load(reponse)
        CACHE.mkdir(parents=True, exist_ok=True)
        fichier.write_text(json.dumps({"secondes": time.perf_counter() - debut, "reponse": contenu}), encoding="utf-8")
    memoire = json.loads(fichier.read_text(encoding="utf-8"))
    TEMPS["calcul"] += memoire["secondes"]
    return memoire["reponse"]


def vecteurs(textes):
    """Transforme chaque texte en une liste de 768 nombres (vecteur) qui résume son sens."""
    return ollama("embed", {"model": EMBEDDINGS, "input": textes, "keep_alive": "2m"})["embeddings"]


def demander(champ, passages):
    """Pose la question au LLM ; il doit répondre en JSON : passage, citation, valeur."""
    valeur = {"type": "string"}
    if champ == "criteres_evaluation":
        valeur["enum"] = ["moins-disant", "notation technique et financière", ""]
    schema = {"type": "object", "required": ["numero", "citation", "valeur"], "properties": {
        "numero": {"type": "integer", "minimum": 0, "maximum": len(passages)},
        "citation": {"type": "string", "maxLength": 300}, "valeur": valeur}}
    textes = "\n\n".join(f"[Passage {i}]\n{p['texte']}" for i, p in enumerate(passages, start=1))
    question = (f"{textes}\n\nCherche {CONSIGNES[champ]}.\n"
                "S'il y a plusieurs ordinateurs, prends le premier.\n"
                "Réponds seulement à partir des passages ci-dessus :\n"
                "- numero : le numéro du passage qui contient la réponse ;\n"
                "- citation : la phrase ou la ligne qui le prouve, recopiée mot pour mot ;\n"
                f"- valeur : {FORMATS[champ]}.\n"
                "Si la réponse n'est pas écrite dans les passages, mets numero 0 et laisse citation et valeur vides.")
    r = ollama("chat", {
        "model": LLM, "stream": False, "think": False, "format": schema, "keep_alive": "2m",
        "options": {"temperature": 0, "seed": 0, "num_ctx": CONTEXTE, "num_predict": 250},
        "messages": [{"role": "system", "content": "Tu extrais des informations de cahiers des charges. Tu n'inventes rien."},
                     {"role": "user", "content": question}]})
    try:
        reponse = json.loads(r["message"]["content"])
    except json.JSONDecodeError:  # réponse coupée
        reponse = {"numero": 0, "citation": "", "valeur": "", "erreur": "JSON incomplet"}
    return reponse | {"jetons_lus": r.get("prompt_eval_count", 0)}


def mesures(texte):
    """« 1 To + 512 Go » -> {(1.0, "to"), (512.0, "go")}"""
    return {(float(m[1]), unite) for unite, ecriture in UNITES.items()
            for m in re.finditer(r"(\d+(?:\.\d+)?)\s*\)?\s*" + ecriture, simple(texte))}


def unites_presentes(texte):
    return {u for u, ecriture in UNITES.items() if re.search(r"(?<![a-z])" + ecriture, simple(texte))}


def unite_correcte(champ, valeur, citation):
    """L'unité de la valeur doit être écrite, et être celle de la citation."""
    dans_valeur, dans_citation = unites_presentes(valeur), unites_presentes(citation)
    attendues = UNITES_ATTENDUES.get(champ)
    if attendues and not dans_valeur & attendues:
        return False  # « 512 SSD » : 512 quoi ?
    if not dans_valeur <= dans_citation:
        return False  # unité jamais écrite dans la citation
    citees = mesures(citation)
    for nombre, unite in mesures(valeur):
        autres = {u for n, u in citees if n == nombre}
        if autres and unite not in autres:
            return False  # « 512 To » alors que la citation dit « 512 Go »
    return True


def verifier_reponse(champ, reponse, passages):
    """Contrôle automatique. Renvoie (verdict, passage source ou None)."""
    numero, citation, valeur = reponse["numero"], reponse["citation"].strip(), reponse["valeur"].strip()
    if not valeur or numero == 0:
        return "sans réponse", None
    # Le LLM se trompe parfois de numéro : on cherche la citation dans le passage annoncé, puis dans
    # les autres passages fournis. Si elle n'est dans aucun, la réponse est refusée.
    ordre = sorted(range(len(passages)), key=lambda i: i != numero - 1)
    source = next((passages[i] for i in ordre if A.simplifier(citation)
                   and A.passage_dans_page(citation, passages[i]["texte"])), None)
    if source is None:
        return "refus : citation absente des passages", None
    nombres = lambda t: {float(n.replace(",", ".")) for n in re.findall(r"\d+(?:[.,]\d+)?", t)}
    if not nombres(valeur) <= nombres(citation):
        return "refus : nombre absent de la citation", None
    if normaliser(champ, valeur) is None:  # par exemple une durée à la place d'une date
        return "refus : valeur d'un autre type", None
    if not unite_correcte(champ, valeur, citation):
        return "refus : unité absente ou différente", None
    return "ok", source
