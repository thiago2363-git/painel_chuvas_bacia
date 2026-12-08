import requests
import banco
import logging
from datetime import date, timedelta
from pathlib import Path

BACIAS = [
    {
        "id": "grande",
        "nome": "Rio Grande",
        "reservatorio": "Furnas",
        "latitude": -20.67,
        "longitude": -46.32,
    },
    {
        "id": "sao_francisco",
        "nome": "São Francisco",
        "reservatorio": "Três Marias",
        "latitude": -18.21,
        "longitude": -45.26,
    },
    {
        "id": "parana",
        "nome": "Paraná",
        "reservatorio": "Itaipu",
        "latitude": -25.41,
        "longitude": -54.59,
    },
    {
        "id": "tocantins",
        "nome": "Tocantins",
        "reservatorio": "Tucuruí",
        "latitude": -3.83,
        "longitude": -49.65,
    },
    {
        "id": "nordeste",
        "nome": "São Francisco (baixo)",
        "reservatorio": "Sobradinho",
        "latitude": -9.43,
        "longitude": -40.83,
    },
]

PASTA_BACKEND = Path(__file__).parent
CAMINHO_INGESTAO_LOG = PASTA_BACKEND / "ingestao_log.log"

logging.basicConfig(
    filename=CAMINHO_INGESTAO_LOG,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)


def buscar_chuva(latitude: float, longitude: float, data_inicio: str, data_final: str):

    url = "https://archive-api.open-meteo.com/v1/archive"

    parametros_api = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": data_inicio,
        "end_date": data_final,
        "daily": "precipitation_sum",
        "timezone": "America/Sao_Paulo",
    }

    resposta_api = requests.get(url, params=parametros_api, timeout=10)
    resposta_api.raise_for_status()
    resposta = resposta_api.json()

    datas = resposta["daily"]["time"]
    chuva = resposta["daily"]["precipitation_sum"]
    return list(zip(datas, chuva))


def calcular_data_inicio(ultima_data):
    if ultima_data is None:
        inicio = "1991-01-01"
        return inicio
    else:
        data_numero = date.fromisoformat(ultima_data)
        semana_passada = data_numero - timedelta(days=7)
        inicio = semana_passada.isoformat()
        return inicio


def main():
    banco.criar_tabela_chuva()

    ontem = date.today() - timedelta(days=1)
    fim = ontem.isoformat()

    for bacia in BACIAS:
        try:
            ultima = banco.ultima_data_salva(bacia["id"])
            inicio = calcular_data_inicio(ultima)
            dados = buscar_chuva(
                bacia["latitude"],
                bacia["longitude"],
                inicio,
                fim,
            )
            banco.salvar_chuva(bacia["id"], dados)
            logging.info("sucesso ao buscar bacia %s: %s a %s", bacia["id"], inicio, fim)

        except Exception as erro:
            logging.error("falha na bacia %s - erro: %s", bacia["id"], erro)


if __name__ == "__main__":
    main()
