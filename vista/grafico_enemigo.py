from animaciones.animacion_enemigo import AnimacionArania
import pygame
import math
from sonidos.sonidos_fx import SonidoFx

class GraficoEnemigo:
    
    def __init__(self, x, y, color, modelo, velocidad):
        self.rect = pygame.Rect(x, y, 30, 30)
        self.color = color
        self.modelo = modelo
        self.velocidad = velocidad
        self.animacion = AnimacionArania()

        self.sonido = SonidoFx()
    
    def mover_enemigo(self, jugador):
        # Calcular dirección hacia el jugador
        dx = jugador.rect.x - self.rect.x
        dy = jugador.rect.y - self.rect.y
        distancia = math.hypot(dx, dy) 
        self.animacion.actualizar()

        if distancia != 0:
            dx /= distancia
            dy /= distancia

        # Mover al enemigo en dirección al jugador
        self.rect.x += dx * self.velocidad
        self.rect.y += dy * self.velocidad
    
    def atacar_jugador(self, jugador):
        if self.rect.colliderect(jugador):
            jugador.modelo.recibir_danio(self.modelo.danio)

    
    def dibujar(self, pantalla):
        pantalla.blit(self.animacion.obtener_imagen(), self.rect)
    
