class CoalitionAcheteurs:
    def __init__(self, acheteurs):
        self.acheteurs = acheteurs
        self.representant = acheteurs[0]
        self.offres = {}
        self.nb_tours_max = 6
        self.tour_actuel = 1
        self.progression_max = 1.10  # max +10% d'augmentation
        self.offre_initiale = None
        self.offre_actuelle = None

    def contraintes_compatibles(self):
        destinations = {a.destination for a in self.acheteurs}
        if len(destinations) > 1:
            print("❌ Destinations différentes, pas de coalition possible.")
            return False
        return True

    def exprimer_demande_commune(self):
        if not self.contraintes_compatibles():
            return None

        budget_total = sum(a.budget for a in self.acheteurs)
        destination = self.acheteurs[0].destination
        nb_acheteurs = len(self.acheteurs)

        print(f"\n📣 Coalition de {nb_acheteurs} acheteurs veut {nb_acheteurs} billets pour {destination} avec budget total {budget_total}€")
        return {
            "nb_billets": nb_acheteurs,
            "destination": destination,
            "budget_total": budget_total
        }

    def recevoir_offres(self, offres):
        self.offres = offres

    def négocier_groupe(self):
        if not self.offres:
            print("⚠ Aucune offre à négocier.")
            return

        for service, prix_unitaire in self.offres.items():
            nb = len(self.acheteurs)
            total = prix_unitaire * nb
            self.offre_initiale = total * 0.9  # propose 10% de moins
            self.offre_actuelle = self.offre_initiale
            print(f"\n🤝 Le représentant propose {round(self.offre_actuelle)}€ au lieu de {total}€ pour {nb} billets ({service})")
            return service, round(self.offre_actuelle), nb

    def ajuster_offre(self):
        """ Appelé à chaque tour pour augmenter l’offre (max +10%) """
        if self.tour_actuel >= self.nb_tours_max:
            print("⏳ Le représentant a atteint le nombre max de tentatives.")
            return None

        nouvelle_offre = min(
            self.offre_actuelle * 1.05,  # augmente de 5%
            self.offre_initiale * self.progression_max  # plafonné à +10% de l’offre initiale
        )

        self.tour_actuel += 1
        self.offre_actuelle = round(nouvelle_offre)
        print(f"🔄 Tour {self.tour_actuel} : nouvelle proposition = {self.offre_actuelle}€")
        return self.offre_actuelle

    def calculer_prochaine_offre(self):
        if self.tour_actuel >= self.nb_tours_max:
            return None
        return round(min(
            self.offre_actuelle * 1.05,
            self.offre_initiale * self.progression_max
        ))
