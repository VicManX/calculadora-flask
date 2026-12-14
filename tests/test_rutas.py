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


def test_formulario_muestra_error_al_dividir_entre_cero():
    """Objetivo: comprobar que la página informa el error en lugar de fallar.

    Procedimiento: se envía a=10, b=0, operacion=dividir y se busca el mensaje en el HTML.
    """
    cliente = create_app().test_client()
    respuesta = cliente.post("/", data={"a": "10", "b": "0", "operacion": "dividir"})
    html = respuesta.get_data(as_text=True)
    assert respuesta.status_code == 200
    assert "No se puede dividir entre cero." in html
    assert "Resultado:" not in html


def test_formulario_rechaza_entrada_no_numerica():
    """Objetivo: comprobar que una entrada no numérica muestra un mensaje de error.

    Principio: prueba negativa (dato inválido en el formulario).
    Procedimiento: se envía a="x", b=3, operacion=sumar y se busca el mensaje en el HTML.
    """
    cliente = create_app().test_client()
    respuesta = cliente.post("/", data={"a": "x", "b": "3", "operacion": "sumar"})
    html = respuesta.get_data(as_text=True)
    assert respuesta.status_code == 200
    assert "Ingrese dos números válidos y una operación disponible." in html


def test_formulario_rechaza_operacion_inexistente():
    """Objetivo: comprobar que una operación que no existe no provoca un error del servidor.

    Principio: prueba negativa (valor fuera de la lista del selector).
    Procedimiento: se envía operacion=potencia y se busca el mensaje en el HTML.
    """
    cliente = create_app().test_client()
    respuesta = cliente.post("/", data={"a": "2", "b": "3", "operacion": "potencia"})
    assert respuesta.status_code == 200
    assert "Ingrese dos números válidos" in respuesta.get_data(as_text=True)
