class Arma:
    def __init__(self, nombre, danio, cant_balas):
        self.nombre = nombre
        self._danio = danio
        self._cant_balas = max(0, cant_balas)
        self.__cant_balas_estandar = cant_balas
        self.cadencia = 0

    # Getter
    def get_cantidad_danio(self):
        return self._danio
    def get_nombre(self):
        return self.nombre
    def get_cantidad_balas(self):
        return self._cant_balas

    # Setter
    def set_danio(self, danio):
        self._danio = danio
    def set_cantidad_balas(self, cant_balas):
        self._cant_balas = cant_balas
    
    # Metodos

    def daniar_enemigo(self, objetivo, jugador):
        """si coliciona con un enemigo llama al metodo recibir danio, si golpea una caja reduce su vida 1 punto"""
        if objetivo.tipo == "enemigo":
            objetivo.recibir_danio(self._danio)
        
        elif objetivo.tipo == "caja":
            objetivo.vida -= 1
            if objetivo.vida <= 0:
                objetivo.romper_caja(jugador)
    
    def recargar_cantidad_balas(self):
        self._cant_balas = self.__cant_balas_estandar