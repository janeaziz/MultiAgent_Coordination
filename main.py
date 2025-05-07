from Acheteur import Acheteur
from Fournisseur import Fournisseur
from Coalition import CoalitionAcheteurs
from idp_coalition import IDPCoalitionBuilder


# Créer les acheteurs
a1 = Acheteur(1, 200, ["Billet Lyon-Paris"], {
    "destination": "Paris",
    "dates": ("2024-04-15", "2024-04-20"),
    "compagnies_preferees": ["Air France"],
    "compagnies_refusées": []
})

a2 = Acheteur(2, 180, ["Billet Lyon-Paris"], {
    "destination": "Paris",
    "dates": ("2024-04-15", "2024-04-20"),
    "compagnies_preferees": ["Air France"],
    "compagnies_refusées": []
})

a3 = Acheteur(3, 220, ["Billet Lyon-Paris"], {
    "destination": "Paris",
    "dates": ("2024-04-15", "2024-04-20"),
    "compagnies_preferees": ["Air France"],
    "compagnies_refusées": []
})


# Créer un fournisseur
fournisseur = Fournisseur(1, {
    "Billet Lyon-Paris": 200,
    "Billet Lyon-Dubai": 500
}, contraintes={})

# Former la coalition
#coalition = CoalitionAcheteurs([a1, a2, a3])
# Construire la coalition optimale avec l'algorithme IDP
tous_les_acheteurs = [a1, a2, a3]
builder = IDPCoalitionBuilder(tous_les_acheteurs)
coalition_opt = builder.trouver_meilleure_coalition()
print("✅ Coalition choisie automatiquement (IDP):", [a.id for a in coalition_opt])

coalition = CoalitionAcheteurs(coalition_opt)

demande = coalition.exprimer_demande_commune()

# Fournisseur répond à la demande
offres = fournisseur.recevoir_demande(demande["destination"], demande["nb_billets"])
coalition.recevoir_offres(offres)

# Négociation initiale
service, prix_proposé, nb_billets = coalition.négocier_groupe()

# Récupérer les infos côté fournisseur
prix_unitaire_min = fournisseur.services[service]
prix_unitaire_initial = round(prix_unitaire_min * 1.25)
prix_total_initial = prix_unitaire_initial * nb_billets

# Lancer négociation dynamique avec stratégie IDP/IP (partage d’info)
fournisseur.négocier_avec_coalition(
    service,
    nb_billets,
    prix_total_initial,
    prix_unitaire_min,
    prix_proposé,
    coalition  # on passe l’objet coalition pour qu’il ajuste l’offre à chaque tour
)

