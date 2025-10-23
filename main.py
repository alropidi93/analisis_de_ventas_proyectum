
from analysis.data_loader import load_data
from analysis.analyzer import analyze_data
from analysis.db_manager import save_to_mongo
from analysis.visualizer import plot_revenue_by_month

def main():
    # 1) Load data (the original CSV is not modified)
    df = load_data("ventas.csv")
    print(df)
    # 2) Analyze data
    results = analyze_data(df)
    print(results)

    # 3) Persist results to MongoDB (see README for Mongo URI setup)
    save_to_mongo(results, mongo_uri="mongodb://root:example@localhost:27017/", db_name="ventas_db")

    # # 4) Create plot (matplotlib)
    plot_revenue_by_month(results["revenue_by_month"], out_path="grafico.png")
    print("Done: database updated and grafico.png generated.")

if __name__ == '__main__':
    main()
