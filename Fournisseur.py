from Agent import Agent

class Fournisseur(Agent):
    def __init__(self, id, services, contraintes):
        super().__init__(id, contraintes, preferences=None)
        self.services = services  # Dictionnaire {nom_service: prix_min}

    def agir(self):
        print(f"Fournisseur {self.id} attend des demandes.")

    def recevoir_demande(self, preferences, budget):
        offres = {}
        for service, prix in self.services.items():
            if service in preferences:
                print(f"Fournisseur {self.id} propose {service} à {prix}€.")
                offres[service] = prix
        return offres  # Retourne les offres adaptées

    def répondre_négociation(self, service, prix_proposé):
        prix_minimum = self.services.get(service, float('inf'))
        if prix_proposé >= prix_minimum:
            print(f"Fournisseur {self.id} accepte l'offre de {prix_proposé}€ pour {service}.")
        else:
            print(f"Fournisseur {self.id} refuse l'offre. Prix minimum = {prix_minimum}€.")
