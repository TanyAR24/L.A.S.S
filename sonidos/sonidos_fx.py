import pygame

class SonidoFx:
    def __init__(self):
        self.sonido_ataque_a_jugador = pygame.mixer.Sound("sonidos/ataque_a_jugador.wav")
        self.sonido_ataque_de_arania = pygame.mixer.Sound("sonidos/ataque_de_arania.wav")
        self.sonido_caja_balas = pygame.mixer.Sound("sonidos/caja_balas.wav")
        self.sonido_disparo = pygame.mixer.Sound("sonidos/disparo.wav")
        self.sonido_muerte_de_aranias = pygame.mixer.Sound("sonidos/muerte_de_aranias.wav")
        self.sonido_muerte_de_jugador = pygame.mixer.Sound("sonidos/muerte_de_jugador.wav")
        self.sonido_recarga = pygame.mixer.Sound("sonidos/recarga.wav")

        self.sonido_disparo.set_volume(0.5) #le bajamos a la mitad el volumen porque sino es un caos de ruido
        self.sonido_caja_balas.set_volume(0.7)

    def reproducir_ataque_a_jugador(self):
        self.sonido_ataque_a_jugador.play()

    def reproducir_ataque_de_aranias(self):
        self.sonido_ataque_de_arania.play()

    def reproducir_caja_balas(self):
        self.sonido_caja_balas.play()

    def reproducir_disparo(self):
        self.sonido_disparo.play()

    def reproducir_muerte_de_aranias(self):
        self.sonido_muerte_de_aranias.play()

    def reproducir_muerte_de_jugador(self):
        self.sonido_muerte_de_jugador.play()

    def reproducir_recarga(self):
        self.sonido_recarga.play()