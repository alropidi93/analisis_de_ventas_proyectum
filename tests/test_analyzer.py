from analysis.data_loader import load_data

def test_total_calculation(tmp_path):
    content = "fecha,producto,cantidad,precio_unitario\n2025-01-01,Test,2,10\n2025-02-01,Test,5,6\n2025-01-11,Test,1,8\n2025-02-15,Test,4,9.5\n"
    p = tmp_path / "ventas.csv"
    p.write_text(content)
    df = load_data(str(p))
    assert df.loc[0, 'total'] == 20
    assert df.loc[1, 'total'] == 30
    assert df.loc[2, 'total'] == 8
    assert df.loc[3, 'total'] == 38
