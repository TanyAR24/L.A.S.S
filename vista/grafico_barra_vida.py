import pygame

class BarraDeVida:
    def __init__(self, ancho=100, alto=10):
        self.ancho = ancho
        self.alto = alto
        self.color_fondo = (255, 0, 0)
        self.color_vida = (0, 255, 0)

    def dibujar(self, pantalla, x, y, vida_actual, vida_max):
        porcentaje = vida_actual / vida_max if vida_max > 0 else 0
        ancho_vida = int(self.ancho * porcentaje)
        pygame.draw.rect(pantalla, self.color_fondo, (x, y, self.ancho, self.alto))
        pygame.draw.rect(pantalla, self.color_vida, (x, y, ancho_vida, self.alto))
        pygame.draw.rect(pantalla, (255, 255, 255), (x, y, self.ancho, self.alto), 2)
