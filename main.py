import pygame
import sys
import random

# modelos
from modelos.caja import Caja
from modelos.per_enemigo import PerEnemigo
from modelos.per_jugador import PerJugador
from modelos.arma import Arma
from modelos.mapa import Mapa
from modelos.proyectil import Proyectil

# graficos
from vista.grafico_personaje import PersonajeGrafico
from vista.grafico_cursor import GraficoCursor
from vista.grafico_enemigo import GraficoEnemigo
from vista.grafico_mapa import MapaGrafico
from vista.grafico_proyectil import GraficoProyectil
from vista.grafico_caja import GraficoCaja
from vista.grafico_barra_vida import BarraDeVida
from vista.grafico_balas import IndicadorBalasGraficos

# controladores
from controlador.controlador_juego import ControladorJuego
from controlador.controlador_cursor import ControladorCursor
from controlador.controlador_enemigo import ControladorEnemigo
from controlador.controlador_proyectil import ControladorProyectil
from controlador.controlador_caja import ControladorCaja

# Inicializa todos los módulos de Pygame
pygame.init()

ANCHO = 1420  # Define el ancho de la pantalla en píxeles
ALTO = 710   # Define el alto de la pantalla en píxeles

# Crea la ventana con el tamaño especificado
pantalla = pygame.display.set_mode((ANCHO, ALTO))

# Establece el título de la ventana
pygame.display.set_caption("L.A.S.S")
# Establecer ícono de la ventana
icono = pygame.image.load(r"recursos/enemigo/icono.png")  # Reemplaza con la ruta correcta
pygame.display.set_icon(icono)

# Define colores en formato RGB
ROJO = (255, 0, 0)
AZUL = (0, 0, 255)
VERDE = (0, 255, 0)
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

# Carga una fuente predeterminada con tamaño 36 para mostrar texto
fuente = pygame.font.SysFont(None, 36)

# Crear instancias de modelo
arma = Arma("punio", 5, 1) 
arma1 = Arma("pistola", 5, 20) 
jugador = PerJugador("Pedro", 100, 5, 10, arma, 20)
enemigo = PerEnemigo("pancracio", 10, 5, 1, 1)
caja = Caja(arma1,10)
proyectil = Proyectil(jugador.mano.get_cantidad_danio(), 1, jugador)
#crear el mapa
mapa=Mapa(48,24)
mapa.bordes_mapa()
mapa.paredes_internas(35) # para las paredes internas al azar
mapa.cajas_aleatorias()
tamanio_celda=30#para elegir un tamaño de celda y que no se pase de la pantalla
mapa_grafico= MapaGrafico(mapa, tamanio_celda)

# instancias de graficos
g_jugador = PersonajeGrafico(ANCHO/2, ALTO/2, ROJO, jugador)
g_cursor = GraficoCursor(BLANCO)
g_proyectil = GraficoProyectil(g_jugador.rect.x, g_jugador.rect.y, proyectil, BLANCO, 10) 
g_enemigo = GraficoEnemigo(ANCHO, ALTO/2, AZUL, enemigo, 1)
g_caja = GraficoCaja(0,0,(200,155,55),caja)
g_barra_vida = BarraDeVida(80, 10)  # Ancho y alto de la barra de vida
g_balas = IndicadorBalasGraficos("recursos/pistola/rifle.png",balas_max= jugador.mano.get_cantidad_balas())  # Carga la imagen del rifle

# instancias de controladores 
controlador_caja = ControladorCaja(ANCHO, ALTO, g_caja)
controlador = ControladorJuego(g_jugador, caja, mapa, ANCHO, ALTO, controlador_caja)
controlador_cursor = ControladorCursor(g_cursor)
controlador_proyectil = ControladorProyectil(g_proyectil, ANCHO, ALTO)
controlador_enemigo = ControladorEnemigo(g_enemigo)

# Controlar los fotogramas por segundo (FPS)
reloj = pygame.time.Clock()

iniciar = True  # Variable de control para mantener el bucle del juego activo

# Bucle principal del juego
while iniciar:
    # Revisa todos los eventos que han ocurrido
    for evento in pygame.event.get():
        # Si se presiona el botón de cerrar la ventana, termina el bucle
        if evento.type == pygame.QUIT:
            iniciar = False

    # Color de la pantalla 
    pantalla.fill(NEGRO)
    mapa_grafico.dibujar_mapa(pantalla)

    # Controladores de eventos ------------------------------------------------
    controlador.manejar_eventos()
    controlador_cursor.manejar_evento()
    controlador_proyectil.manejar_eventos(g_jugador, g_cursor, BLANCO, pantalla, controlador_enemigo.lista_e, controlador_caja.lista_cajas)
    controlador_enemigo.manejar_eventos(g_jugador, pantalla, ANCHO, ALTO)
    controlador_caja.manejar_eventos(pantalla)

    # Dibujar las entidades --------------------------------------------------- 
    g_jugador.dibujar(pantalla)
    # Primero obtené las balas
    cantidad_balas = g_jugador.modelo.mano.get_cantidad_balas()
    # Posición arriba del jugador
    barra_x = g_jugador.rect.x + g_jugador.rect.width // 2 - g_barra_vida.ancho // 2
    barra_y = g_jugador.rect.y - g_barra_vida.alto - 5

    # Dibuja la barra de vida actualizada
    g_barra_vida.dibujar(
        pantalla,
        barra_x,
        max(0, barra_y),  # para no dibujar fuera de pantalla
        g_jugador.modelo.get_vida_actual(),
        g_jugador.modelo.get_vida_max()
    )

    g_cursor.dibujar_cursor(pantalla)

    # Posición del ícono de balas arriba del personaje (ajustala si lo ves mal ubicado)
    icono_balas_x = g_jugador.rect.x + g_jugador.rect.width // 2 - g_balas.ancho // 2
    icono_balas_y = g_jugador.rect.y - g_barra_vida.alto - g_balas.alto - 10

    # Dibuja el indicador de balas encima del personaje
    g_balas.dibujar(pantalla, icono_balas_x, max(0, icono_balas_y), cantidad_balas)

    # Actualiza el contenido de la pantalla
    pygame.display.flip()

    # Limita el bucle a 60 cuadros por segundo
    reloj.tick(60)

# Finaliza los módulos de Pygame
pygame.quit()
# Sale del programa de forma segura
sys.exit()