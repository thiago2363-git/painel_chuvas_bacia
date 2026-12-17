import ingestao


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


def test_dados_chuva(monkeypatch):
    monkeypatch.setattr(ingestao.requests, "get", get_falso)
    assert ingestao.buscar_chuva(-20.0, -45.0, "2026-12-01", "2026-12-03") == [
        ("2026-12-01", 0.4),
        ("2026-12-02", 6.8),
        ("2026-12-03", 14.2),
    ]
