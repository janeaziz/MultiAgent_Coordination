from Agent import Agent  # Importe correctement la classe Agent


class Acheteur(Agent):
    def __init__(self, id, budget, preferences, contraintes):
        super().__init__(id, contraintes, preferences)
        self.budget = budget
        self.offres_reçues = {}

    def agir(self):
        print(f"Acheteur {self.id} recherche des offres.")

    def recevoir_offres(self, offres):
        self.offres_reçues = offres

    def négocier(self):
        for service, prix in self.offres_reçues.items():
            if prix <= self.budget:
                print(f"Acheteur {self.id} accepte l'offre pour {service}.")
            else:
                print(f"Acheteur {self.id} négocie pour {service}.")
