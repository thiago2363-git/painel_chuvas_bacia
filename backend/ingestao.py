import requests

def buscar_api_chuva(lat:float,long:float,dia_inicio:str,dia_fim:str):
    url = "https://archive-api.open-meteo.com/v1/archive"

    parametros_api = {
        "latitude":lat,
        "longitude":long,
        "start_date":dia_inicio,
        "end_date":dia_fim,
        "daily":"precipitation_sum",
        "timezone":"America/Sao_Paulo"
    }

    resposta_api = requests.get(url,params=parametros_api)
    dados = resposta_api.json()

    datas = dados["daily"]["time"]
    chuva = dados["daily"]["precipitation_sum"]

    return list(zip(datas,chuva))
