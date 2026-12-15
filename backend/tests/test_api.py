from fastapi.testclient import TestClient
from api import app

cliente = TestClient(app)

def test_mostrar_chuva():
    resposta = cliente.get("/bacias/xingu/chuva?inicio=2026-01-01&fim=2026-01-10")
    assert resposta.status_code == 404