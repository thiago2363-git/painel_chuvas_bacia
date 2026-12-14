from fastapi import HTTPException
import pytest

from api import mostrar_chuva

def test_mostrar_chuva():
    with pytest.raises(HTTPException):
        mostrar_chuva("xingu", "2026-01-01","2026-01-10")