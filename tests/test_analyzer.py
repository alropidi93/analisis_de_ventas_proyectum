
from analysis.data_loader import load_data
from pathlib import Path

def test_total_calculation(tmp_path):
    content = "fecha,producto,cantidad,precio_unitario\n2025-01-01,Test,2,10\n"
    p = tmp_path / "ventas.csv"
    p.write_text(content)
    df = load_data(str(p))
    assert df.loc[0, 'total'] == 20
