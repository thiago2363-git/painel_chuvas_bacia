import banco
import anomalia
import sqlite3
from bacias import BACIAS
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import date, datetime

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET"],
)


def verificar_bacia_existente(id_bacia):
    ids_bacias = []
    for bacia in BACIAS:
        ids_bacias.append(bacia["id"])

    if id_bacia not in ids_bacias:
        raise HTTPException(status_code=404, detail=f"bacia {id_bacia} não existe")


@app.get("/bacias")
def listar_bacias():
    return BACIAS


@app.get("/bacias/{id_bacia}/chuva")
def mostrar_chuva(id_bacia: str, inicio: date, fim: date):

    verificar_bacia_existente(id_bacia)

    if inicio > fim:
        raise HTTPException(
            status_code=422,
            detail="a data de inicio não pode ser maior que a data de fim",
        )

    inicio_formatado = inicio.isoformat()
    fim_formatado = fim.isoformat()

    try:
        resposta_banco = banco.buscar_periodo(id_bacia, inicio_formatado, fim_formatado)
    except sqlite3.OperationalError as erro:
        if "no such table" in str(erro):
            raise HTTPException(
                status_code=503, detail="é necessario rodar 'python -m ingestao' antes"
            )
        else:
            raise

    periodo = []
    for data, qtd_chuva in resposta_banco:
        periodo.append({"data": data, "chuva_mm": qtd_chuva})

    return periodo


@app.get("/bacias/{id_bacia}/anomalia")
def mostrar_anomalia_mensal(id_bacia, mes):

    verificar_bacia_existente(id_bacia)

    try:
        if len(mes) != 7:
            raise HTTPException(
                status_code=422,
                detail="data com o formato errado",
            )
        datetime.strptime(mes, "%Y-%m")
    except ValueError:
        raise HTTPException(status_code=422, detail="data com o formato errado")

    try:
        return anomalia.calcular_anomalia_mensal(id_bacia, mes)
    except ValueError as erro:
        raise HTTPException(status_code=404, detail=str(erro))
    except sqlite3.OperationalError as erro:
        if "no such table" in str(erro):
            raise HTTPException(
                status_code=503,
                detail="é necessario rodar 'python -m ingestao' antes",
            )
        else:
            raise
