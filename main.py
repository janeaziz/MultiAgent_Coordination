from Fournisseur import Fournisseur
from Acheteur import Acheteur

# Création des agents
fournisseur1 = Fournisseur(1, {"Billet Lyon-Paris": 220, "Billet Lyon-Dubai": 500}, contraintes={})
acheteur1 = Acheteur(1, budget=200, preferences=["Billet Lyon-Paris"], contraintes={})

# Processus de négociation
preferences, budget = acheteur1.exprimer_demande()  # L'acheteur exprime son besoin
offres = fournisseur1.recevoir_demande(preferences, budget)  # Le fournisseur propose une offre
acheteur1.recevoir_offres(offres)  # L'acheteur reçoit les offres

# L'acheteur négocie si nécessaire
service, prix_proposé = acheteur1.négocier()
if service:
    fournisseur1.répondre_négociation(service, prix_proposé)  # Le fournisseur répond à la négociation
