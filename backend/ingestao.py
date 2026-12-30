import requests
import banco
import logging
import bacias
import sys
from datetime import date, timedelta

CAMINHO_INGESTAO_LOG = banco.PASTA_DADOS / "ingestao_log.log"


def buscar_chuva(latitude, longitude, data_inicio, data_final):

    url = "https://archive-api.open-meteo.com/v1/archive"

    parametros_api = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": data_inicio,
        "end_date": data_final,
        "daily": "precipitation_sum",
        "timezone": "America/Sao_Paulo",
    }

    resposta_api = requests.get(url, params=parametros_api, timeout=30)
    resposta_api.raise_for_status()
    resposta = resposta_api.json()

    datas = resposta["daily"]["time"]
    chuva = resposta["daily"]["precipitation_sum"]
    return list(zip(datas, chuva, strict=True))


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

    logging.basicConfig(
        filename=CAMINHO_INGESTAO_LOG,
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(message)s",
    )

    banco.criar_tabela_chuva()

    ontem = date.today() - timedelta(days=1)
    fim = ontem.isoformat()

    tem_bacia = False

    for bacia in bacias.BACIAS:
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
            logging.info(
                "sucesso ao buscar bacia %s: %s a %s", bacia["id"], inicio, fim
            )

        except Exception as erro:
            logging.error("falha na bacia %s - erro: %s", bacia["id"], erro)

        if banco.ultima_data_salva(bacia["id"]) is not None:
            tem_bacia = True

    if not tem_bacia:
        sys.exit("Nenhuma bacia com dados encontrada")


if __name__ == "__main__":
    main()
