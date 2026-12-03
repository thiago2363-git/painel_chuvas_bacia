import requests
import banco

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

    resposta_api = requests.get(url, params=parametros_api)
    resposta = resposta_api.json()

    datas = resposta["daily"]["time"]
    chuva = resposta["daily"]["precipitation_sum"]
    return list(zip(datas, chuva))


def main():
    banco.criar_tabela_chuva()
    for bacia in BACIAS:
        dados = buscar_chuva(
            bacia["latitude"], bacia["longitude"], "2026-01-01", "2026-01-31"
        )
        banco.salvar_chuva(bacia["id"], dados)


if __name__ == "__main__":
    main()
