
# Analisis de Ventas (MongoDB + matplotlib)

## Requisitos
- Python 3.8+
- MongoDB running locally or remote (default URI: mongodb://localhost:27017)
- Install dependencies:
    pip install -r requirements.txt

## Ejecutar
1. Place `ventas.csv` in the project root (already included).
2. Start MongoDB (if using local): e.g. `mongod --dbpath /path/to/db`
3. Run the analysis:
    python main.py

This will:
- Load the CSV (without modifying it)
- Clean data in-memory and compute `total`
- Save three collections in MongoDB: product_by_qty, product_by_revenue, revenue_by_month
- Generate `grafico.png` (Facturación total por mes)

## Consultas MongoDB examples
- Top 3 products by quantity:
    db.product_by_qty.find().sort({cantidad: -1}).limit(3)

## Tests
Run tests with pytest:
    pytest -q
