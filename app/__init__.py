"""Aplicación web Calculadora (evaluación final de Construcción de Software)."""
from flask import Flask


def create_app() -> Flask:
    """Crea y configura la aplicación Flask (patrón *application factory*)."""
    app = Flask(__name__)

    from app.rutas import bp
    app.register_blueprint(bp)

    return app
