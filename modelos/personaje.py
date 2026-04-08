class Personaje:

    def __init__(self, nombre, vida_max, vel_movimiento, danio):
        self.nombre = nombre
        self.__vida_max = max(0,vida_max)
        self._vida_actual = max(0,vida_max)
        self.__vel_movimiento = vel_movimiento
        self.danio = danio
        self.muerto = False

    # Getters
    def get_vida_max(self):
        return self.__vida_max

    def get_vida_actual(self):
        return self._vida_actual

    def get_vel_movimiento(self):
        return self.__vel_movimiento

    # Setters
    def set_vida_max(self, vida_max):
        self.__vida_max = vida_max

    def set_vida_actual(self, vida_acutal):
        if vida_acutal <= self.__vida_max:
            self._vida_actual = vida_acutal
        else:
            self._vida_actual = self.__vida_max

    def set_vel_movimiento(self, vel_movimiento):
        if vel_movimiento > 0:
            self.__vel_movimiento = vel_movimiento
        else:
            print("la velocidad de movimiento no puede ser 0 o menor")

    # Metodos
    def esta_vivo(self):
        """pregunta si esta vivo"""
        if self._vida_actual <= 0:
            self.muerto = True
            aviso = "se murio"
            return aviso
    
    def verificar_danio(self, danio, vida_enemigo):
        """Verifica que el daño infligido no sea menor a 0 y que no aumente la vida actual del personaje"""
        if danio < 0:
            danio = 0
        elif danio > vida_enemigo:
            danio = vida_enemigo
        return danio

    def atacar(self, objetivo):
        """baja la vida a un objetivo segun el danio"""
        danio = self.danio
        danio = self.verificar_danio(danio, objetivo.get_vida_actual())
        objetivo.set_vida_actual(objetivo.get_vida_actual() - danio)
    