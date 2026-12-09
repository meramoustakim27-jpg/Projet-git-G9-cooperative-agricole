import json

def charger_donnees():
    with open('data/donnees.json', 'r') as f:
        return json.load(f)

def sauvegarder_donnees(donnees):
    with open('data/donnees.json', 'w') as f:
        json.dump(donnees, f, indent=4)

def ajouter_agriculteur(donnes, identifiant, nom, village):
    for agri in donnees['agriculteurs']:
        if agri['identifiant'] == identifiant:
            return "Erreur : Cet identifiant existe déja."
    donnees['agriculteurs'].append({"idenfiant": identifiant, "nom": nom, "village": village})
    sauvegarder_donnees(donnees)
    return f"Agriculteur {nom} ajouté avec succés."

def lister_agriculteurs(donnees):
    if not donnees['agriculteurs']:
        return "Aucun agriculteur enregistré."
    res = "\n--- Liste des agriculteurs ---\n"
    for a in donnees['agriculteurs']:
        res += f"ID: {a['identifiant']} | Nom: {a['nom']} | Village: {a['village']}\n"
    return res

def rechercher_par_village(donnees, village):
    res = f"\n--- Agriculteurs du village {village} ---\n"
    trouve = False
    for a in donnees['agriculteurs']:
        if a['village'].lower() == village.lower():
            res += f"ID: {a['identifiant']} | Nom: {a['nom']}\n"
            trouve = True
    return res if trouve else "Aucun agriculteur dans ce village."

def cumul_production(donnes, id_agriculteur):
    total = 0
    for r in donnees['recoltes']:
        if r['agriculteur'] == id_agriculteur:
            total += r['quantite']
    return f"production totale de l'agriculteur {id_agriculteur} : {total} kg."                        
