
# Analisis de Ventas

## Requisitos
- Python 3.8 o superior
- Docker
- Docker Compose
- MongoDB ejecutándose localmente en un contenedor de Docker
- Instalar dependencias:

## Ejecutar
1. Coloca el archivo ventas.csv en la raíz del proyecto (ya viene incluido).
2. Inicia MongoDB con Docker Compose:
docker compose up
3. Ejecuta el análisis:
python main.py

Este proceso realizará lo siguiente:

- Cargará el CSV (sin modificarlo).
- Limpiará los datos en memoria y calculará el campo total.
- Guardará tres colecciones en MongoDB:
    - product_by_qty
    - product_by_revenue
    - revenue_by_month

- Generará la imagen grafico.png con la facturación total por mes.

## Consultas MongoDB examples
- Top 3 productos por cantidad vendida::
    Ejecutar la consulta en "product_by_qty_top_3.sql"

## Tests
- Ejecuta las pruebas con pytest::
    python -m pytest -q
