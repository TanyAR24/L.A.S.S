import unittest
from modelos.arma import Arma
from modelos.per_jugador import PerJugador
from modelos.per_enemigo import PerEnemigo
from modelos.caja import Caja

class TestArma (unittest.TestCase):
    
    def setUp(self):
        self.arma1 = Arma("arma1", 10, 30)
        self.arma2 = Arma("arma2", 10, 30)
        self.jugador1 = PerJugador("jugador1", 100, 10, 5, self.arma1, 10)
        self.enemigo1 = PerEnemigo("enemigo1", 10, 10, 10, 1)
        self.caja1 = Caja(self.arma2, 3)

    def test_daniar_enemigo(self):
        """testea el danio que realiza un arma a un enemigo"""
        self.arma1.daniar_enemigo(self.enemigo1, self.jugador1)
        self.assertEqual(self.enemigo1.get_vida_actual(), 0) #10 - 10 = 0

    def test_romper_caja(self):
        """testea los golpes que se le pueden dar a una caja, 3 como maximo, el jugador recibe un arma"""
        self.arma1.daniar_enemigo(self.caja1, self.jugador1)
        self.assertEqual(self.caja1.vida, 2) # 3 - 1 = 2
        self.arma1.daniar_enemigo(self.caja1, self.jugador1)
        self.arma1.daniar_enemigo(self.caja1, self.jugador1)
        self.assertEqual(self.caja1.vida, 0) # 2 - 2 = 0
        self.assertEqual(len(self.jugador1.arma), 1) #al destruir una caja debe recibir un arma
        self.assertEqual(self.jugador1.arma[0], self.arma2) # el arma que contiene la caja se agrega a la lista de armas
    
    