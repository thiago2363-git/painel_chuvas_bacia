import banco

DIAS = [("2026-01-01", 10.0), ("2026-01-02", 5.0), ("2026-01-03", 20.0)]


def test_total_do_mes(monkeypatch, tmp_path):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)

    banco.criar_tabela_chuva()
    banco.salvar_chuva("grande", DIAS)

    resultado = banco.somar_chuva_mes("grande", "2026-01")
    assert resultado == 35.0


def test_salvar_none_nao_apaga_valor(monkeypatch, tmp_path):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)

    banco.criar_tabela_chuva()
    banco.salvar_chuva("grande", DIAS)
    dia_vazio = [("2026-01-01", None)]
    banco.salvar_chuva("grande", dia_vazio)

    resultado = banco.somar_chuva_mes("grande", "2026-01")
    assert resultado == 35.0


def test_salvar_numero_novo_atualiza_valor(monkeypatch, tmp_path):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)

    banco.criar_tabela_chuva()
    banco.salvar_chuva("grande", DIAS)
    dia_atualizado = [("2026-01-01", 12)]
    banco.salvar_chuva("grande", dia_atualizado)

    resultado = banco.somar_chuva_mes("grande", "2026-01")
    assert resultado == 37.0
