
import matplotlib.pyplot as plt

def plot_revenue_by_month(revenue_by_month, out_path='grafico.png'):
    # df['month'] = df['fecha'].dt.to_period('M').astype(str)
    # revenue_by_month = df.groupby('month', as_index=False)['total'].sum().sort_values('month')

    plt.figure(figsize=(8,4))
    plt.bar(revenue_by_month['month'], revenue_by_month['total'])
    plt.title('Facturación total por mes')
    plt.xlabel('Mes')
    plt.ylabel('Facturación (total)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(out_path)
    plt.close()
