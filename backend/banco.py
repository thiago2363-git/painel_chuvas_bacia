import sqlite3
from pathlib import Path

PASTA_BACKEND = Path(__file__).parent
CAMINHO_BANCO = PASTA_BACKEND / "chuva.db"


def criar_tabela_chuva() -> bool:
    try:
        with sqlite3.connect(CAMINHO_BANCO) as db:
            cur = db.cursor()
            cur.execute(
                "CREATE TABLE IF NOT EXISTS chuva (id_bacia TEXT NOT NULL, data TEXT NOT NULL, qtd_chuva REAL, PRIMARY KEY (id_bacia, data))"
            )
            return True
    except sqlite3.Error as erro:
        print(f"Falha na criação do banco {erro}")
        return False


def salvar_chuva(id_bacia, pares):
    trios = []
    for data, qtd_chuva in pares:
        trios.append((id_bacia, data, qtd_chuva))
    with sqlite3.connect(CAMINHO_BANCO) as db:
        cur = db.cursor()
        cur.executemany(
            "INSERT INTO chuva (id_bacia, data, qtd_chuva) VALUES (?,?,?) "
            "ON CONFLICT (id_bacia, data) DO UPDATE SET qtd_chuva = excluded.qtd_chuva "
            "WHERE excluded.qtd_chuva IS NOT NULL",
            trios,
        )


def ultima_data_salva(id_bacia):
    with sqlite3.connect(CAMINHO_BANCO) as db:
        cur = db.cursor()
        cur.execute("SELECT MAX(data) FROM chuva WHERE id_bacia = ?", (id_bacia,))
        resultado = cur.fetchone()
    return resultado[0]


def somar_chuva_mes(id_bacia, ano_mes):
    with sqlite3.connect(CAMINHO_BANCO) as db:
        cur = db.cursor()
        cur.execute(
            "SELECT SUM(qtd_chuva) FROM chuva WHERE id_bacia = ? AND strftime('%Y-%m', data) = ?",
            (id_bacia, ano_mes),
        )
        resultado = cur.fetchone()
    return resultado[0]


def totais_do_mes_por_ano(id_bacia, mes, ano_inicio, ano_fim):
    with sqlite3.connect(CAMINHO_BANCO) as db:
        cur = db.cursor()
        cur.execute(
            """
            SELECT strftime('%Y-%m', data) AS ano_mes, 
            SUM(qtd_chuva), COUNT(qtd_chuva)
            FROM chuva WHERE id_bacia = ? AND strftime('%m', data) = ? 
            AND strftime('%Y', data) BETWEEN ? AND ?
            GROUP BY ano_mes
            ORDER BY ano_mes
            """,
            (id_bacia, mes, ano_inicio, ano_fim),
        )

        resultado = cur.fetchall()
    return resultado


def contar_dias_chuva(id_bacia, ano_mes):
    with sqlite3.connect(CAMINHO_BANCO) as db:
        cur = db.cursor()
        cur.execute(
            "SELECT COUNT(qtd_chuva) FROM chuva WHERE id_bacia = ? AND strftime('%Y-%m', data) = ?",
            (id_bacia, ano_mes),
        )

        dias_contados = cur.fetchone()
        return dias_contados[0]


def buscar_periodo(id_bacia, data_inicio, data_fim):
    with sqlite3.connect(CAMINHO_BANCO) as db:
        cur = db.cursor()
        cur.execute(
            "SELECT data, qtd_chuva FROM chuva WHERE id_bacia = ? AND data BETWEEN ? AND ? ORDER BY data",
            (id_bacia, data_inicio, data_fim),
        )

        return cur.fetchall()
