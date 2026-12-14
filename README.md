# Calculadora Flask

Aplicación web básica de calculadora en Python con Flask, con pruebas unitarias en pytest y contenedor Docker. Se desarrolla como evaluación final del curso Construcción de Software (Universidad Continental).

> **Estado:** versión completa. Suma, resta, multiplicación y división; al dividir entre cero, y ante una entrada no numérica, la página muestra un mensaje de error en lugar de fallar.

## Estructura

```text
.
├── app/
│   ├── __init__.py        # create_app(): fábrica de la aplicación Flask
│   ├── calculadora.py     # lógica de negocio (sin Flask), lo que se prueba unitariamente
│   ├── rutas.py           # capa web: formulario y validación de la entrada
│   ├── static/estilos.css # estilos básicos de la página
│   └── templates/index.html
├── tests/
│   ├── test_calculadora.py  # pruebas unitarias documentadas (objetivo, principio, procedimiento)
│   └── test_rutas.py        # pruebas del formulario con el cliente de pruebas de Flask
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

## Verificación

Verificado el 2026-12-14 en WSL2 (Ubuntu 22.04) con Python 3.11.5, Flask 3.1.3, pytest 9.2.0, pytest-cov 7.1.0 y gunicorn 27.0.1:

- `pytest --cov=app`: 9 pruebas superadas (5 de la lógica y 4 del formulario), cobertura total 100 %.
- `docker build -t calculadora .` (Docker Engine 29.10.2): imagen `calculadora:latest` de 215 MB. Dentro del contenedor (`docker run -p 5000:5000 calculadora`) la aplicación se ejecuta con el usuario `appuser`, no como root, y responde así:

| Entrada | Respuesta |
| --- | --- |
| 2 + 3 | Resultado: 5.0 |
| 3 − 5 | Resultado: -2.0 |
| −4 × 2.5 | Resultado: -10.0 |
| 7 ÷ 2 | Resultado: 3.5 |
| 10 ÷ 0 | No se puede dividir entre cero. |
| «x» + 3 | Ingrese dos números válidos y una operación disponible. |
