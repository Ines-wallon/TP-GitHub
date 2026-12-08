# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 10:03:59 2026

@author: inesw
"""

# Gestionnaire de notes - TP CN3 GitHub

def afficher_menu():
    print("\n=== Gestionnaire de notes ===")
    print("1. Ajouter une note")
    print("2. Afficher les statistiques")
    print("3. Quitter")

def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")
        if choix == "3":
            print("Au revoir !")
            break
        else:
            print("Fonctionnalité pas encore disponible.")

main()