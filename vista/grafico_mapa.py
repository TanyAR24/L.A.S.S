from modelos.mapa import PARED,PISO,PARED_BORDE #se importann las constantes para saber que dibjuar
import pygame
import os #ayuda a encontrar las rutas de las imagenes

class MapaGrafico:
    def __init__(self, mapa, tamanio_celda=30):
        self.mapa=mapa #composicion de Mapa
        self.tamanio_celda=tamanio_celda

        # Esto se escribio asi porque tenia problemas con las rutas relativas
        ruta_base = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "recursos"))

        ruta_pared = os.path.join(ruta_base, "pared", "pared.png")
        ruta_piso = os.path.join(ruta_base, "piso", "piso.png")
        ruta_arbolito = os.path.join(ruta_base, "piso", "arbolito.png")

        self.imagen_pared = pygame.image.load(ruta_pared)
        self.imagen_piso = pygame.image.load(ruta_piso)
        self.imagen_arbolito = pygame.image.load(ruta_arbolito)

    #meto para dibujar el mapa
    def dibujar_mapa(self,pantalla):
        """dibujamos la pared, piso, pared del borde en el mapa"""
        cantidad_filas=len(self.mapa.matriz)#devuelve cuantas filas hay
        for y in range(cantidad_filas):# recorre cada fila
            fila=self.mapa.matriz[y]#accedo a la fila y
            cantidad_columnas=len(fila)# devuelve cuantas columnas tiene la fila
            
            for x in range(cantidad_columnas):#recorre cada columna en esa fila
                celda=fila[x]#valor en esa posicion -> PARED, PISO

                #posicion en pantalla para dibujar
                #indice por tamaño de la celda-> asegura que cada celda se dibuje en la posicion correcta
                pos_x=x*self.tamanio_celda
                pos_y=y*self.tamanio_celda

                #creacion del rectangulo
                rect=pygame.Rect(pos_x, pos_y, self.tamanio_celda, self.tamanio_celda)

                #diseño segun el valor de la celda
                if celda ==PISO:
                    pantalla.blit(self.imagen_piso, rect) #Muestra el PNG de piso
                elif celda ==PARED:
                    pantalla.blit(self.imagen_pared, rect) #Muestra el PNG de la pared
                elif celda ==PARED_BORDE:
                    pantalla.blit(self.imagen_arbolito, rect) #Muestra PNG del arbolito
                else:
                    pantalla.blit(self.imagen_pared, rect) #Muestra el PNG de la pared