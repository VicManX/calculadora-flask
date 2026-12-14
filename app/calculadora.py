"""Lógica de la calculadora, separada de la capa web para poder probarla sola."""


def sumar(a: float, b: float) -> float:
    """Devuelve la suma de a y b."""
    return a + b


def restar(a: float, b: float) -> float:
    """Devuelve la diferencia a - b."""
    return a - b


def multiplicar(a: float, b: float) -> float:
    """Devuelve el producto de a por b."""
    return a * b


def dividir(a: float, b: float) -> float:
    """Devuelve el cociente a / b; rechaza el divisor cero con un mensaje para el usuario."""
    if b == 0:
        raise ZeroDivisionError("No se puede dividir entre cero.")
    return a / b


# Operaciones que ofrece la interfaz web: nombre visible → función.
OPERACIONES = {
    "sumar": sumar,
    "restar": restar,
    "multiplicar": multiplicar,
    "dividir": dividir,
}
