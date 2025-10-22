
import pandas as pd

def load_data(path: str):
    \"\"\"Load ventas.csv without modifying the original file.
    The function performs in-memory cleaning and returns a DataFrame
    with an added 'total' column. It does not write any changes to disk.
    \"\"\"
    df = pd.read_csv(path)
    # Basic validation in-memory
    # strip column names
    df.columns = [c.strip() for c in df.columns]
    # Ensure numeric types where expected
    df['cantidad'] = pd.to_numeric(df['cantidad'], errors='coerce')
    df['precio_unitario'] = pd.to_numeric(df['precio_unitario'], errors='coerce')
    df['fecha'] = pd.to_datetime(df['fecha'], errors='coerce')

    # Drop rows with essential nulls (in-memory)
    df = df.dropna(subset=['fecha','producto','cantidad','precio_unitario']).copy()

    # Remove negative or zero values in-memory (business rule)
    df = df[(df['cantidad'] > 0) & (df['precio_unitario'] > 0)].copy()

    # Add total column
    df['total'] = df['cantidad'] * df['precio_unitario']

    return df
