class Proyectil:

    def __init__(self, danio, velocidad, duenio):
        self.danio = danio
        self.velocidad = velocidad
        self.duenio = duenio
        self.distancia = 10 # es el tiempo que tarda el jugador en volver a disparar

    def colicionar(self, objetivo):
        """llama al metodo recibir danio de un enemigo o caja en caso de colicionar"""
        if objetivo.tipo == "enemigo":
            objetivo.recibir_danio(self.danio)
        elif objetivo.tipo == "caja":
            objetivo.romper_caja(self.duenio)
    
    def cambiar_distancia(self):
        if self.duenio.mano.nombre == "punio":
            self.distancia = 10
            self.duenio.mano.cadencia = 20
        elif self.duenio.mano.nombre == "pistola":
            self.distancia = 30
            self.duenio.mano.cadencia = 10
    
    def distancia_recorrida(self):
        self.distancia -= 1
        