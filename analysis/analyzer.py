
def analyze_data(df):
    \"\"\"Return a dict with analysis results:
       - product_by_qty: DataFrame (producto, cantidad)
       - product_by_revenue: DataFrame (producto, total)
       - revenue_by_month: DataFrame/index with total per month
    \"\"\"
    product_by_qty = df.groupby('producto', as_index=False)['cantidad'].sum().sort_values('cantidad', ascending=False)
    product_by_revenue = df.groupby('producto', as_index=False)['total'].sum().sort_values('total', ascending=False)
    # month as YYYY-MM string
    df['month'] = df['fecha'].dt.to_period('M').astype(str)
    revenue_by_month = df.groupby('month', as_index=False)['total'].sum().sort_values('month')
    return {
        'product_by_qty': product_by_qty,
        'product_by_revenue': product_by_revenue,
        'revenue_by_month': revenue_by_month
    }
