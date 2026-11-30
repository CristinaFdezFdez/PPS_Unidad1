
import sys
import os
import unittest

# Añadimos la carpeta src a la ruta de búsqueda de Python
sys.path.insert(0, os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../src")
))

from pps_unidad1.binario import esBinario
from pps_unidad1.lista import estaEnRango, estaEnLista


class TestEsBinario(unittest.TestCase):

    def test_binario_correcto(self):
        self.assertTrue(esBinario("1001"))

    def test_binario_solo_ceros(self):
        self.assertTrue(esBinario("0000"))

    def test_binario_solo_unos(self):
        self.assertTrue(esBinario("1111"))

    def test_binario_incorrecto(self):
        self.assertFalse(esBinario("1021"))

    def test_binario_con_letras(self):
        self.assertFalse(esBinario("Hola"))

    def test_binario_vacio(self):
        self.assertFalse(esBinario(""))


class TestEstaEnRango(unittest.TestCase):

    def test_valor_dentro_del_rango(self):
        self.assertTrue(estaEnRango(10, 1, 20))

    def test_valor_fuera_del_rango(self):
        self.assertFalse(estaEnRango(25, 1, 20))

    def test_limite_inferior(self):
        self.assertTrue(estaEnRango(1, 1, 20))

    def test_limite_superior(self):
        self.assertTrue(estaEnRango(20, 1, 20))

    def test_valor_inferior_al_minimo(self):
        self.assertFalse(estaEnRango(0, 1, 20))


class TestEstaEnLista(unittest.TestCase):

    def setUp(self):
        self.numeros = [6, 14, 11, 3, 2, 1, 15, 19]

    def test_valor_existente(self):
        self.assertTrue(estaEnLista(14, self.numeros))

    def test_valor_inexistente(self):
        self.assertFalse(estaEnLista(8, self.numeros))

    def test_primer_elemento(self):
        self.assertTrue(estaEnLista(6, self.numeros))

    def test_ultimo_elemento(self):
        self.assertTrue(estaEnLista(19, self.numeros))

    def test_lista_vacia(self):
        self.assertFalse(estaEnLista(5, []))


if __name__ == "__main__":
    unittest.main()
