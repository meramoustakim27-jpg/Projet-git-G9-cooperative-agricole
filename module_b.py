recoltes = []

def enregistrer_recolte(id_agriculteur, code_produit, quantite_kg, date):
    if quantite_kg <= 0:
        return "Erreur : La quantité doit être strictement positive."
    
    recolte = {
        "agriculteur": id_agriculteur,
        "produit": code_produit,
        "quantite": quantite_kg,
        "date": date
    }
    recoltes.append(recolte)
    return f"Récolte de {quantite_kg}kg de {code_produit} enregistrée pour l'agriculteur {id_agriculteur}."

def afficher_stock_par_produit():
    stock = {}
    for r in recoltes:
        produit = r['produit']
        stock[produit] = stock.get(produit, 0) + r['quantite']
    
    resultat = "\n--- État du Stock ---\n"
    for produit, qte in stock.items():
        resultat += f"Produit {produit} : {qte} kg disponibles\n"
    return resultat if stock else "Le stock est vide."
