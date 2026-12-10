import pytest
from anomalia import calcular_anomalia


def test_calcular_anomalia():
    resultado = calcular_anomalia(150, 100)

    assert resultado["total_mm"] == 150
    assert resultado["climatologia_mm"] == 100
    assert resultado["anomalia_mm"] == 50
    assert resultado["percentual_mlt"] == 150


def test_climatologia_zero():
    resultado = calcular_anomalia(10, 0)

    assert resultado["total_mm"] == 10
    assert resultado["climatologia_mm"] == 0
    assert resultado["anomalia_mm"] == 10
    assert resultado["percentual_mlt"] is None


def test_mes_sem_dados():
    with pytest.raises(ValueError):
        calcular_anomalia(None, 10)
