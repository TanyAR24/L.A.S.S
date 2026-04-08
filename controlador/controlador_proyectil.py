import pygame
from vista.grafico_proyectil import GraficoProyectil
from modelos.proyectil import Proyectil
from sonidos.sonidos_fx import SonidoFx

class ControladorProyectil:
    
    def __init__(self, g_proyectil, ANCHO, ALTO):
        self.g_proyectil = g_proyectil
        self.ANCHO = ANCHO
        self.ALTO = ALTO
        self.recarga = 0
        self.lista_p = []

        self.sonido = SonidoFx()

    def manejar_eventos(self, jugador, g_cursor, color, pantalla, lista_enemigos, lista_cajas):
        if self.recarga == 0:
            if pygame.mouse.get_pressed()[0]:
                m_proyectil = Proyectil(jugador.modelo.mano.get_cantidad_danio(), 1, jugador.modelo)
                m_proyectil.cambiar_distancia()
                nv_g_proyectil = GraficoProyectil(jugador.rect.x, jugador.rect.y, m_proyectil, color, 10)
                self.lista_p.append(nv_g_proyectil)
                jugador.modelo.disparar_arma()
                self.recarga = nv_g_proyectil.modelo.duenio.mano.cadencia

                self.sonido.reproducir_disparo()
        else:
            self.recarga -= 1

        #for proy in self.lista_p[:]: #Hacemos una copia
        for proy in self.lista_p: #Hacemos una copia

            proy.disparar(jugador, g_cursor)
            proy.dibujar(pantalla)
            proy.actualizar_movimiento()

            if proy.modelo.distancia <= 0:
                self.lista_p.remove(proy)
            elif proy.rect.x >= self.ANCHO or proy.rect.x <= 0 or proy.rect.y >= self.ALTO or proy.rect.y <= 0:
                """elimina si se va de la pantalla"""
                self.lista_p.remove(proy)
            else:
                for caja in lista_cajas:
                    if proy.rect.colliderect(caja.rect):
                        caja.modelo.romper_caja(jugador.modelo)
                        lista_cajas.remove(caja)
                        self.lista_p.remove(proy)
                        self.sonido.reproducir_recarga()
                        break #Agregado
                for enemigo in lista_enemigos:
                    if proy.rect.colliderect(enemigo.rect):
                        enemigo.modelo.recibir_danio(self.g_proyectil.modelo.danio)
                        if enemigo.modelo.get_vida_actual() == 0:
                            lista_enemigos.remove(enemigo)
                        self.lista_p.remove(proy)
                        break #Agregado
            proy.modelo.distancia_recorrida()