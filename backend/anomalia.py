import calendar
import banco

ANO_INICIO_CLIMATOLOGIA = "1991"
ANO_FIM_CLIMATOLOGIA = "2020"


def calcular_anomalia(total_mes, climatologia):
    if total_mes is None:
        raise ValueError("mes sem dados")

    anomalia = total_mes - climatologia

    if climatologia == 0:
        percentual = None
    else:
        percentual = (total_mes / climatologia) * 100
        percentual = round(percentual, 1)

    return {
        "total_mm": round(total_mes, 1),
        "climatologia_mm": round(climatologia, 1),
        "anomalia_mm": round(anomalia, 1),
        "percentual_mlt": percentual,
    }


def calcular_anomalia_mensal(id_bacia, ano_mes):
    total_dos_meses = 0
    cont_ano = 0
    cont_dias = banco.contar_dias_chuva(id_bacia, ano_mes)
    dias_mes = calendar.monthrange(int(ano_mes[:4]), int(ano_mes[5:]))[1]
    total_mes = banco.somar_chuva_mes(id_bacia, ano_mes)

    for (
        ano_mes_passados,
        total_chuva_mes_passado,
        dias_salvos,
    ) in banco.totais_do_mes_por_ano(
        id_bacia, ano_mes[5:], ANO_INICIO_CLIMATOLOGIA, ANO_FIM_CLIMATOLOGIA
    ):

        dias_mes_passados = calendar.monthrange(
            int(ano_mes_passados[:4]), int(ano_mes_passados[5:])
        )[1]

        if dias_salvos != dias_mes_passados:
            continue

        total_dos_meses += total_chuva_mes_passado
        cont_ano += 1

    if cont_ano == 0:
        raise ValueError(
            f"bacia {id_bacia} sem historico de ({ANO_INICIO_CLIMATOLOGIA}-{ANO_FIM_CLIMATOLOGIA})"
        )

    climatologia = total_dos_meses / cont_ano

    return {
        "bacia": id_bacia,
        "mes": ano_mes,
        **calcular_anomalia(total_mes, climatologia),
        "dias_com_dados": cont_dias,
        "dias_no_mes": dias_mes,
        "completo": cont_dias == dias_mes,
        "anos_climatologia": cont_ano,
    }
