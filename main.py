# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 10:03:59 2026

@author: inesw
"""

# Gestionnaire de notes - TP CN3 GitHub

def afficher_menu():
    print("\n=== Gestionnaire de notes ===")
    print("1. Ajouter une note")
    print("2. Afficher les notes")
    print("3. Afficher les statistiques")
    print("4. Quitter")

def ajouter_note(notes):
    note = float(input("Entrez la note (sur 20) : "))
    notes.append(note)
    print("Note ajoutée :", note)

def afficher_statistiques(notes):
    # On vérifie qu'il y a au moins une note pour éviter une division par zéro
    if len(notes) == 0:
        print("Aucune note enregistrée.")
        return
    moyenne = sum(notes) / len(notes)
    print("Nombre de notes :", len(notes))
    print("Moyenne :", round(moyenne, 2))
    print("Meilleure note :", max(notes))
    print("Moins bonne note :", min(notes))

def main():
    notes = []  # liste qui contient toutes les notes saisies
    while True:
        afficher_menu()
        choix = input("Votre choix : ")
        if choix == "1":
            ajouter_note(notes)
        elif choix == "2":
            print("Notes enregistrées :", notes)
        elif choix == "3":
            afficher_statistiques(notes)
        elif choix == "4":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

main()