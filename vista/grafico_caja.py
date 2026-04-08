import pygame

class GraficoCaja:
    def __init__(self, x, y, color, modelo):
        self.rect = pygame.Rect(x, y, 30, 30)
        self.color = color
        self.modelo = modelo

        self.imagen = pygame.image.load("recursos/caja/caja.png").convert_alpha()

    def dibujar(self, pantalla):
        pantalla.blit(self.imagen, self.rect)

    def colicion(self, otro_rect):
        return self.rect.colliderect(otro_rect)