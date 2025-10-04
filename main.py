from src.morpion import Morpion

# On détermine la difficulté de l'IA
info_niveau = int(input("Niveau : 1 (facile) à 9 (difficile)\nVotre choix : "))
while info_niveau < 1 or info_niveau > 9:
    print("Saisie invalide")
    info_niveau = int(input("Niveau : 1 (facile) à 9 (difficile)\nVotre choix : "))

game = Morpion(info_niveau)
game.jeu()
