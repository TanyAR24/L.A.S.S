import unittest
from modelos.personaje import Personaje
from modelos.per_enemigo import PerEnemigo

class TestPerEnemigo(unittest.TestCase):
    def setUp(self):
        self.enemigo=PerEnemigo("ARAÑA", 100,2,10,2)

    #testeo del metodo recibir daño y no morir
    def test_recibir_danio_y_no_morir(self):
        """Verifica que el enemigo reciba daño correctamente y no muera si el valor es menor a la vida"""
        self.enemigo.recibir_danio(30)
        self.assertEqual(self.enemigo.get_vida_actual(),70)

    def test_recibir_danio_cero(self):
        """Verifica que el enemigo reciba de daño cero no modifique la vida actual"""
        vida_inicial=self.enemigo.get_vida_actual()
        self.enemigo.recibir_danio(0)
        self.assertEqual(self.enemigo.get_vida_actual(), vida_inicial)

    #testeo del metodo recibir daño y morir
    def test_recibir_danio_y_morir(self):
        """Verifica que el enemigo reciba daño correctamente y muera si el valor es mayor o igual a la vida"""
        self.enemigo.recibir_danio(100)
        self.assertEqual(self.enemigo.get_vida_actual(),0)

    #testeo del metodo nivel 2 enemigo
    def test_nivel2_enemigo(self):
        """Verifica que el enemigo a ser del nivel dos se le aumente la vida, el daño que hace y que reduzca su velocidad de movimiento"""
        self.enemigo.nivel_enemigo()
        self.assertEqual(self.enemigo.get_vida_max(),200)
        self.assertEqual(self.enemigo.get_vida_actual(),200)
        self.assertEqual(self.enemigo.danio,20)
        self.assertEqual(self.enemigo.get_vel_movimiento(),1.8)

    #testeo del metodo nivel 3 enemigo
    def test_nivel3_enemigo(self):
        """Verifica que el enemigo a ser del nivel tres se le aumente la vida, el daño que hace y que reduzca su velocidad de movimiento"""
        self.enemigo.nivel = 3
        self.enemigo.nivel_enemigo()
        self.assertEqual(self.enemigo.get_vida_max(),300)
        self.assertEqual(self.enemigo.get_vida_actual(),300)
        self.assertEqual(self.enemigo.danio, 30)
        self.assertEqual(self.enemigo.get_vel_movimiento(), 1.6)

    #testeo del metodo nivel 4 enemigo
    def test_nivel4_enemigo(self):
        """Verifica que el enemigo a ser del nivel dos se le aumente la vida, el daño que hace y que reduzca su velocidad de movimiento"""
        self.enemigo.nivel = 4
        self.enemigo.nivel_enemigo()
        self.assertEqual(self.enemigo.get_vida_max(),400)
        self.assertEqual(self.enemigo.get_vida_actual(),400)
        self.assertEqual(self.enemigo.danio,40)
        self.assertEqual(self.enemigo.get_vel_movimiento(),1.4)

    #testeo de un nivel invalido
    def test_nivel_invalido_no_modifica(self):
        """Verifica que si hay niveles invalidos no afecten al enemigo"""
        self.enemigo.nivel=10
        vida_inicial=self.enemigo.get_vida_max()
        danio_inicial=self.enemigo.danio
        velocidad_inicial=self.enemigo.get_vel_movimiento()
        self.enemigo.nivel_enemigo()
        self.assertEqual(self.enemigo.get_vida_max(), vida_inicial)
        self.assertEqual(self.enemigo.danio, danio_inicial)
        self.assertEqual(self.enemigo.get_vel_movimiento(), velocidad_inicial)