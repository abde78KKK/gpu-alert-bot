import json
import re

with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

MODELES = config["modeles_prioritaires"]
BUDGET = config["budget_max"]

EXCLUS = [
    "pour pièces", "hs", "en panne",
    "défectueuse", "pc gamer", "ordinateur complet"
]

def analyser_annonce(titre, description, prix):
    texte = (titre + " " + description).lower()

    if prix <= 0 or prix > BUDGET:
        return False

    if any(mot in texte for mot in EXCLUS):
        return False

    mots_gpu = [
        "rtx", "gtx", "rx ", "radeon",
        "geforce", "carte graphique"
    ]

    return any(mot in texte for mot in mots_gpu)

def modele_prioritaire(titre, description):
    texte = (titre + " " + description).lower()
    return [
        modele for modele in MODELES
        if modele.lower() in texte
    ]
