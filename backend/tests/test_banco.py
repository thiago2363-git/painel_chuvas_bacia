import banco


def test_total_do_mes(monkeypatch, tmp_path):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)

    banco.criar_tabela_chuva()

    dias = [("2026-01-01", 10.0), ("2026-01-02", 5.0), ("2026-01-03", 20.0)]

    banco.salvar_chuva("grande", dias)

    resultado = banco.somar_chuva_mes("grande", "2026-01")

    assert resultado == 35.0
