from Fournisseur import Fournisseur
from Acheteur import Acheteur

# Création des agents
fournisseur1 = Fournisseur(1, {"Billet Lyon-Paris": 150, "Billet Lyon-Dubai": 500}, contraintes={})
acheteur1 = Acheteur(1, budget=200, preferences=["Lyon-Paris"], contraintes={})

# Simulation d’interaction
offres = fournisseur1.proposer_offres()
acheteur1.recevoir_offres(offres)
acheteur1.négocier()
