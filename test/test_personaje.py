import unittest
from modelos.personaje import Personaje

class TestPersonaje(unittest.TestCase):
    """En esta clase verificaremos los metodos de la clase Personaje"""
#00
    def setUp(self):
        """con la instancia de este personaje vamos  atrabajar las pruebas"""
        self.perso = Personaje("Jugador", 90, 5, 20)
#01
    def test_setters_vida_max_y_actual(self):
        """Verificamos si estos setters que actuan sobre la vida del personaje funcionan"""
        self.perso.set_vida_max(100)
        self.assertEqual(self.perso.get_vida_max(), 100)
        self.perso.set_vida_actual(80)
        self.assertEqual(self.perso.get_vida_actual(), 80)
        self.perso.set_vida_actual(100)
        self.assertEqual(self.perso.get_vida_actual(), 100)
#02 
    def test_set_vel_movimiento(self):
        """Verificamos si podemos cambiar la velocidad de movimiento con este setter"""
        self.perso.set_vel_movimiento(10)
        self.assertEqual(self.perso.get_vel_movimiento(), 10)
#03
    def test_esta_vivo_muerto(self):
        """Verificamos si al pasar el valor de vida a 0 el personaje muere"""
        self.perso.set_vida_actual(0)
        resultado = self.perso.esta_vivo()
        self.assertTrue(self.perso.muerto)
        self.assertEqual(resultado, "se murio")
#04
    def test_verificar_danio(self):
        """Verificamos si el daño no tiene fallas con distintos valores tanto en la persona como su enemigo"""
        """Verificamos si uno al tener valor negativo de vida pasa a 0"""
        self.assertEqual(self.perso.verificar_danio(-1, 100), 0)
        """Verificamos si al poner una cantidad de danio normal no ocurre nada raro"""
        self.assertEqual(self.perso.verificar_danio(20, 100), 20)
#05
    def test_atacar(self):
        """Verificamos si al atacar al enemigo, su vida baja"""
        enemigo = Personaje("Enemigo", 50, 3, 10)
        self.perso.atacar(enemigo)
        self.assertEqual(enemigo.get_vida_actual(), 30)
        """Verificamos que su vida no baje de 0"""
        self.perso.atacar(enemigo)
        self.perso.atacar(enemigo)
        self.assertGreaterEqual(enemigo.get_vida_actual(), 0)

if __name__ == "__main__":
    unittest.main()

    # Ejecutar python -m unittest test.test_personaje en una terminal