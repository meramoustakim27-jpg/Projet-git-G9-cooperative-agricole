import module_a
import module_b
import module_c

def menu():
    while True:
        print("\n=== COOPÉRATIVE AGRICOLE G9 ===")
        print("1. [Module A] Ajouter un agriculteur")
        print("2. [Module A] Lister les agriculteurs")
        print("3. [Module B] Enregistrer une récolte")
        print("4. [Module B] Afficher le stock")
        print("5. [Module C] Vendre un produit")
        print("6. [Module C] Bilan de la saison")
        print("0. Quitter")
        
        choix = input("Votre choix : ")
        
        if choix == "1":
            
            print("Appel de la fonction d'ajout du module A") 
            
            
        elif choix == "2":
            print("Appel de la fonction de liste du module A")
          
            
        elif choix == "3":
            print("Appel de la fonction de récolte du module B")
            
            
        elif choix == "4":
            print("Appel de la fonction de stock du module B")
            
            
        elif choix == "5":
            print("Appel de la fonction de vente du module C")
            
            
        elif choix == "6":
            print("Appel de la fonction de bilan du module C")
            
            
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

if __name__ == "__main__":
    menu()
