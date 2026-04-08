import pygame
import os

class AnimacionArania:
    def __init__(self):
        self.frames = []
        self.indice_frame = 0
        self.contador = 0
        self.velocidad_animacion = 10

        ruta_arania = os.path.join("recursos", "enemigo", "arania.png")
        sprite_sheet = pygame.image.load(ruta_arania).convert_alpha()

        for i in range(2):
            x = i * 30
            frame = sprite_sheet.subsurface(pygame.Rect(x, 0, 30, 30))
            self.frames.append(frame)

        self.imagen_actual = self.frames[0]

    def actualizar(self):
        #avanza el contador de frames
        self.contador += 1
        if self.contador >= self.velocidad_animacion:
            self.contador = 0
            self.indice_frame = (self.indice_frame + 1) % len(self.frames)
            self.imagen_actual = self.frames[self.indice_frame]
    
    def obtener_imagen(self):
        return self.imagen_actual