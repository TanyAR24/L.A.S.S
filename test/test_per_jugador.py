import unittest
from modelos.per_enemigo import PerEnemigo
from modelos.per_jugador import PerJugador
from modelos.personaje import Personaje
from modelos.arma import Arma

class enemigo(Personaje):
    def __init__(self):
        super().__init__("Enemigo", 100, 3, 0)

class TestPerjugador(unittest.TestCase):
    """Esta clase realiza pruebas unitarias de la clase PerPersonaje y prueba sus metodos"""
#00
    def setUp(self):
        """Instanciamos un jugador para realizar las pruebas"""
        self.punio = Arma("punio", 1, 10)
        self.revolver = Arma("Revolver", 6, 2)
        self.bazooka = Arma("Bazooka", 5, 98)
        self.jugador = PerJugador("Andrea", 100, 5, 20, self.punio, 15)
#01
    def test_getters_setters(self):
        """Verificamos si setear la defensa funciona, y si el arma estandar es el punio"""
        self.assertEqual(self.jugador.get_defensa(), 20)
        self.jugador.set_defensa(25)
        self.assertEqual(self.jugador.get_defensa(), 25)
        self.assertEqual(self.jugador.get_arma_estandar().nombre, "punio")

#02
    def test_set_arma_con_punio(self):
        """Verificamos si se puede agrear un arma despues de tener el puño agregado"""
        self.jugador.set_arma(self.revolver)
        self.assertEqual(self.jugador.mano, self.revolver)
        self.assertIn(self.revolver, self.jugador.arma)
#03
    def test_cambiar_arma(self):
        """Verifica si se puede cambiar el arma insertada"""
        self.jugador.set_arma(self.revolver)
        self.jugador.set_arma(self.bazooka)
        self.assertEqual(self.jugador.cambiar_arma(1), self.revolver)
        self.assertEqual(self.jugador.cambiar_arma(2), self.bazooka)
#04
    def test_recibir_danio(self):
        """Verifica si al recibir tanta cantidad de danio, este se resta, al igual que si se aplica un daño de 100, verificamos si MUERE"""
        self.jugador.recibir_danio(30)
        self.assertEqual(self.jugador.get_vida_actual(), 70)
        self.jugador.recibir_danio(100)
        self.assertEqual(self.jugador.get_vida_actual(), 0)
#05
    def test_atacar_con_punio(self):
        """Verificamos si al atacar al enemigo con punio, este afecta la vida del objetivo"""
        objetivo = PerEnemigo("Ramon", 100, 10, 10, 1)
        self.jugador.atacar(objetivo)
        self.assertEqual(objetivo.get_vida_actual(), 85)
#06
    def test_atacar_con_revolver(self):
        """Verificamos si al atacar con un revolver este al agotar sus balas descarta el arma"""
        objetivo = PerEnemigo("Manuel", 100, 10, 10, 1)
        self.jugador.set_arma(self.revolver)
        self.jugador.mano = self.revolver
        self.revolver.set_cantidad_balas(6)
        """Primer disparo, se verifica si daña y su se descuenta las balas"""
        self.jugador.atacar(objetivo)
        self.assertEqual(self.revolver.get_cantidad_balas(), 5)
        self.assertEqual(objetivo.get_vida_actual(), 85)
        """Segundo disparo, se dispara todas las balas y se ve si se descarta"""
        self.jugador.atacar(objetivo)
        self.jugador.atacar(objetivo)
        self.jugador.atacar(objetivo)
        self.jugador.atacar(objetivo)
        self.jugador.atacar(objetivo)
        self.assertEqual(self.revolver.get_cantidad_balas(), 0)
        self.assertEqual(objetivo.get_vida_actual(), 10)
        self.assertNotIn(self.revolver, self.jugador.arma)

if __name__ == "__main__":
    unittest.main()

# Ejecutar python -m unittest test.test_perJugador en una terminal