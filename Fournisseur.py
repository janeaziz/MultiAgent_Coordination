from Agent import Agent

class Fournisseur(Agent):
    def __init__(self, id, services, contraintes):
        super().__init__(id, contraintes, preferences=None)
        self.services = services  # {nom_service: prix_min}
        self.marge = 0.25  # marge initiale de 25%

    def agir(self):
        print(f"Fournisseur {self.id} attend des demandes.")

    def recevoir_demande(self, destination, nb_billets):
        offres = {}
        for service, prix_min in self.services.items():
            if destination in service:
                prix_initial = round(prix_min * (1 + self.marge))
                offres[service] = prix_initial
                print(f"Fournisseur {self.id} propose {service} à {prix_initial}€ (min = {prix_min}€) pour {nb_billets} billets.")
        return offres

    def accepter_ou_refuser(self, service, prix_total_proposé, nb_billets):
        prix_min = self.services.get(service)
        total_min = prix_min * nb_billets

        if prix_total_proposé >= total_min:
            print(f"✅ Fournisseur accepte l'offre de {prix_total_proposé}€ (min accepté = {total_min}€)")
        else:
            print(f"❌ Fournisseur refuse : minimum = {total_min}€, proposition = {prix_total_proposé}€")

    def négocier_avec_coalition(self, service, nb_billets, prix_initial, prix_min, prix_représentant):
        print(f"\n📨 Négociation entre Fournisseur (dur en affaires) et Représentant pour {nb_billets} billets ({service})")
        offre_fournisseur = prix_initial
        proposition = prix_représentant
        prix_min_total = prix_min * nb_billets

        tour = 1
        while True:
            print(f"\n🌀 Tour {tour}")
            print(f"Fournisseur propose : {offre_fournisseur}€")
            print(f"Représentant propose : {proposition}€")

            if proposition >= prix_min_total:
                if proposition >= offre_fournisseur:
                    print(f"✅ Accord trouvé à {proposition}€ !")
                    break
                else:
                    # Fournisseur "dur" : baisse de 5% max par tour
                    nouvelle_proposition = round(offre_fournisseur * 0.95)
                    if nouvelle_proposition < prix_min_total:
                        print(f"❌ Fournisseur refuse de descendre sous {prix_min_total}€ (prix min atteint)")
                        break
                    else:
                        offre_fournisseur = nouvelle_proposition
                        tour += 1
            else:
                print(f"❌ Rejet : la proposition {proposition}€ est en dessous du minimum total {prix_min_total}€")
                break
