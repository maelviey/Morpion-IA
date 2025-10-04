import pygame, sys
pygame.init()
import os
police = pygame.font.Font(os.path.join(os.path.dirname(__file__), "..", "assets", "led.ttf"), 70)
import random as rd
import math

from .grille import Grille


class Morpion:
    def __init__(self, profondeur):
        self.J1 = "X"
        self.IA = "O"
        self.ecran = pygame.display.set_mode((600, 600))
        self.grille = Grille(self.ecran)
        self.compteur = 0
        self.profondeur = profondeur

    def test_fin_jeu(self, player):
        for i in range(3):
            if self.grille.grille[i][0] == self.grille.grille[i][1] == self.grille.grille[i][2] == player:
                return player
        for j in range(3):
            if self.grille.grille[0][j] == self.grille.grille[1][j] == self.grille.grille[2][j] == player:
                return player
        if self.grille.grille[0][0] == self.grille.grille[1][1] == self.grille.grille[2][2] == player:
            return player
        if self.grille.grille[2][0] == self.grille.grille[1][1] == self.grille.grille[0][2] == player:
            return player
        for ligne in range(3):
            for colonne in range(3):
                if self.grille.grille[ligne][colonne] == None:
                    return True
        return False

    def jeu(self):
        pygame.display.set_caption("MORPION")
        players = [self.IA, self.J1]
        fin = False
        clock = pygame.time.Clock()
        while True:
            time = clock.tick(10)
            player = players[self.compteur % 2]
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit(0)

                player = players[self.compteur % 2]
                if not fin:
                    if player == self.IA:
                        self.intelligence_artificielle(self.profondeur)
                    else:
                        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                            position = event.pos
                            position_x, position_y = position[1] // 200, position[0] // 200
                            self.grille.fixer_la_valeur(position_x, position_y, self.J1)

                    if self.grille.compteur_on:
                        self.compteur += 1
                        self.grille.compteur_on = False

                    self.ecran.fill((240, 240, 240))
                    self.grille.afficher()
                    pygame.display.flip()

                    if self.test_fin_jeu(player) == player or self.test_fin_jeu(player) == False:
                        fin = True
                        if self.test_fin_jeu(player) == player:
                            texte = police.render(f"Gagnant : {player}", True, pygame.Color("#000000"))
                            rectTexte = texte.get_rect()
                            rectScreen = self.ecran.get_rect()
                            rectTexte.center = rectScreen.center
                            self.ecran.blit(texte, rectTexte)
                            pygame.display.flip()
                        else:
                            texte = police.render("Egalité", True, pygame.Color("#000000"))
                            rectTexte = texte.get_rect()
                            rectScreen = self.ecran.get_rect()
                            rectTexte.center = rectScreen.center
                            self.ecran.blit(texte, rectTexte)
                            pygame.display.flip()

    def nb_series(self, jeu, joueur):  # Compte le nombre de séries de 2 pions alignés
        series_j = 0
        compteur = 0

        # Diagonale descendante
        for i in range(3):
            if jeu[i][i] == joueur:
                compteur += 1
                if compteur == 2:
                    series_j += 1
        compteur = 0

        # Diagonale montante
        for i in range(3):
            if jeu[i][2 - i] == joueur:
                compteur += 1
                if compteur == 2:
                    series_j += 1

        # En ligne
        for i in range(3):
            compteur = 0

            # Horizontalement
            for j in range(3):
                if jeu[i][j] == joueur:
                    compteur += 1
                    if compteur == 2:
                        series_j += 1

            compteur = 0

            # Verticalement
            for j in range(3):
                if jeu[j][i] == joueur:
                    compteur += 1
                    if compteur == 2:
                        series_j += 1
        return series_j

    def evaluer(self, jeu):  # Fonction d'évaluation d'un plateau
        gagnant = None
        if self.test_fin_jeu(self.J1) != True or self.test_fin_jeu(self.IA) != True:
            gagnant = self.test_fin_jeu(self.J1)

            if gagnant == self.IA:
                return 1000

            elif gagnant == self.J1:
                return -1000
            else:
                return 0
        else:
            return self.nb_series(jeu, self.IA) - self.nb_series(jeu, self.J1)

    def valeur_maxi(self, jeu, depth):
        maximum = -math.inf
        if depth == 0 or self.test_fin_jeu(self.J1) != True or self.test_fin_jeu(self.IA) != True:
            return self.evaluer(jeu)
        for i in range(3):
            for j in range(3):
                if jeu[i][j] == None:  # La case est libre: on lance l'IA
                    jeu[i][j] = self.IA
                    tmp = self.valeur_mini(jeu, depth - 1)

                    if tmp > maximum:
                        maximum = tmp

                    jeu[i][j] = None
        return maximum

    def valeur_mini(self, jeu, depth):
        minimum = math.inf
        if depth == 0 or self.test_fin_jeu(self.J1) != True or self.test_fin_jeu(self.IA) != True:
            return self.evaluer(jeu)

        for i in range(3):
            for j in range(3):
                if jeu[i][j] == None:  # La case est libre: on lance le joueur
                    jeu[i][j] = self.J1
                    tmp = self.valeur_maxi(jeu, depth - 1)

                    if tmp < minimum:
                        minimum = tmp
                    jeu[i][j] = None
        return minimum

    def intelligence_artificielle(self, depth):  # Joue le coup
        max_i, max_j = None, None
        maximum = -math.inf
        jeu = self.grille.grille  # On copie le jeu dans une variable temporaire
        for i in range(3):
            for j in range(3):
                if jeu[i][j] == None:  # La case est libre: on lance l'IA
                    jeu[i][j] = self.IA
                    tmp = self.valeur_mini(jeu, depth - 1)

                    if tmp > maximum or (tmp == maximum and rd.randint(0, 3) == 1):
                        maximum = tmp
                        max_i = i
                        max_j = j
                    jeu[i][j] = None
        if self.test_fin_jeu(self.IA) == True:
            self.grille.fixer_la_valeur(max_i, max_j, self.IA)  # On joue le (meilleur) coup
