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

        self.offre_initiale = self.budget
        self.tour_actuel = 1
        self.nb_tours_max = 6
        self.offre_actuelle = self.budget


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
    
    def calculer_prochaine_offre(self):
        if not hasattr(self, "tour_actuel"):
            self.tour_actuel = 1
            self.nb_tours_max = 6
            self.offre_initiale = self.budget
            self.offre_actuelle = self.budget

        if self.tour_actuel >= self.nb_tours_max:
            print("⏳ Nombre max de tours atteint")
            return None
        
        if round(self.offre_actuelle * 1.05) > round(self.budget * 1.10):
            print("⏳ Impossible d'augmenter davantage l'offre (plafond de +10% atteint).")
            return None

        nouvelle = min(round(self.offre_actuelle * 1.05), round(self.budget * 1.10))
        self.tour_actuel += 1
        self.offre_actuelle = nouvelle
        return nouvelle


