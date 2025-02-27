from Agent import Agent  # Importe correctement la classe Agent


class Fournisseur(Agent):
    def __init__(self, id, services, contraintes):
        super().__init__(id, contraintes, preferences=None)
        self.services = services  # Dictionnaire {nom_service: prix_min}

    def agir(self):
        print(f"Fournisseur {self.id} met en vente ses services.")

    def proposer_offres(self):
        return self.services  # Retourne les services proposés
