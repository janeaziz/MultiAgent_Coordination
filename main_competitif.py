from Acheteur import Acheteur
from Fournisseur import Fournisseur

# === Acheteurs ===
a1 = Acheteur(1, 250, ["Billet Lyon-Paris"], {
    "destination": "Paris",
    "dates": ("2024-04-15", "2024-04-20"),
    "compagnies_preferees": ["Air France"],
    "compagnies_refusées": []
})

a2 = Acheteur(2, 230, ["Billet Lyon-Paris"], {
    "destination": "Paris",
    "dates": ("2024-04-15", "2024-04-20"),
    "compagnies_preferees": ["Air France"],
    "compagnies_refusées": []
})

a3 = Acheteur(3, 260, ["Billet Lyon-Paris"], {
    "destination": "Paris",
    "dates": ("2024-04-15", "2024-04-20"),
    "compagnies_preferees": ["Air France"],
    "compagnies_refusées": []
})

acheteurs = [a1, a2, a3]

# === Fournisseurs ===
fournisseur1 = Fournisseur(1, {
    "Billet Lyon-Paris": 210  # ← Prix minimum plus bas
}, contraintes={})

fournisseur2 = Fournisseur(2, {
    "Billet Lyon-Paris": 220
}, contraintes={})

fournisseurs = [fournisseur1, fournisseur2]

# === Négociation compétitive ===
for acheteur in acheteurs:
    print(f"\n=== Acheteur {acheteur.id} ===")
    demande = acheteur.exprimer_demande()
    meilleur_accord = None
    meilleur_fournisseur = None

    for fournisseur in fournisseurs:
        offres = fournisseur.recevoir_demande(demande["destination"], 1)
        if not offres:
            continue

        for service, prix in offres.items():
            print(f"Acheteur {acheteur.id} propose {acheteur.budget}€ pour {service}.")
            print(f"{fournisseur.id=} : négociation pour {service}...")

            accord = fournisseur.négocier_avec_coalition(
                service,
                1,
                prix,
                fournisseur.services[service],
                acheteur.budget,
                acheteur
            )

            if accord:
                if meilleur_accord is None or accord < meilleur_accord:
                    meilleur_accord = accord
                    meilleur_fournisseur = fournisseur
                    break  # ← On peut arrêter après 1 accord réussi

    if meilleur_accord:
        print(f"✅ Acheteur {acheteur.id} achète à {meilleur_fournisseur.id=} pour {meilleur_accord}€")
    else:
        print(f"❌ Acheteur {acheteur.id} n’a pas trouvé d’accord.")
