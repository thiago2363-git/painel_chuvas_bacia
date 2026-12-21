from fastapi.testclient import TestClient
from api import app
import banco

cliente = TestClient(app)


def test_chuva_bacia_inexistente_da_404():
    resposta = cliente.get("/bacias/xingu/chuva?inicio=2026-01-01&fim=2026-01-10")
    assert resposta.status_code == 404


def test_chuva_data_invalida_da_422():
    resposta = cliente.get("/bacias/grande/chuva?inicio=01/01/2026&fim=10/01/2026")
    assert resposta.status_code == 422


def test_chuva_data_invertida_da_422():
    resposta = cliente.get("/bacias/grande/chuva?inicio=2026-01-10&fim=2026-01-01")
    assert resposta.status_code == 422


def test_anomalia_bacia_inexistente_da_404():
    resposta = cliente.get("/bacias/xingu/anomalia?mes=2026-10")
    assert resposta.status_code == 404


def test_anomalia_data_invalida_da_422():
    resposta = cliente.get("/bacias/grande/anomalia?mes=10/2026")
    assert resposta.status_code == 422


def test_anomalia_mes_sem_dados_da_404(tmp_path, monkeypatch):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)

    banco.criar_tabela_chuva()

    mes_completo = []
    for dia in range(1, 32):
        data = f"2000-10-{dia:02d}"
        mes_completo.append((data, 10.0))

    banco.salvar_chuva("grande", mes_completo)

    resposta = cliente.get("/bacias/grande/anomalia?mes=1985-10")
    assert resposta.status_code == 404
    assert resposta.json()["detail"] == "mes sem dados"


def test_anomalia_mes_sem_zero_da_422():
    resposta = cliente.get("/bacias/grande/anomalia?mes=2016-1")
    assert resposta.status_code == 422


def test_chuva_sem_tabela_da_503(tmp_path, monkeypatch):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)

    resposta = cliente.get("/bacias/grande/chuva?inicio=2026-01-01&fim=2026-01-10")
    assert resposta.status_code == 503


def test_anomalia_sem_tabela_da_503(tmp_path, monkeypatch):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)

    resposta = cliente.get("/bacias/grande/anomalia?mes=2016-10")
    assert resposta.status_code == 503


def test_chuva_periodo_valido_da_200(tmp_path, monkeypatch):
    caminho_teste = tmp_path / "teste_banco.db"
    monkeypatch.setattr(banco, "CAMINHO_BANCO", caminho_teste)

    banco.criar_tabela_chuva()

    dias = [
        ("2000-10-10", 5.0),
        ("2000-10-11", 10.0),
        ("2000-10-12", 15.0),
        ("2000-10-13", 20.0),
    ]

    banco.salvar_chuva("grande", dias)

    resposta = cliente.get("/bacias/grande/chuva?inicio=2000-10-10&fim=2000-10-12")
    assert resposta.status_code == 200
    assert resposta.json() == [
        {"data": "2000-10-10", "chuva_mm": 5.0},
        {"data": "2000-10-11", "chuva_mm": 10.0},
        {"data": "2000-10-12", "chuva_mm": 15.0},
    ]
