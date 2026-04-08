import pygame
import os

class Animacion:
    def __init__(self, ancho, alto):
        direcciones = [
            "centro", "norte", "noreste", "este", "sureste",
            "sur", "suroeste", "oeste", "noroeste"
        ]
        estados = ["quieto", "caminando"]
        pies = ["izquierda", "centro", "derecha"]

        # Crear listas vacías para cada combinación de dirección, estado y pie
        for direccion in direcciones:
            for estado in estados:
                for pie in pies:
                    setattr(self, f"{direccion}_{estado}_{pie}", [])

        self.ancho = ancho
        self.alto = alto
        self.cargar_imagenes()

        # Estado inicial
        self.estado = "centro_quieto_centro"
        self.imagen_actual = getattr(self, self.estado)[0]
        self.contador_frame = 0
        self.indice_frame = 0
        self.velocidad_animacion = 10  # cambiar cada 10 ticks

    def cargar_imagenes(self):
        carpeta_base = os.path.dirname(__file__)
        ruta = os.path.join(carpeta_base, "..", "recursos", "leo_movimiento", "leo_movimiento2.png")
        ruta = os.path.abspath(ruta)

        sheet = pygame.image.load(ruta).convert_alpha()

        direcciones = [
            "centro", "norte", "noreste", "este", "sureste",
            "sur", "suroeste", "oeste", "noroeste"
        ]
        estados = ["quieto", "izquierda", "derecha"]  # columnas en el sprite

        for fila, direccion in enumerate(direcciones):
            for columna, estado in enumerate(estados):
                x = columna * self.ancho
                y = fila * self.alto
                recorte = sheet.subsurface((x, y, self.ancho, self.alto))
                imagen = pygame.transform.scale(recorte, (50, 50))

                if estado == "quieto":
                    pie = "centro"
                    attr = f"{direccion}_quieto_{pie}"
                else:
                    pie = estado  # "izquierda" o "derecha"
                    attr = f"{direccion}_caminando_{pie}"

                lista = getattr(self, attr)
                lista.append(imagen)

    def actualizar(self, direccion="centro", estado_pie="quieto"):
        self.contador_frame += 1

        if estado_pie == "quieto":
            estado = "quieto"
            pie = "centro"
        else:
            estado = "caminando"
            pie = estado_pie  # "izquierda" o "derecha"

        self.estado = f"{direccion}_{estado}_{pie}"
        lista = getattr(self, self.estado)

        if self.contador_frame >= self.velocidad_animacion:
            self.indice_frame = (self.indice_frame + 1) % len(lista)
            self.contador_frame = 0

        self.imagen_actual = lista[self.indice_frame]

    def obtener_imagen_actual(self):
        return self.imagen_actual

#########################################################################

class AnimacionMuerte:
    def __init__(self):
        ruta_sprite = os.path.join("recursos", "leo_movimiento", "leo_muerto.png")
        self.imagen = pygame.image.load(ruta_sprite).convert_alpha()
        self.ancho_frame = self.imagen.get_width() // 3
        self.alto_frame = self.imagen.get_height()

        self.frames = []
        for i in range(3):
            rect = pygame.Rect(i * 50, 0, 50, 50)
            self.frames.append(self.imagen.subsurface(rect))

        self.frame_actual = 0
        self.finalizada = False

    def actualizar_obtener(self):
        if not self.finalizada:
            frame = self.frames[self.frame_actual]
            self.frame_actual += 1
            if self.frame_actual >= len(self.frames):
                self.frame_actual = len(self.frames) - 1
                self.finalizada = True
            return frame
        else:
            return self.frames[-1]