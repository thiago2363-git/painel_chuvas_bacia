import banco
from bacias import BACIAS
from fastapi import FastAPI, HTTPException

app = FastAPI()


@app.get("/bacias")
def listar_bacias():
    return BACIAS


@app.get("/bacias/{id_bacia}/chuva")
def mostrar_chuva(id_bacia, inicio, fim):
    ids_bacias = []
    for bacia in BACIAS:
        ids_bacias.append(bacia["id"])

    if id_bacia not in ids_bacias:
        raise HTTPException(status_code=404, detail=f"bacia {id_bacia} não existe")

    resposta_banco = banco.buscar_periodo(id_bacia, inicio, fim)
    periodo = []
    for data, qtd_chuva in resposta_banco:
        periodo.append({"data": data, "chuva_mm": qtd_chuva})

    return periodo
