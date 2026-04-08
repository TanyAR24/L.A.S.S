import pygame
import math
import os

class GraficoProyectil:
    
    def __init__(self, x, y, modelo, color, velocidad):
        self.rect = pygame.Rect(x, y, 10, 10)
        self.modelo = modelo
        self.color = color
        self.velocidad = velocidad
        self.disparador = False

        ruta_mira = os.path.join(os.path.dirname(__file__), "..", "recursos", "bala", "bala.png")
        ruta_mira = os.path.abspath(ruta_mira)
        self.imagen = pygame.image.load(ruta_mira)

    def disparar(self, g_jugador, g_cursor):

        if self.disparador == False:
            self.rect.centerx = g_jugador.rect.centerx
            self.rect.centery = g_jugador.rect.centery

            pos_cursor_x = g_cursor.rect.centerx
            pos_cursor_y = g_cursor.rect.centery

            # Calcular dirección
            dx = pos_cursor_x - self.rect.centerx
            dy = pos_cursor_y - self.rect.centery

            # Normalizar la dirección para que se mueva con velocidad constante
            distancia = math.hypot(dx, dy)
            if distancia == 0:
                distancia = 1  # Evita división por cero

            dx /= distancia
            dy /= distancia

            # Guardar la dirección de movimiento
            self.direccion = (dx, dy)
            self.disparador = True

    def actualizar_movimiento(self):
        # si self.disparador es True se ejecuta el movimiento 
        if self.disparador == True:
            self.rect.x += self.direccion[0] * self.velocidad
            self.rect.y += self.direccion[1] * self.velocidad
    
    def dibujar(self, pantalla):
        pantalla.blit(self.imagen, self.rect)
