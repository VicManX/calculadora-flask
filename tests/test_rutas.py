"""Prueba de la capa web con el cliente de pruebas de Flask (sin servidor)."""
from app import create_app


def test_formulario_calcula_la_suma():
    """Objetivo: comprobar que el formulario muestra el resultado de la suma.

    Procedimiento: se envía a=2, b=3, operacion=sumar y se busca el resultado en el HTML.
    """
    cliente = create_app().test_client()
    respuesta = cliente.post("/", data={"a": "2", "b": "3", "operacion": "sumar"})
    assert respuesta.status_code == 200
    assert "Resultado: 5.0" in respuesta.get_data(as_text=True)
