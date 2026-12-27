import json
from filtrer import analyser_annonce, modele_prioritaire
from alertes import envoyer_annonce

def traiter_annonce(annonce):
    titre = annonce["titre"]
    description = annonce.get("description", "")
    prix = float(annonce["prix"])

    if not analyser_annonce(titre, description, prix):
        return

    modeles = modele_prioritaire(titre, description)

    if modeles:
        annonce["modeles"] = ", ".join(modeles)
        envoyer_annonce(annonce)

if __name__ == "__main__":
    print("GPU Alert Bot démarré.")
    print("En attente d'une source autorisée d'annonces.")
