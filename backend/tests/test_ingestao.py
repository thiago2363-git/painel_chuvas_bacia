import ingestao
import banco
import bacias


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


def test_main_salva_bacias(tmp_path, monkeypatch):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)
    monkeypatch.setattr(ingestao.requests, "get", get_falso)

    ingestao.main()
    for bacia in bacias.BACIAS:
        assert banco.contar_dias_chuva(bacia["id"], "2026-12") == 3