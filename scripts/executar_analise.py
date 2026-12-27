
import sqlite3
import pandas as pd
from pathlib import Path

pasta_projeto = Path(__file__).resolve().parent.parent

conexao = sqlite3.connect(
    pasta_projeto / "data" / "analytics.db"
)

pasta_resultados = pasta_projeto / "data" / "resultados"
pasta_resultados.mkdir(exist_ok=True)

arquivos_sql = [
    "analise_credito.sql",
    "analise_faixa_taxa.sql"
]

for arquivo_nome in arquivos_sql:

    arquivo_sql = pasta_projeto / "sql" / arquivo_nome

    with open(arquivo_sql, encoding="utf-8") as arquivo:
        consultas = arquivo.read().split(";")

    for numero, consulta in enumerate(consultas, start=1):

        if consulta.strip():
            resultado = pd.read_sql_query(consulta, conexao)

            nome_csv = f"{arquivo_sql.stem}_{numero}.csv"

            resultado.to_csv(
                pasta_resultados / nome_csv,
                index=False,
                encoding="utf-8-sig"
            )

            print(f"Arquivo gerado: {nome_csv}")
            print(resultado)

conexao.close()

print("\nAnálises concluídas!")
