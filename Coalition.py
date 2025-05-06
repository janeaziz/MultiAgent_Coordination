class CoalitionAcheteurs:
    def __init__(self, acheteurs):
        self.acheteurs = acheteurs
        self.representant = acheteurs[0]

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
        if not hasattr(self, "offres"):
            print("⚠ Aucune offre à négocier.")
            return

        for service, prix_unitaire in self.offres.items():
            nb = len(self.acheteurs)
            total = prix_unitaire * nb
            objectif = total - 100  # on veut une réduction de 100€
            print(f"\n🤝 Le représentant propose {objectif}€ au lieu de {total}€ pour {nb} billets ({service})")
            return service, objectif, nb
