"""Pruebas unitarias de la lógica de la calculadora.

Cada prueba documenta su objetivo, el principio aplicado y el procedimiento
(organizar, actuar, comprobar), como pide el criterio 8.1 de la rúbrica.
"""
from app.calculadora import sumar


def test_suma_de_dos_enteros():
    """Objetivo: validar que la suma de dos enteros da el valor esperado.

    Principio: partición de equivalencia (caso típico de enteros positivos).
    Procedimiento: se llama a sumar(2, 3) y se compara con el valor conocido 5.
    """
    assert sumar(2, 3) == 5


# PENDIENTE: una prueba por cada operación nueva y por cada caso límite
# (negativos, decimales, división entre cero), con el mismo formato documentado.
