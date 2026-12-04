
import json
import os

FICHIER = "taches.json"
taches = []


def charger_taches():
    global taches

    if os.path.exists(FICHIER):
        with open(FICHIER, "r", encoding="utf-8") as fichier:
            taches = json.load(fichier)


def sauvegarder_taches():
    with open(FICHIER, "w", encoding="utf-8") as fichier:
        json.dump(taches, fichier, indent=4, ensure_ascii=False)


def ajouter_tache():
    titre = input("Titre de la tâche : ")

    tache = {
        "titre": titre,
        "terminee": False
    }

    taches.append(tache)
    sauvegarder_taches()

    print("Tâche ajoutée avec succès !")


def afficher_taches():
    if not taches:
        print("Aucune tâche disponible.")
        return

    for i, tache in enumerate(taches, start=1):
        etat = "Terminée" if tache["terminee"] else "À faire"
        print(f"{i}. {tache['titre']} - {etat}")


def rechercher_tache():
    recherche = input("Titre à rechercher : ").lower()

    resultat = [
        tache for tache in taches
        if recherche in tache["titre"].lower()
    ]

    if resultat:
        for tache in resultat:
            print(tache["titre"])
    else:
        print("Aucune tâche trouvée.")


def modifier_tache():
    afficher_taches()

    try:
        numero = int(input("Numéro de la tâche à modifier : "))

        if numero < 1 or numero > len(taches):
            print("Numéro invalide.")
            return

        nouveau_titre = input("Nouveau titre : ")
        taches[numero - 1]["titre"] = nouveau_titre

        sauvegarder_taches()
        print("Tâche modifiée avec succès.")

    except ValueError:
        print("Veuillez saisir un numéro valide.")


def supprimer_tache():
    afficher_taches()

    try:
        numero = int(input("Numéro de la tâche à supprimer : "))

        if numero < 1 or numero > len(taches):
            print("Numéro invalide.")
            return

        confirmation = input("Confirmer la suppression (o/n) : ")

        if confirmation.lower() == "o":
            taches.pop(numero - 1)
            sauvegarder_taches()
            print("Tâche supprimée.")
        else:
            print("Suppression annulée.")

    except ValueError:
        print("Veuillez saisir un numéro valide.")


def terminer_tache():
    afficher_taches()

    try:
        numero = int(input("Numéro de la tâche terminée : "))

        if numero < 1 or numero > len(taches):
            print("Numéro invalide.")
            return

        taches[numero - 1]["terminee"] = True

        sauvegarder_taches()
        print("Tâche marquée comme terminée.")

    except ValueError:
        print("Veuillez saisir un numéro valide.")


def menu():
    charger_taches()

    while True:
        print("\n===== GESTION DES TÂCHES =====")
        print("1. Ajouter une tâche")
        print("2. Afficher les tâches")
        print("3. Rechercher une tâche")
        print("4. Modifier une tâche")
        print("5. Supprimer une tâche")
        print("6. Marquer comme terminée")
        print("7. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "4":
            modifier_tache()
        elif choix == "5":
            supprimer_tache()
        elif choix == "6":
            terminer_tache()
        elif choix == "7":
            sauvegarder_taches()
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu()
