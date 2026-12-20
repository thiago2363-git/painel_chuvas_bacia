import pytest
import banco
import anomalia

def test_calcular_anomalia():
    resultado = anomalia.calcular_anomalia(150, 100)

    assert resultado["total_mm"] == 150
    assert resultado["climatologia_mm"] == 100
    assert resultado["anomalia_mm"] == 50
    assert resultado["percentual_mlt"] == 150


def test_climatologia_zero():
    resultado = anomalia.calcular_anomalia(10, 0)

    assert resultado["total_mm"] == 10
    assert resultado["climatologia_mm"] == 0
    assert resultado["anomalia_mm"] == 10
    assert resultado["percentual_mlt"] is None


def test_mes_sem_dados():
    with pytest.raises(ValueError):
        anomalia.calcular_anomalia(None, 10)


def test_climatologia_pula_ano_incompleto(tmp_path, monkeypatch):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)

    mes_completo_passado = []
    mes_completo_atual = []

    for dia in range(1,32):
        data_passada = f"2000-01-{dia:02d}"
        data_atual = f"2026-01-{dia:02d}"

        mes_completo_passado.append((data_passada, 2.0))
        mes_completo_atual.append((data_atual, 3.0))

    mes_incompleto_passado = [("2001-01-01", 20.0), ("2001-01-02", 20.0)]

    banco.criar_tabela_chuva()
    banco.salvar_chuva("grande", mes_completo_atual)
    banco.salvar_chuva("grande", mes_completo_passado)
    banco.salvar_chuva("grande", mes_incompleto_passado)

    resultado = anomalia.calcular_anomalia_mensal("grande", "2026-01")

    assert resultado["bacia"] == "grande"
    assert resultado["mes"] == "2026-01"
    assert resultado["total_mm"] == 93
    assert resultado["climatologia_mm"] == 62
    assert resultado["anomalia_mm"] == 31
    assert resultado["percentual_mlt"] == 150.0
    assert resultado["dias_com_dados"] == 31
    assert resultado["dias_no_mes"] == 31
    assert resultado["completo"] is True
    assert resultado["anos_climatologia"] == 1
