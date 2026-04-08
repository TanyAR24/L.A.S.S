import unittest
from modelos.caja import Caja
from modelos.per_jugador import PerJugador
from modelos.arma import Arma

class TestCaja(unittest.TestCase):
    """Esta clase realiza pruebas unitarias de la clase Caja y prueba sus metodos"""
#01
    def test_agrega_arma_si_tiene_menos_de_dos(self):
        """Verifica si al tener menos de dos armas se puede agregar una nueva arma al romper una caja"""
        arma1 = Arma("escopeta", 25, 8)
        arma2 = Arma("pistola", 10, 8)
        arma3 = Arma("punio", 5, 1)

        jugador = PerJugador("Alex", 100, 5, defensa=10, mano=arma3, danio=20)
        jugador.set_arma(arma2)
        
        caja = Caja(arma=arma1, vida_caja=10)
        caja.romper_caja(jugador)

        self.assertEqual(arma1, jugador.arma[1])
        self.assertEqual(len(jugador.arma), 2)
#02
    def test_reemplaza_arma_si_tiene_dos(self):
        """Verifica si al tener el inventario lleno se remplaza el arma que se tiene en la mano"""
        arma1 = Arma("escopeta", 25, 8)
        arma2 = Arma("pistola", 10, 8)
        arma3 = Arma("punio", 5, 1)
        arma4 = Arma("rifle", 50, 5)

        jugador = PerJugador("Alex", 100, 5, defensa=10, mano=arma3, danio=20)
        jugador.set_arma(arma1)
        jugador.set_arma(arma2)

        caja = Caja(arma=arma4, vida_caja=10)
        caja.romper_caja(jugador)

        self.assertIn(arma4, jugador.arma)
        self.assertNotIn(arma1, jugador.arma)
        self.assertEqual(len(jugador.arma), 2)

if __name__ == "__main__":
    unittest.main()

# Ejecutar python -m unittest test.test_caja en una terminal