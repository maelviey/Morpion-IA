import pygame

class Grille:
    def __init__(self, ecran):
        self.ecran = ecran
        self.lignes = [((200, 0), (200, 600)), ((400, 0), (400, 600)), ((0, 200), (600, 200)), ((0, 400), (600, 400))]
        self.grille = [
            [None, None, None],
            [None, None, None],
            [None, None, None]
        ]
        self.compteur_on = False

    def afficher(self):
        for ligne in self.lignes:
            pygame.draw.line(self.ecran, (0, 0, 0), ligne[0], ligne[1], 2)
        for y in range(len(self.grille)):
            for x in range(len(self.grille)):
                if self.grille[y][x] == 'X':
                    pygame.draw.line(self.ecran, (255, 0, 0), (x * 200, y * 200), (200 + (x * 200), 200 + (y * 200)), 7)
                    pygame.draw.line(self.ecran, (255, 0, 0), ((x * 200), 200 + (y * 200)), (200 + (x * 200), (y * 200)), 7)

                elif self.grille[y][x] == 'O':
                    pygame.draw.circle(self.ecran, (0, 0, 255), (100 + (x * 200), 100 + (y * 200)), 100, 7)

    def fixer_la_valeur(self, x, y, valeur):
        if self.grille[x][y] == None:
            self.grille[x][y] = valeur
            self.compteur_on = True
