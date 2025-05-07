from Acheteur import Acheteur
from Fournisseur import Fournisseur
from Coalition import CoalitionAcheteurs
from idp_coalition import IDPCoalitionBuilder

# Créer les acheteurs
a1 = Acheteur(1, 200, ["Billet Lyon-Paris"], {
    "destination": "Paris",
    "dates": ("2024-04-15", "2024-04-20"),
    "compagnies_preferees": ["Air France"],
    "compagnies_refusees": []
})

a2 = Acheteur(2, 180, ["Billet Lyon-Paris"], {
    "destination": "Paris",
    "dates": ("2024-04-15", "2024-04-20"),
    "compagnies_preferees": ["Air France"],
    "compagnies_refusees": []
})

a3 = Acheteur(3, 220, ["Billet Lyon-Paris"], {
    "destination": "Paris",
    "dates": ("2024-04-15", "2024-04-20"),
    "compagnies_preferees": ["Air France"],
    "compagnies_refusees": []
})

# Créer plusieurs fournisseurs
fournisseur1 = Fournisseur(1, {
    "Billet Lyon-Paris": 200,
    "Billet Lyon-Dubai": 500
}, contraintes={})

fournisseur2 = Fournisseur(2, {
    "Billet Lyon-Paris": 210,
    "Billet Lyon-Dubai": 520
}, contraintes={})

fournisseur3 = Fournisseur(3, {
    "Billet Lyon-Paris": 195,
    "Billet Lyon-Dubai": 480
}, contraintes={})

fournisseurs = [fournisseur1, fournisseur2, fournisseur3]

# Construire la coalition optimale avec l'algorithme IDP
tous_les_acheteurs = [a1, a2, a3]
builder = IDPCoalitionBuilder(tous_les_acheteurs)
coalition_opt = builder.trouver_meilleure_coalition()
print("\U00002705 Coalition choisie automatiquement (IDP):", [a.id for a in coalition_opt])

coalition = CoalitionAcheteurs(coalition_opt)
demande = coalition.exprimer_demande_commune()

# Négociation avec chaque fournisseur
resultats_negociation = {}

for fournisseur in fournisseurs:
    offres = fournisseur.recevoir_demande(demande["destination"], demande["nb_billets"])
    coalition.recevoir_offres(offres)
    service, prix_propose, nb_billets = coalition.négocier_groupe()

    if service is None:
        continue

    prix_unitaire_min = fournisseur.services[service]
    prix_unitaire_initial = round(prix_unitaire_min * 1.25)
    prix_total_initial = prix_unitaire_initial * nb_billets

    prix_final = fournisseur.négocier_avec_coalition(
        service,
        nb_billets,
        prix_total_initial,
        prix_unitaire_min,
        prix_propose,
        coalition
    )

    if prix_final:
        resultats_negociation[fournisseur.id] = {
            "service": service,
            "prix": prix_final,
            "fournisseur": fournisseur
        }

# Choix final du fournisseur le moins cher
if resultats_negociation:
    meilleur = min(resultats_negociation.items(), key=lambda x: x[1]["prix"])
    id_gagnant, infos = meilleur
    print(f"\n\U0001F3C6 Meilleur accord trouvé avec le fournisseur {id_gagnant} pour {infos['service']} à {infos['prix']}€")
else:
    print("\u274C Aucun accord accepté avec aucun fournisseur.")
