import bacias
import banco
from fastapi import FastAPI

app = FastAPI()


@app.get("/bacias")
def listar_bacias():
    return bacias.BACIAS


@app.get("/bacias/{id_bacia}/chuva")
def mostrar_chuva(id_bacia, inicio, fim):
    resposta_banco = banco.buscar_periodo(id_bacia, inicio, fim)
    periodo = []

    for data, qtd_chuva in resposta_banco:
        periodo.append({"data": data, "chuva_mm": qtd_chuva})

    return periodo
