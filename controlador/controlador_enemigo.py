import pygame
import random
from vista.grafico_enemigo import GraficoEnemigo


class ControladorEnemigo:

    def __init__(self, enemigo):
        self.enemigo = enemigo
        self.cantidad_enemigos = 100
        self.recargar_e = 0
        self.lista_e = []

    def manejar_eventos(self, jugador, pantalla, ANCHO, ALTO):

        if self.cantidad_enemigos > 0: # limite de enemigos spawneados
            if self.recargar_e == 0: # Recarga para spawnear a un enemigo
                """se decide numero random que determina la posicion vertical u horizontal de donde se generara un enemigo"""
                pos_v = random.randint(1,4)
                if pos_v == 1:
                    nuevo_enemigo = GraficoEnemigo(random.randint(0,ANCHO), 0, self.enemigo.color, self.enemigo.modelo, 1) # enemigo spawnea desde arriba
                elif pos_v == 2:
                    nuevo_enemigo = GraficoEnemigo(random.randint(0,ANCHO), ALTO, self.enemigo.color, self.enemigo.modelo, 1) # enemigo spawnea desde abajo
                elif pos_v == 3:
                    nuevo_enemigo = GraficoEnemigo(0, random.randint(0,ALTO), self.enemigo.color, self.enemigo.modelo, 1) # enemigo spawnea desde la izquierda
                elif pos_v == 4:
                    nuevo_enemigo = GraficoEnemigo(ANCHO, random.randint(0,ALTO), self.enemigo.color, self.enemigo.modelo, 1) # enemigo spawnea desde la derecha
                # guarda en una lista los enemigos generados
                self.lista_e.append(nuevo_enemigo)

                # reinicia la recarga de generacion de un enemigo (1 segundo = 60 fps)
                self.recargar_e = 60
                self.cantidad_enemigos -= 1
            else:
                self.recargar_e -= 1

        # maneja todos los enemigos generados
        for num_e in self.lista_e:
            if jugador.modelo.esta_vivo():#para evitar que el enemigo se mueva o ataque si el jugador esta muerto
                num_e.mover_enemigo(jugador)
                num_e.atacar_jugador(jugador)
            num_e.dibujar(pantalla)
