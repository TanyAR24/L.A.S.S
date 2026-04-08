import pygame
from animaciones.animacion_personaje import Animacion, AnimacionMuerte

class PersonajeGrafico:
    def __init__(self, x, y, color, modelo):

        self.rect = pygame.Rect(x, y, 30, 30)
        self.color = color
        self.modelo = modelo
        self.animacion = Animacion(ancho=50, alto=50) 
        self.animacion_muerte = AnimacionMuerte()
        self.direccion = "centro"
        self.estado_pie = "quieto"
        self.contador_pasos = 0

    def mover(self, direccion, cantidad, ANCHO, ALTO):
        #Mueve al personaje en determinada posicion
        if direccion == "arriba":
            self.rect.y -= cantidad
            self.direccion = "norte"
        elif direccion == "abajo":
            self.rect.y += cantidad
            self.direccion = "sur"
        elif direccion == "izquierda":
            self.rect.x -= cantidad
            self.direccion = "oeste"
        elif direccion == "derecha":
            self.rect.x += cantidad
            self.direccion = "este"

        self.rect.clamp_ip(pygame.Rect(0, 0, ANCHO, ALTO))

        # Alternar pie si se mueve
        self.contador_pasos += 1
        if self.contador_pasos % 20 < 10:
            self.estado_pie = "izquierda"
        else:
            self.estado_pie = "derecha"

    def detener(self):
        """Llama esto cuando el jugador está quieto"""
        self.estado_pie = "quieto"

    def dibujar(self, pantalla):
    #Muestra el personaje en su pantalla
        if self.modelo.muerto==False:
            self.animacion.actualizar(self.direccion, self.estado_pie)
            pantalla.blit(self.animacion.obtener_imagen_actual(), self.rect.topleft)
        else:
            pantalla.blit(self.animacion_muerte.actualizar_obtener(), self.rect.topleft)

    def colisiona_con(self, otro):
        return self.rect.colliderect(otro.rect)