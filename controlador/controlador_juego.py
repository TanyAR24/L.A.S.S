from modelos.mapa import PARED
import pygame

class ControladorJuego:
    """Clase encargada de gestionar los eventos de entrada de los jugadores y traducirlos en acciones (movimiento y ataque) sobre los objetos jugador. """
    def __init__(self, jugador, caja, mapa, ANCHO, ALTO, controlador_caja):
        self.jugador = jugador
        self.ANCHO = ANCHO
        self.ALTO = ALTO
        self.caja=caja
        self.mapa=mapa#para usar metodos del mapa
        self.tiempo_ultima_caja=pygame.time.get_ticks()
        self.intervalo_caja=10000 #cada 10 segundos para que aparezca las cajas
        self.controlador_caja = controlador_caja

    def manejar_eventos(self):
        """Lee el estado actual del teclado y ejecuta acciones"""
        teclas = pygame.key.get_pressed()
        #calcular el tamaño de la celda
        tamano_celda = self.ANCHO // self.mapa.ancho
        
        #coordenadas actuales
        celda_x = self.jugador.rect.x // tamano_celda
        celda_y = self.jugador.rect.y // tamano_celda
        CELDAS_BLOQUEADAS = [PARED]

        if self.jugador.modelo.esta_vivo()==True:
            """Movimientos del jugador"""
            if teclas[pygame.K_w]:
                nueva_y = celda_y - 1
                if 0 <= nueva_y < self.mapa.alto and 0 <= celda_x < self.mapa.ancho:
                    if self.mapa.matriz[nueva_y][celda_x] not in CELDAS_BLOQUEADAS:
                        self.jugador.mover("arriba", 5, self.ANCHO, self.ALTO)
            if teclas[pygame.K_s]:
                nueva_y = celda_y + 1
                if 0 <= nueva_y < self.mapa.alto and 0 <= celda_x < self.mapa.ancho:
                    if self.mapa.matriz[nueva_y][celda_x] not in CELDAS_BLOQUEADAS:
                        self.jugador.mover("abajo", 5, self.ANCHO, self.ALTO)
            if teclas[pygame.K_a]:
                nueva_x = celda_x - 1
                if 0 <= nueva_x < self.mapa.ancho and 0 <= celda_y < self.mapa.alto:
                    if self.mapa.matriz[celda_y][nueva_x] not in CELDAS_BLOQUEADAS:
                        self.jugador.mover("izquierda", 5, self.ANCHO, self.ALTO)
            if teclas[pygame.K_d]:
                nueva_x = celda_x + 1
                if 0 <= nueva_x < self.mapa.ancho and 0 <= celda_y < self.mapa.alto:
                    if self.mapa.matriz[celda_y][nueva_x] not in CELDAS_BLOQUEADAS:
                        self.jugador.mover("derecha", 5, self.ANCHO, self.ALTO)
        else:
            self.jugador.modelo.muerto = True
        
        #verificar si pasaron 10 segundos desde la ultima caja
        ahora=pygame.time.get_ticks()
        if ahora -self.tiempo_ultima_caja>=self.intervalo_caja:
            """generar caja solo si pasaron los 10 segundos"""
            self.mapa.cajas_aleatorias()
            self.tiempo_ultima_caja=ahora
           
