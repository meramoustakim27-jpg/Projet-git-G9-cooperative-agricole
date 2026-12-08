# Historique des ventes
ventes = []

def vendre_produit(code_produit, quantite_demandee, prix_au_kg, acheteur, stock_actuel):
    # Règle de gestion : On ne peut pas vendre plus que le stock disponible
    if quantite_demandee > stock_actuel.get(code_produit, 0):
        return "Erreur : Quantité insuffisante en stock !"
    
    if quantite_demandee <= 0:
        return "Erreur : La quantité doit être strictement positive."

    montant_total = quantite_demandee * prix_au_kg
    commission_cooperative = montant_total * 0.10 # Exemple : 10% de commission
    montant_agriculteurs = montant_total - commission_cooperative

    vente = {
        "produit": code_produit,
        "quantite": quantite_demandee,
        "acheteur": acheteur,
        "montant": montant_total
    }
    ventes.append(vente)
    
    return f"Vente réussie ! Montant total : {montant_total} FCFA. (Commission : {commission_cooperative} FCFA, À reverser : {montant_agriculteurs} FCFA)"

def bilan_saison():
    total = sum(v['montant'] for v in ventes)
    return f"\n--- Bilan de la saison ---\nNombre de ventes : {len(ventes)}\nChiffre d'affaires total : {total} FCFA"

