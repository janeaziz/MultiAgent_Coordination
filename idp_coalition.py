# Nouveau fichier : idp_coalition.py
from itertools import combinations

class IDPCoalitionBuilder:
    def __init__(self, acheteurs):
        self.acheteurs = acheteurs

    def valeur_coalition(self, coalition):
        total_budget = sum(a.budget for a in coalition)
        taille = len(coalition)
        # Bonus coopératif : 10€ par membre
        return total_budget + (10 * taille)

    def trouver_meilleure_coalition(self):
        meilleures = []
        meilleure_valeur = float('-inf')

        for r in range(2, len(self.acheteurs)+1):
            for group in combinations(self.acheteurs, r):
                valeur = self.valeur_coalition(group)
                if valeur > meilleure_valeur:
                    meilleure_valeur = valeur
                    meilleures = [group]
                elif valeur == meilleure_valeur:
                    meilleures.append(group)

        # Retourne la première meilleure coalition trouvée
        return list(meilleures[0]) if meilleures else []
