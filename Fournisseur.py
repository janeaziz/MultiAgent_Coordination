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

    def négocier_avec_coalition(self, service, nb_billets, prix_initial, prix_min, prix_représentant, coalition):
        print(f"\n📨 Négociation entre Fournisseur (dur en affaires) et Représentant pour {nb_billets} billets ({service})")
        offre_fournisseur = prix_initial
        proposition = prix_représentant
        prix_min_total = prix_min * nb_billets

        tour = 1
        max_tours = 6

        while True:
            print(f"\n🔁 Tour {tour}")
            print(f"Fournisseur propose : {offre_fournisseur}€")
            print(f"Représentant propose : {proposition}€")

            if proposition >= offre_fournisseur:
                print(f"✅ Accord trouvé à {proposition}€ !")
                return proposition  # <- retour si accord immédiat

            if offre_fournisseur <= prix_min_total:
                print(f"❌ Fournisseur refuse de descendre sous {prix_min_total}€ (prix min atteint)")
                return None  # <- refus ferme

            # Prévoir la future proposition du représentant
            prochaine_proposition = coalition.calculer_prochaine_offre()

            if prochaine_proposition is None:
                print("⏳ Le représentant ne peut plus améliorer son offre (plafond atteint).")
                return None


            # Si le fournisseur propose déjà un meilleur prix, on accepte
            if offre_fournisseur <= prochaine_proposition:
                print(f"✅ Accord trouvé à {offre_fournisseur}€ (avant nouvelle proposition du représentant) !")
                return offre_fournisseur  # <- retour si offre fournisseur est bonne

            # Sinon, on met à jour la proposition du représentant
            nouvelle_proposition = prochaine_proposition
            if nouvelle_proposition is None or coalition.tour_actuel >= coalition.nb_tours_max:
                print("⏳ Nombre max de tours atteint ou offre impossible.")
                return None  # <- échec de la négociation

            print(f"🔁 Tour {tour + 1} : nouvelle proposition = {nouvelle_proposition}€")
            proposition = nouvelle_proposition
            coalition.offre_actuelle = nouvelle_proposition
            coalition.tour_actuel += 1

            # Fournisseur baisse un peu sa propre proposition
            nouvelle_offre_fournisseur = round(offre_fournisseur * 0.95)
            if nouvelle_offre_fournisseur < prix_min_total:
                print(f"❌ Fournisseur refuse de descendre sous {prix_min_total}€ (prix min atteint)")
                return None  # <- refus ferme
            offre_fournisseur = nouvelle_offre_fournisseur
            tour += 1
