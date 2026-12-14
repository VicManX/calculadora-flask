"""Pruebas unitarias de la lógica de la calculadora.

Cada prueba documenta su objetivo, el principio aplicado y el procedimiento
(organizar, actuar, comprobar), como pide el criterio 8.1 de la rúbrica.
"""
import pytest

from app.calculadora import dividir, multiplicar, restar, sumar


def test_suma_de_dos_enteros():
    """Objetivo: validar que la suma de dos enteros da el valor esperado.

    Principio: partición de equivalencia (caso típico de enteros positivos).
    Procedimiento: se llama a sumar(2, 3) y se compara con el valor conocido 5.
    """
    assert sumar(2, 3) == 5


def test_resta_con_resultado_negativo():
    """Objetivo: validar la resta cuando el sustraendo es mayor que el minuendo.

    Principio: valor límite (el resultado cruza el cero y pasa a negativo).
    Procedimiento: se llama a restar(3, 5) y se compara con el valor conocido -2.
    """
    assert restar(3, 5) == -2


def test_multiplicacion_con_signos_distintos():
    """Objetivo: validar el signo del producto de un negativo por un positivo.

    Principio: partición de equivalencia (clase de operandos con signos distintos).
    Procedimiento: se llama a multiplicar(-4, 2.5) y se compara con el valor conocido -10.
    """
    assert multiplicar(-4, 2.5) == -10


def test_division_con_resultado_decimal():
    """Objetivo: validar que la división entre enteros conserva la parte decimal.

    Principio: partición de equivalencia (división no exacta).
    Procedimiento: se llama a dividir(7, 2) y se compara con el valor conocido 3.5.
    """
    assert dividir(7, 2) == 3.5


def test_division_entre_cero_lanza_error():
    """Objetivo: validar que dividir entre cero se rechaza con un mensaje claro.

    Principio: valor límite (divisor igual a cero) y prueba negativa.
    Procedimiento: se llama a dividir(10, 0) y se comprueba que lanza
    ZeroDivisionError con el mensaje que verá el usuario.
    """
    with pytest.raises(ZeroDivisionError, match="No se puede dividir entre cero"):
        dividir(10, 0)
