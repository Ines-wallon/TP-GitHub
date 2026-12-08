# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 10:03:59 2026

@author: inesw
"""

# Gestionnaire de notes - TP CN3 GitHub
import os

# Le fichier de sauvegarde est placé dans le même dossier que main.py
FICHIER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "notes.txt")

def afficher_menu():
    print("\n=== Gestionnaire de notes ===")
    print("1. Ajouter une note")
    print("2. Afficher les notes")
    print("3. Afficher les statistiques")
    print("4. Quitter")

def charger_notes():
    # Lit les notes enregistrées ; renvoie une liste vide si le fichier n'existe pas
    notes = []
    if os.path.exists(FICHIER):
        with open(FICHIER, "r") as f:
            for ligne in f:
                notes.append(float(ligne.strip()))
    return notes

def sauvegarder_notes(notes):
    # Écrit toutes les notes dans le fichier, une par ligne
    with open(FICHIER, "w") as f:
        for note in notes:
            f.write(str(note) + "\n")

def ajouter_note(notes):
    saisie = input("Entrez la note (sur 20) : ")
    saisie = saisie.replace(",", ".")  # accepte 14,5 comme 14.5
    try:
        note = float(saisie)
    except ValueError:
        print("Erreur : veuillez entrer un nombre.")
        return
    if note < 0 or note > 20:
        print("Erreur : la note doit être comprise entre 0 et 20.")
        return
    notes.append(note)
    sauvegarder_notes(notes)
    print("Note ajoutée et sauvegardée :", note)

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
    notes = charger_notes()  # on récupère les notes des sessions précédentes
    print(len(notes), "note(s) chargée(s).")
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