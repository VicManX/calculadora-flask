# Imagen de la aplicación Calculadora (evaluación final).
# Construir:  docker build -t calculadora .
# Ejecutar:   docker run --rm -p 5000:5000 calculadora   → http://localhost:5000
FROM python:3.11-slim

WORKDIR /app

# Primero las dependencias, para aprovechar la caché de capas de Docker.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/

# Usuario sin privilegios para ejecutar la aplicación.
RUN useradd --create-home appuser
USER appuser

EXPOSE 5000
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:create_app()"]
