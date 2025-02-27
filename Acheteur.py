from Agent import Agent

class Acheteur(Agent):
    def __init__(self, id, budget, preferences, contraintes):
        super().__init__(id, contraintes, preferences)
        self.budget = budget
        self.offres_reçues = {}

    def agir(self):
        print(f"Acheteur {self.id} recherche des offres.")

    def exprimer_demande(self):
        print(f"Acheteur {self.id} cherche un service pour {self.preferences} avec un budget de {self.budget}€.")
        return self.preferences, self.budget  # Retourne les besoins à communiquer aux fournisseurs

    def recevoir_offres(self, offres):
        self.offres_reçues = offres

    def négocier(self):
        for service, prix in self.offres_reçues.items():
            if prix <= self.budget:
                print(f"Acheteur {self.id} accepte l'offre pour {service} à {prix}€.")
            else:
                contre_offre = min(prix * 0.9, self.budget)  # Propose 90% du prix ou budget max
                print(f"Acheteur {self.id} propose {contre_offre}€ pour {service}.")
                return service, contre_offre  # Retourne la contre-offre pour le fournisseur
        return None, None  # Si aucune offre n'est négociée
