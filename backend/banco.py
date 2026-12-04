import sqlite3
from pathlib import Path

PASTA_BACKEND = Path(__file__).parent
CAMINHO_BANCO = PASTA_BACKEND / "chuva.db"


def criar_tabela_chuva() -> bool:
    try:
        with sqlite3.connect(CAMINHO_BANCO) as db:
            cur = db.cursor()
            cur.execute(
                "CREATE TABLE IF NOT EXISTS chuva (id_bacia TEXT, data TEXT, qtd_chuva REAL, PRIMARY KEY (id_bacia, data))"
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
            "INSERT OR IGNORE INTO chuva (id_bacia, data, qtd_chuva) VALUES (?,?,?)",
            trios,
        )
