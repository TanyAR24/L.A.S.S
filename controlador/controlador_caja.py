import pygame
import random
from vista.grafico_caja import GraficoCaja
from sonidos.sonidos_fx import SonidoFx

class ControladorCaja:
    def __init__(self, ANCHO, ALTO, g_caja):
        self.ANCHO = ANCHO
        self.ALTO = ALTO
        self.g_caja = g_caja
        self.lista_cajas = []
        self.temporizador = 60
        
        self.sonido = SonidoFx()
    
    def manejar_eventos(self, pantalla):
        if self.temporizador == 0:
            nueva_caja = GraficoCaja(random.randint(0, self.ANCHO -30), random.randint(0, self.ALTO - 30), self.g_caja.color, self.g_caja.modelo)
            self.lista_cajas.append(nueva_caja)
            self.temporizador = 60 * 5 # 60 fps = 1 seg
            
            self.sonido.reproducir_caja_balas()

        else:
            self.temporizador -= 1
        
        for caja in self.lista_cajas:
            caja.dibujar(pantalla)

