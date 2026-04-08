class Caja:

    def __init__(self, arma, vida_caja):
        self.arma = arma
        self.vida = vida_caja
        self.tipo = "caja"
        
    # Metodos
    def romper_caja(self, jugador):
        """al romper una caja, el jugador adquiere el arma contenida"""
        self.arma.recargar_cantidad_balas()
        jugador.set_arma(self.arma)

    # no se nos ocurre que otro metodo para las cajas