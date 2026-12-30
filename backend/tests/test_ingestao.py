import ingestao
import banco
import bacias
import pytest


class RespostaFalsa:
    def json(self):
        return {
            "daily": {
                "time": ["2026-12-01", "2026-12-02", "2026-12-03"],
                "precipitation_sum": [0.4, 6.8, 14.2],
            }
        }

    def raise_for_status(self):
        pass


def get_falso(url, params=None, timeout=30):
    return RespostaFalsa()


def test_buscar_chuva(monkeypatch):
    monkeypatch.setattr(ingestao.requests, "get", get_falso)
    assert ingestao.buscar_chuva(-20.0, -45.0, "2026-12-01", "2026-12-03") == [
        ("2026-12-01", 0.4),
        ("2026-12-02", 6.8),
        ("2026-12-03", 14.2),
    ]


def test_main_salva_bacias(banco_teste, monkeypatch):
    monkeypatch.setattr(ingestao.requests, "get", get_falso)

    ingestao.main()
    for bacia in bacias.BACIAS:
        assert banco.contar_dias_chuva(bacia["id"], "2026-12") == 3


def get_falso_com_falha(url, params=None, timeout=30):
    if params["latitude"] == bacias.BACIAS[0]["latitude"]:
        raise Exception("Falha simulada")
    return RespostaFalsa()


def test_main_bacia_com_falha(banco_teste, monkeypatch):
    monkeypatch.setattr(ingestao.requests, "get", get_falso_com_falha)

    ingestao.main()

    for bacia in bacias.BACIAS:
        if bacia["id"] == bacias.BACIAS[0]["id"]:
            assert banco.contar_dias_chuva(bacia["id"], "2026-12") == 0
        else:
            assert banco.contar_dias_chuva(bacia["id"], "2026-12") == 3


def test_data_inicio_sem_dados_comeca_em_1991():
    resultado = ingestao.calcular_data_inicio(None)
    assert resultado == "1991-01-01"


def test_data_inicio_com_data_volta_7_dias():
    resultado = ingestao.calcular_data_inicio("2026-03-03")
    assert resultado == "2026-02-24"


def test_main_rodando_duas_vezes_nao_duplica(banco_teste, monkeypatch):
    monkeypatch.setattr(ingestao.requests, "get", get_falso)

    ingestao.main()
    ingestao.main()

    for bacia in bacias.BACIAS:
        assert banco.contar_dias_chuva(bacia["id"], "2026-12") == 3


class RespostaFalsaTamanhoDiferente:
    def json(self):
        return {
            "daily": {
                "time": ["2026-12-01", "2026-12-02", "2026-12-03"],
                "precipitation_sum": [0.4, 6.8],
            }
        }

    def raise_for_status(self):
        pass


def get_falso_tamanho_diferente(url, params=None, timeout=30):
    return RespostaFalsaTamanhoDiferente()


def test_buscar_chuva_listas_de_tamanho_diferente_da_erro(monkeypatch):
    monkeypatch.setattr(ingestao.requests, "get", get_falso_tamanho_diferente)
    with pytest.raises(ValueError):
        ingestao.buscar_chuva(-20.0, -45.0, "2026-12-01", "2026-12-03")


def get_falso_fora_do_ar(url, params=None, timeout=30):
    raise Exception("Falha simulada")


def test_main_todas_falham_sem_dados_da_erro(banco_teste, monkeypatch):
    monkeypatch.setattr(ingestao.requests, "get", get_falso_fora_do_ar)

    with pytest.raises(SystemExit):
        ingestao.main()


def test_main_todas_falham_com_dados_antigos_nao_da_erro(banco_teste, monkeypatch):
    monkeypatch.setattr(ingestao.requests, "get", get_falso_fora_do_ar)

    banco.salvar_chuva("grande", [("2026-12-01", 5.0)])
    ingestao.main()
