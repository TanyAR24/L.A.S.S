import pygame
import os

class IndicadorBalasGraficos:
    def __init__(self, posicion, balas_max):
        # Carga la imagen del rifle
        self.imagen_original = pygame.image.load("recursos/pistola/rifle.png").convert_alpha()
        self.ancho = 60
        self.alto = 30
        self.imagen_original = pygame.transform.scale(self.imagen_original, (self.ancho, self.alto))
        self.balas_max = balas_max

    def dibujar(self, pantalla, x, y, balas_actuales):
        # Dibuja el rifle original
        pantalla.blit(self.imagen_original, (x, y))

        # Calcula el porcentaje de balas usadas
        porcentaje_usado = 1 - (balas_actuales / self.balas_max)
        alto_oculto = int(self.alto * porcentaje_usado)

        # Crea una máscara negra semitransparente para simular "relleno que se vacía"
        if alto_oculto > 0:
            mascara = pygame.Surface((self.ancho, alto_oculto), pygame.SRCALPHA)
            mascara.fill((225, 225, 225, 180))  # negro con opacidad
            pantalla.blit(mascara, (x, y))
