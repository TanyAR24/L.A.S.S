from modelos.personaje import Personaje

class PerEnemigo(Personaje):

    def __init__(self, nombre, vida_max, vel_movimiento, danio, nivel):
        super().__init__(nombre, vida_max, vel_movimiento, danio)
        self.nivel = nivel
        self.tipo = "enemigo"

    def recibir_danio(self, danio):
        """recibe el danio de un jugador"""
        if self._vida_actual <= danio:
            self._vida_actual = 0
        else:
            self._vida_actual -= danio
            return self._vida_actual
    
    def nivel_enemigo(self):
        """segun el nivel del enemigo aumenta su vida, danio, pero reduce su velocidad de movimiento"""
        if self.nivel == 2:
            self.set_vida_max(self.get_vida_max() * 2)
            self.set_vida_actual(self.get_vida_max())
            self.danio *= 2
            self.set_vel_movimiento(self.get_vel_movimiento() * 0.9)
        elif self.nivel == 3:
            self.set_vida_max(self.get_vida_max() * 3)
            self.set_vida_actual(self.get_vida_max())
            self.danio *= 3
            self.set_vel_movimiento(self.get_vel_movimiento() * 0.8)
        elif self.nivel == 4:
            self.set_vida_max(self.get_vida_max() * 4)
            self.set_vida_actual(self.get_vida_max())
            self.danio *= 4
            self.set_vel_movimiento(self.get_vel_movimiento() * 0.7)