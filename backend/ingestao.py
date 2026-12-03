import requests
import banco

def buscar_chuva(latitude:float, longitude:float, data_inicio:str, data_final:str):

    url = "https://archive-api.open-meteo.com/v1/archive"

    parametros_api = {
        "latitude":latitude,
        "longitude":longitude,
        "start_date":data_inicio,
        "end_date":data_final,
        "daily":"precipitation_sum",
        "timezone":"America/Sao_Paulo"
    }

    resposta_api = requests.get(url,params=parametros_api)

    resposta  =  resposta_api.json()

    datas = resposta["daily"]["time"]
    chuva = resposta["daily"]["precipitation_sum"]

    return list(zip(datas,chuva))
    

def main():
    dados = buscar_chuva(-20.67,-46.32,"2026-01-01","2026-01-31")
    banco.criar_tabela_chuva()
    banco.salvar_chuva("grande",dados)

if __name__ == "__main__":
    main()