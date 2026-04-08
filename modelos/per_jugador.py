from modelos.personaje import Personaje

class PerJugador(Personaje):
    
    def __init__(self, nombre, vida_max, vel_movimiento, defensa, mano, danio):
        super().__init__(nombre, vida_max, vel_movimiento, danio)
        self.__defensa = defensa
        self.arma = []
        self.mano = mano
        self.__arma_estandar = mano

    # getters

    def get_defensa(self):
        return self.__defensa

    def get_arma_estandar(self):
        return self.__arma_estandar
    # setters    

    def set_defensa(self, defensa):
        self.__defensa = defensa

    def set_arma(self, arma):
        self.arma.append(arma)
        if len(self.arma) > 2:
            self.arma.remove(self.mano)
            self.mano = self.arma[1]
        if self.mano.nombre == "punio":
            self.mano = self.arma[0]
        
    # Metodo
    def cambiar_arma(self, num_arma):
        """cambia el arma si recibe por parametros el numero 1 o 2"""
        if num_arma == 1 :
            return self.arma[0]
        elif num_arma == 2 :
            return self.arma[1]
    
    def recibir_danio(self, danio):
        """recibe el danio de un enemigo"""
        if self._vida_actual <= danio:
            self._vida_actual = 0
            print(self.esta_vivo())
        else:
            self._vida_actual -= danio
            print(self._vida_actual)
    
    def atacar(self, objetivo):
        """al atacar a un objetivo, primero berifica que tenga la cantidad de balas para realizar el ataque"""
        if objetivo.tipo == "caja":
            objetivo.vida -= 1
            if objetivo.vida == 0:
                objetivo.romper_caja(self)
        elif self.mano.nombre != "punio":
            if self.mano.get_cantidad_balas() > 0:
                self.mano.set_cantidad_balas(self.mano.get_cantidad_balas() - 1)
                super().atacar(objetivo)
                if self.mano.get_cantidad_balas() == 0:
                    self.soltar_arma()
        else:
            super().atacar(objetivo)
        
    def soltar_arma(self):
        """quita el arma actual del jugador cuando se acaban las balas"""
        self.arma.remove(self.mano)
        self.mano = self.__arma_estandar
        print("se rompio el arma")
    
    def disparar_arma(self):
        if self.mano.nombre != "punio":
            if self.mano.get_cantidad_balas() > 0:
                self.mano.set_cantidad_balas(self.mano.get_cantidad_balas() - 1)
                if self.mano.get_cantidad_balas() == 0:
                    self.soltar_arma()

    def esta_vivo(self):
        return self._vida_actual>0