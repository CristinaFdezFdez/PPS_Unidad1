import sys
import os

# Añadimos la ruta correcta de src
ruta = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "../src")
)
sys.path.insert(0, ruta)

from pps_unidad1.binario import esBinario
from pps_unidad1.lista import estaEnRango, estaEnLista


def test_esBinario():
    assert esBinario("1010") == True
    assert esBinario("1020") == False
    assert esBinario("Hola") == False
    assert esBinario("") == False


def test_estaEnRango():
    assert estaEnRango(10, 1, 20) == True
    assert estaEnRango(1, 1, 20) == True
    assert estaEnRango(25, 1, 20) == False


def test_estaEnLista():
    numeros = [6, 14, 11, 3, 2, 1, 15, 19]

    assert estaEnLista(14, numeros) == True
    assert estaEnLista(8, numeros) == False
