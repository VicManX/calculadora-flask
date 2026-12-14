# Calculadora Flask

Aplicación web básica de calculadora en Python con Flask, con pruebas unitarias en pytest y contenedor Docker. Se desarrolla como evaluación final del curso Construcción de Software (Universidad Continental).

> **Estado:** esqueleto inicial. Solo está implementada la suma, con su prueba documentada; las demás operaciones y sus casos límite están marcados como `PENDIENTE` en el código.

## Estructura

```text
.
├── app/
│   ├── __init__.py        # create_app(): fábrica de la aplicación Flask
│   ├── calculadora.py     # lógica de negocio (sin Flask), lo que se prueba unitariamente
│   ├── rutas.py           # capa web: formulario y validación de la entrada
│   └── templates/index.html
├── tests/
│   ├── test_calculadora.py  # pruebas unitarias documentadas (objetivo, principio, procedimiento)
│   └── test_rutas.py        # prueba de la capa web con el cliente de pruebas de Flask
├── Dockerfile
├── requirements.txt       # dependencias de ejecución
├── requirements-dev.txt   # + pytest y pytest-cov
└── pytest.ini
```

## Ejecutar y probar en local

Requiere Python 3.11 o superior.

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
pytest --cov=app --cov-report=term-missing   # pruebas y cobertura
flask --app app run                          # http://127.0.0.1:5000
```

## Contenedor

```bash
docker build -t calculadora .
docker run --rm -p 5000:5000 calculadora     # http://localhost:5000
```

## Ramas

- `main`: versión estable, la que se entrega.
- `develop`: integración del desarrollo. Cada cambio se hace en una rama `feature/<nombre>` creada desde `develop` y se fusiona en `develop`; cuando la versión está lista, `develop` se fusiona en `main`.

```bash
git checkout develop
git checkout -b feature/<nombre>
# … cambios y commits …
git checkout develop && git merge feature/<nombre>
```

## Verificación del esqueleto

Verificado el 2026-12-13 en WSL2 (Ubuntu 22.04) con Python 3.11.5, Flask 3.1.3, pytest 9.2.0, pytest-cov 7.1.0 y gunicorn 27.0.1:

- `pytest --cov=app`: 2 pruebas superadas, cobertura total 92 % (líneas 19–20 de `rutas.py`, la rama de error, sin cubrir).
- `gunicorn "app:create_app()"`: el formulario devuelve «Resultado: 5.0» para 2 + 3 y el mensaje de error para una entrada no numérica.
- `docker build -t calculadora .` (Docker Engine 29.10.2): imagen `calculadora:latest` de 215 MB. Con `docker run -p 5000:5000 calculadora`, la página responde HTTP 200, el formulario devuelve «Resultado: 5.0» para 2 + 3 y el mensaje de error para una entrada no numérica; dentro del contenedor la aplicación se ejecuta con el usuario `appuser`, no como root.
