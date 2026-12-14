"""Lógica de la calculadora, separada de la capa web para poder probarla sola."""


def sumar(a: float, b: float) -> float:
    """Devuelve la suma de a y b."""
    return a + b


def restar(a: float, b: float) -> float:
    """Devuelve la diferencia a - b."""
    return a - b


# PENDIENTE: implementar las demás operaciones con su prueba unitaria.
# def multiplicar(a: float, b: float) -> float: ...
# def dividir(a: float, b: float) -> float: ...  # definir qué ocurre si b == 0


# Operaciones que ofrece la interfaz web: nombre visible → función.
OPERACIONES = {
    "sumar": sumar,
    "restar": restar,
}
