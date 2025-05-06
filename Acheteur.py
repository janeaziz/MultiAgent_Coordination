from Agent import Agent

class Acheteur(Agent):
    def __init__(self, id, budget, preferences, contraintes):
        super().__init__(id, contraintes, preferences)
        self.budget = budget
        self.offres_reçues = {}
        self.destination = contraintes.get("destination")
        self.dates = contraintes.get("dates")
        self.refus = contraintes.get("compagnies_refusées", [])
        self.preferees = contraintes.get("compagnies_preferees", [])

    def agir(self):
        print(f"Acheteur {self.id} recherche des offres.")

    def exprimer_demande(self):
        if self.dates:
            print(f"Acheteur {self.id} souhaite aller à {self.destination} entre {self.dates[0]} et {self.dates[1]} avec un budget de {self.budget}€.")
        else:
            print(f"Acheteur {self.id} souhaite aller à {self.destination} avec un budget de {self.budget}€.")

        return {
            "destination": self.destination,
            "dates": self.dates,
            "budget": self.budget,
            "compagnies_refusées": self.refus,
            "compagnies_preferees": self.preferees
        }

    def recevoir_offres(self, offres):
        self.offres_reçues = offres

    def négocier(self):
        for service, prix in self.offres_reçues.items():
            if prix <= self.budget:
                print(f"Acheteur {self.id} accepte l'offre pour {service} à {prix}€.")
            else:
                contre_offre = min(prix * 0.9, self.budget)
                print(f"Acheteur {self.id} propose {contre_offre}€ pour {service}.")
                return service, contre_offre
        return None, None
