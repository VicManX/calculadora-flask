"""Rutas web: un formulario con dos números y la operación elegida."""
from flask import Blueprint, render_template, request

from app.calculadora import OPERACIONES

bp = Blueprint("calculadora", __name__)


@bp.route("/", methods=["GET", "POST"])
def inicio():
    resultado = None
    error = None
    if request.method == "POST":
        try:
            a = float(request.form["a"])
            b = float(request.form["b"])
            operacion = OPERACIONES[request.form["operacion"]]
            resultado = operacion(a, b)
        except (KeyError, ValueError):
            error = "Ingrese dos números válidos y una operación disponible."
        except ZeroDivisionError as exc:
            error = str(exc)
    return render_template(
        "index.html", operaciones=OPERACIONES, resultado=resultado, error=error
    )
