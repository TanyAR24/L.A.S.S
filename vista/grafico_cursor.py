import pygame

class GraficoCursor:
    def __init__(self, color):
        self.rect = pygame.Rect(0, 0, 30, 30)
        self.color = color

        self.imagen = pygame.image.load("recursos/mira/mira.png")

    def seguir_cursor(self):
        x, y = pygame.mouse.get_pos()
        self.rect.x = x - 15
        self.rect.y = y - 15

    def dibujar_cursor(self, pantalla):
        pantalla.blit(self.imagen, self.rect)