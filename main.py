taches = [
    {"texte": "Faire les courses", "fait": False},
    {"texte": "Réviser le cours", "fait": False},
    {"texte": "Appeler un ami", "fait": True},
]


def afficher(filtre="toutes"):
    print()
    trouve = False
    for i, tache in enumerate(taches, start=1):
        if filtre == "afaire" and tache["fait"]:
            continue
        if filtre == "terminees" and not tache["fait"]:
            continue
        marque = "[x]" if tache["fait"] else "[ ]"
        print(f"{i}. {marque} {tache['texte']}")
        trouve = True
    if not trouve:
        print("Aucune tâche à afficher.")
def filtrer():
    print()
    print("1. Toutes")
    print("2. À faire")
    print("3. Terminées")
    choix = input("Votre choix : ")

    if choix == "1":
        afficher("toutes")
    elif choix == "2":
        afficher("afaire")
    elif choix == "3":
        afficher("terminees")
    else:
        print("Choix invalide.")

def ajouter():
    texte = input("Nouvelle tâche : ")
    taches.append({"texte": texte, "fait": False})
    print("Tâche ajoutée.")

def supprimer():
    afficher()
    numero = input("Numéro de la tâche à supprimer : ")

    if not numero.isdigit():
        print("Entrez un nombre.")
        return

    index = int(numero) - 1

    if index < 0 or index >= len(taches):
        print("Ce numéro n'existe pas.")
        return

    tache = taches.pop(index)
    print(f"Tâche supprimée : {tache['texte']}")

def terminer():
        afficher()
        numero = input("Numéro de la tâche à marquer comme terminée : ")

        if not numero.isdigit():
            print("Entrez un nombre.")
            return

        index = int(numero) - 1

        if index < 0 or index >= len(taches):
            print("Ce numéro n'existe pas.")
            return

        taches[index]["fait"] = True
        print(f"Tâche terminée : {taches[index]['texte']}")


def menu():
    while True:
        print()
        print("1. Afficher les tâches")
        print("2. Ajouter une tâche")
        print("3. Supprimer une tâche")
        print("4. Marquer une tâche comme terminée")
        print("5. Filtrer les tâches")
        print("0. Quitter")
        choix = input("Votre choix : ")

        if choix == "1":
            afficher()
        elif choix == "2":
            ajouter()
        elif choix == "3":
            supprimer()
        elif choix == "4":
            terminer()
        elif choix == "5":
            filtrer()
        elif choix == "0":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


menu()