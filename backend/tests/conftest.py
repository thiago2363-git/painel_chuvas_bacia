import pytest
import banco


@pytest.fixture
def banco_teste(tmp_path, monkeypatch):
    caminho = tmp_path / "teste_banco.db"

    monkeypatch.setattr(
        banco,
        "CAMINHO_BANCO",
        caminho
    )

    banco.criar_tabela_chuva()